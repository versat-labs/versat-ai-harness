"""Offline Git and advisory adapter tests."""

import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/dependencies"))
import check  # noqa: E402
import advisories  # noqa: E402


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("commit", "-qm", "empty", "--allow-empty")

    def git(self, *args):
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=Fixture",
                "-c",
                "user.email=test@example.invalid",
                "-c",
                "commit.gpgsign=false",
                *args,
            ],
            cwd=self.root,
            check=True,
        )

    def test_empty_multiple_and_unsupported(self):
        (self.root / "pyproject.toml").write_text("[tool.demo]\n")
        self.git("add", ".")
        self.assertEqual(check.assess(self.root, "HEAD"), (0, None))
        for name in ("one", "two"):
            (self.root / name).mkdir()
            (self.root / name / "requirements.in").write_text("demo==1")
        with self.assertRaisesRegex(ValueError, "Stage"):
            check.discover(self.root, "HEAD")
        self.git("add", ".")
        self.assertEqual(len(check.inputs(self.root)), 2)
        with self.assertRaises(check.policy.Violation):
            check.assess(self.root, "HEAD")
        self.git("commit", "-qm", "manifest")
        (self.root / "one/requirements.in").unlink()
        self.git("add", "-u")
        self.assertEqual(
            [len(files) for files in check.discover(self.root, "HEAD")[1:]], [2, 1]
        )
        with self.assertRaises(ValueError):
            check.graphs(self.root, {"package.json": "{}"}, {}, None)
        with self.assertRaises(ValueError):
            check.graphs(self.root, {"requirements.txt": "x"}, {}, None)

    def test_symlink_history_and_untrusted_path(self):
        with self.assertRaises(ValueError):
            check.discover(self.root, "no-such-target")
        (self.root / "requirements.in").symlink_to("missing")
        self.git("add", ".")
        with self.assertRaises(check.policy.Violation):
            check.discover(self.root, "HEAD")
        with self.assertRaises(ValueError):
            check.trusted_path(self.root, self.root / "config")

    def test_pinned_authority_rejects_revocation_and_unknown_issuer(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "decisions.json"
            valid = dict(issuer="owner", authorized=True)
            path.write_text(
                json.dumps(
                    [valid, dict(valid, authorized=False), dict(valid, issuer="other")]
                )
            )
            config = dict(
                authority=dict(
                    path=str(path.resolve()),
                    sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                    issuers=["owner"],
                )
            )
            self.assertEqual(check.decisions(self.root, config), [valid])
            path.write_text("[]")
            with self.assertRaises(ValueError):
                check.decisions(self.root, config)

    def test_native_adapter_requires_pinned_code_and_complete_fresh_coverage(self):
        (self.root / "package.json").write_text("{}")
        self.git("add", ".")
        info = check.discover(self.root, "HEAD")
        request = dict(
            base=info[0], previous=info[1], candidate=info[2], target=check.TARGET
        )
        now = int(time.time())
        proof = dict(
            inputs=check.policy.digest(request),
            paths=["package.json"],
            result="pass",
            coverage=1,
            findings=0,
            observed=now,
            expires=now + 600,
        )
        with tempfile.TemporaryDirectory() as folder:
            adapter = Path(folder).resolve() / "native"

            def install(row, code=0):
                adapter.write_text(
                    "#!/bin/sh\ncat >/dev/null\necho '"
                    + json.dumps(row)
                    + "'\nexit "
                    + str(code)
                    + "\n"
                )
                adapter.chmod(0o700)
                return dict(
                    path=str(adapter),
                    sha256=hashlib.sha256(adapter.read_bytes()).hexdigest(),
                )

            trusted = {"equivalent": install(proof)}
            with patch.object(check, "settings", return_value=trusted):
                status, report = check.assess(self.root, "HEAD")
                self.assertEqual((status, report["source"]), (0, "reviewed-native"))
            for changes in (
                dict(paths=[]),
                dict(coverage=0),
                dict(inputs="bad"),
                dict(expires=now),
            ):
                with self.assertRaises(ValueError):
                    check.equivalent(
                        self.root, info, check.TARGET, install(proof | changes)
                    )
            with self.assertRaisesRegex(ValueError, "externally pinned"):
                check.equivalent(self.root, info, check.TARGET, trusted["equivalent"])
            with self.assertRaises(check.policy.Violation):
                check.equivalent(self.root, info, check.TARGET, install({}, 1))

    def test_private_name_never_sent(self):
        with (
            patch.object(check.subprocess, "run") as run,
            self.assertRaises(ValueError),
        ):
            check.resolve(
                "private==1", "private==1 --hash=sha256:" + "a" * 64, [], None
            )
        run.assert_not_called()

    def test_input_change_invalidates_result(self):
        path = self.root / "requirements.in"
        path.write_text("app==1")
        (self.root / "requirements.txt").write_text("pins")
        self.git("add", ".")

        def changed(keys, target, *args):
            path.write_text("app==2")
            return {
                "target": target,
                "source": check.policy.FEED,
                "rows": {k: [] for k in keys},
                "observed": int(time.time()),
            }

        with (
            patch.object(
                check,
                "resolve",
                return_value={
                    "app": dict(distribution="App", source="wheel", version="1")
                },
            ),
            self.assertRaisesRegex(ValueError, "Inputs changed"),
        ):
            check.assess(self.root, "HEAD", collector=changed)


def reply(rows, link=""):
    obj = io.BytesIO(json.dumps(rows).encode())
    obj.headers = {"Link": link}
    obj.status = 200
    return obj


class ObservationTests(unittest.TestCase):
    @patch.object(advisories, "build_opener")
    def test_server_case_and_pagination(self, builder):
        request = builder.return_value.open
        request.side_effect = [
            reply([], f'<{advisories.API}?after=abc>; rel="next"'),
            reply(
                [
                    dict(
                        type="reviewed",
                        ghsa_id="GHSA-example",
                        severity="critical",
                        vulnerabilities=[
                            dict(
                                package=dict(ecosystem="pip", name="PyYAML"),
                                first_patched_version="5.4",
                            )
                        ],
                    )
                ]
            ),
        ]
        rows = advisories.lookup("pyyaml@5.3.1", time.monotonic() + 20, ["PyYAML"])
        params = parse_qs(urlsplit(request.call_args_list[0].args[0].full_url).query)
        self.assertEqual(params["affects"], ["PyYAML@5.3.1,pyyaml@5.3.1"])
        self.assertEqual(rows[0]["fix"], "5.4")
        self.assertEqual(request.call_count, 2)

    @patch.object(advisories, "build_opener")
    def test_timeout_and_untrusted_pagination(self, builder):
        with self.assertRaises(ValueError):
            advisories.lookup("demo@1", 0)
        builder.return_value.open.return_value = reply(
            [], '<https://other.invalid/>; rel="next"'
        )
        with self.assertRaises(ValueError):
            advisories.lookup("demo@1", time.monotonic() + 10)

    @patch.dict(os.environ, {"VERSAT_REFRESH_ADVISORIES": ""})
    @patch.object(advisories, "lookup", return_value=[])
    def test_cache_requires_current_complete_input(self, lookup):
        with tempfile.TemporaryDirectory() as path:
            for now in (100, 101, 100 + 86400):
                with patch.object(advisories.time, "time", return_value=now):
                    advisories.observe(["a@1"], "linux", "policy", path)
            self.assertEqual(lookup.call_count, 2)
            advisories.observe(["a@1", "b@1"], "linux", "policy", path)
            self.assertEqual(lookup.call_count, 4)
