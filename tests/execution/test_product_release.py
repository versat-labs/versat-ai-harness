"""Exercise the release CLI with real repository writes and a simulated GitHub service."""

import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import shlex
import subprocess
import sys
import tempfile
import unittest
from importlib.metadata import version

import yaml
from support import PACKAGE
from test_consumer import ConsumerTests as _ConsumerTests

locked_provider = _ConsumerTests.prepare_locked_provider
del _ConsumerTests


class ProductReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.root = self.tmp / "project"
        self.provider = self.tmp / "provider"
        self.bare = self.tmp / "remote.git"
        self.state = self.tmp / "service.json"
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        self.real_git = shutil.which("git")
        self.env = {
            **os.environ,
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHON": sys.executable,
            "VERSAT_HARNESS_ROOT": str(self.provider),
            "RELEASE_FIXTURE_STATE": str(self.state),
            "RELEASE_FIXTURE_GIT": self.real_git,
            "GIT_CONFIG_GLOBAL": str(self.tmp / "gitconfig"),
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_ALLOW_PROTOCOL": "file",
            "GITHUB_ACTIONS": "",
            "VERSAT_QUALITY_EVENT": "",
            "PATH": str(self.bin) + os.pathsep + os.environ["PATH"],
        }
        shutil.copy(PACKAGE / "tests/fixtures/release/github.py", self.bin / "gh")
        (self.bin / "gh").chmod(0o755)
        wrapper = self.bin / "git"
        wrapper.write_text(
            "#!/bin/bash\nset -eu\nargs=()\n"
            'case " $* " in *" push "*|*" fetch "*) network=1 ;; *) network=0 ;; esac\n'
            'for arg in "$@"; do\n'
            '  if [[ "$network" == 1 && "$arg" == "https://github.com/example/billing.git" ]]; then\n'
            f"    args+=({shlex.quote(str(self.bare))})\n"
            '  else args+=("$arg"); fi\ndone\n'
            f'exec {shlex.quote(self.real_git)} "${{args[@]}}"\n'
        )
        wrapper.chmod(0o755)

    def seed(self, visibility):
        shutil.copytree(PACKAGE / "project-templates/base", self.root)
        shutil.copytree(
            PACKAGE / "project-templates/artifacts/validation/python",
            self.root,
            dirs_exist_ok=True,
        )
        locked_provider(self, self.provider)
        manifest = self.root / ".versat/project.yaml"
        identity = yaml.safe_load(manifest.read_text())
        identity["project"]["visibility"] = visibility
        manifest.write_text(yaml.safe_dump(identity))
        cfg = self.root / ".versat/validation.yaml"
        data = yaml.safe_load(cfg.read_text())
        data.update(
            schema_version=2,
            reference_environment=dict(
                system=platform.system(),
                architecture=platform.machine(),
                python=platform.python_version(),
                ruff=version("ruff"),
                locks={},
            ),
        )
        cfg.write_text(yaml.safe_dump(data))
        (self.root / "tests").mkdir(exist_ok=True)
        (self.root / "tests/test_fixture.py").write_text(
            "import unittest\nclass Example(unittest.TestCase):\n    def test_ledger(self):\n        self.assertEqual(2+2,4)\n"
        )
        (self.root / ".versat/release.yaml").write_text(
            "schema_version: 1\nrepository: example/billing\nbranch: main\ntag_pattern: 'bill-{version}'\nchangelog: CHANGELOG.md\nfields: [{path: VERSION}]\n"
        )
        self.old = "bill-2.3.4"
        self.new = "bill-2.4.0"
        self.state.write_text(
            json.dumps(
                dict(
                    repo="example/billing",
                    bare=str(self.bare),
                    visibility=visibility,
                    releases={
                        self.old: dict(tag_name=self.old, draft=False, prerelease=False)
                    },
                    create_race=True,
                )
            )
        )
        self.git("config", "--global", "user.name", "Fixture")
        self.git("config", "--global", "user.email", "fixture@example.invalid")
        self.git("init", "--bare", "-q", str(self.bare))
        self.git("init", "-q", "-b", "main")
        self.git("remote", "add", "origin", "https://github.com/example/billing.git")
        (self.root / "VERSION").write_text("2.3.4\n")
        (self.root / "CHANGELOG.md").write_text(
            "## [Unreleased]\n\n## [2.3.4] - 2026-01-01\n\n- Earlier.\n"
        )
        self.commit("Prior release")
        self.git("tag", "-a", self.old, "-m", "Prior release")
        self.git("push", str(self.bare), "main", "refs/tags/" + self.old)

    def git(self, *args):
        return subprocess.check_output(
            [self.real_git, "-C", self.root, *args],
            env=self.env,
            text=True,
            stderr=subprocess.PIPE,
        ).strip()

    def commit(self, title):
        self.git("add", ".")
        self.git("commit", "-qm", title)

    def cli(self, *args, success=True, wrapper=False):
        cmd = (
            [
                "bash",
                "scripts/validate/run.sh",
                "--pre-pr",
                "--target",
                "origin/main",
                "--release",
            ]
            if wrapper
            else [
                sys.executable,
                "-B",
                self.provider / "scripts/release/release.py",
                args[0],
                "--root",
                self.root,
            ]
        )
        run = subprocess.run(
            [*cmd, *(args if wrapper else args[1:])],
            cwd=self.root,
            env=self.env,
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(run.returncode == 0, success, run.stderr + run.stdout)
        return json.loads(run.stdout) if success else run.stderr

    def update(self, **fields):
        data = json.loads(self.state.read_text())
        self.state.write_text(json.dumps({**data, **fields}))

    def check_events(self, base, head, merge):
        event_path = self.tmp / "event.json"
        for event, payload in (
            (
                "pull_request",
                {
                    "pull_request": {
                        "base": {"sha": base, "ref": "main"},
                        "head": {
                            "sha": head,
                            "ref": "release/main",
                            "repo": {"full_name": "example/billing"},
                        },
                    }
                },
            ),
            ("push", {"ref": "refs/heads/main", "after": merge, "before": base}),
        ):
            event_path.write_text(json.dumps(payload))
            env = {
                **self.env,
                "GITHUB_ACTIONS": "true",
                "GITHUB_EVENT_NAME": event,
                "GITHUB_EVENT_PATH": str(event_path),
            }
            for validator, args in (
                ("quality", ["--github-event", str(event_path)]),
                ("sdd", ["--baseline", base, "--require-archive"]),
            ):
                result = subprocess.run(
                    [
                        sys.executable,
                        "-B",
                        self.provider / f"validators/{validator}/validate.py",
                        "--root",
                        self.root,
                        *args,
                    ],
                    env=env,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def exercise(self, visibility):
        self.seed(visibility)
        prior = self.git("rev-parse", self.old)
        provider = self.git("-C", str(self.provider), "rev-parse", "HEAD")
        self.assertEqual(self.cli("preview")["status"], "nothing-to-release")
        log = self.root / "CHANGELOG.md"
        notes = (
            "### Added\n\n- Export receipts after enabling the pilot flag."
            "\n\n### Fixed\n\n- [Read about totals](https://example.invalid/help)."
        )
        log.write_text(
            log.read_text().replace("## [Unreleased]", "## [Unreleased]\n\n" + notes)
        )
        self.commit("[ch1234] feat: add export")
        self.git("commit", "--allow-empty", "-qm", "An arbitrary squash subject")
        self.git("push", str(self.bare), "main")
        lock = (self.root / ".versat/standards.lock").read_bytes()
        base = self.git("rev-parse", "HEAD")
        refs = self.git("show-ref")
        marker = "private-draft-example"
        plan = self.tmp / "local.json"
        plan.write_text(
            json.dumps(
                [
                    dict(
                        source="change-7",
                        audience="pilot",
                        benefit="Faster export",
                        first_action="Export",
                        availability="pilot flag",
                        channel=marker,
                        decision="draft",
                    )
                ]
            )
        )
        preview = self.cli("preview", "--feature-plan", str(plan))
        self.assertEqual(preview["features"][0]["channel"], marker)
        self.assertEqual(preview["notes"], notes)
        self.assertEqual(preview["recommendation"], "2.4.0")
        self.assertEqual(len(preview["commits"]), 2)
        self.assertIn("pilot flag", preview["notes"])
        self.assertEqual(self.git("show-ref"), refs)
        if visibility == "private":
            self.env["GITHUB_ACTIONS"] = "true"
            self.cli("prepare", "--version", "2.4.0", success=False)
            self.assertFalse(json.loads(self.state.read_text()).get("pr"))
            self.env["GITHUB_ACTIONS"] = ""
        first = self.cli("prepare", "--version", "2.4.0")
        resumed = self.cli("prepare", "--version", "2.4.0")
        self.assertEqual(first["pr"], resumed["pr"])
        self.assertEqual(first["head"], resumed["head"])
        self.cli("prepare", "--version", "2.5.0", success=False)
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.git("fetch", str(self.bare), "refs/heads/release/main")
        head = self.git("rev-parse", "FETCH_HEAD")
        self.git("switch", "-qc", "reviewed", head)
        report = []
        if visibility == "private":
            path = Path(first["candidate_report"])
            self.assertEqual(
                hashlib.sha256(path.read_bytes()).hexdigest(), first["report_sha256"]
            )
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            self.cli("--pr", "42", "--candidate-report", str(path), wrapper=True)
            self.update(review_body="candidate-report-sha256: " + digest)
            report = ["--candidate-report", str(path)]
        self.git("switch", "-q", "main")
        self.git("merge", "--no-ff", "-qm", "Merge reviewed release", head)
        merge = self.git("rev-parse", "HEAD")
        if visibility == "public":
            self.check_events(base, head, merge)
        self.git("commit", "--allow-empty", "-qm", "Later delivery")
        self.git("push", str(self.bare), "main")
        self.update(merge=merge)
        publish = ["publish", "--pr", "42", *report]
        self.cli(*publish, success=False)
        self.update(approved=head, check="fail")
        self.cli(*publish, success=False)
        self.update(check="pass")
        if visibility == "public":
            # Construct a conflicting tag only in the disposable fixture.
            self.git(
                "--git-dir", str(self.bare), "update-ref", "refs/tags/" + self.new, base
            )
            self.assertIn("lightweight", self.cli(*publish, success=False))
            self.assertEqual(
                self.git("--git-dir", str(self.bare), "rev-parse", self.new), base
            )
            self.git(
                "--git-dir",
                str(self.bare),
                "update-ref",
                "-d",
                "refs/tags/" + self.new,
                base,
            )
        self.update(deny_release=True)
        self.cli(*publish, success=False)
        self.assertEqual(
            self.git("--git-dir", str(self.bare), "rev-parse", self.new + "^{}"), merge
        )
        self.update(deny_release=False)
        result = self.cli(*publish)
        self.assertEqual(result["merge"], merge)
        self.assertEqual(result["visibility"], visibility)
        self.assertEqual(result, self.cli(*publish))
        self.assertEqual(
            self.git("--git-dir", str(self.bare), "cat-file", "-t", self.new), "tag"
        )
        self.assertEqual(self.git("rev-parse", self.old), prior)
        self.assertEqual(
            self.git("-C", str(self.provider), "rev-parse", "HEAD"), provider
        )
        self.assertEqual(self.git("rev-parse", head + "^"), base)
        self.assertEqual((self.root / ".versat/standards.lock").read_bytes(), lock)
        data = json.loads(self.state.read_text())
        self.assertEqual(data["pr_body"].strip(), notes)
        self.assertEqual(data["releases"][self.new]["body"].strip(), preview["notes"])
        self.assertNotIn(marker, self.state.read_text())
        for edit in (dict(draft=True), dict(draft=False, body="different")):
            data["releases"][self.new].update(edit)
            self.state.write_text(json.dumps(data))
            self.cli(*publish, success=False)

    def test_public(self):
        self.exercise("public")

    def test_private(self):
        self.exercise("private")
