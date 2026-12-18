"""Exercise the installed wrapper on real commits with synthetic GitHub observations."""

import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import unittest
import yaml

from support import PACKAGE, sdd
import test_consumer

sys.path.insert(0, str(PACKAGE / "tests/validators"))
import test_sdd_v3


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args], text=True).strip()


class CandidateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.fixture = test_sdd_v3.V3Tests(
            "test_partial_v3_planning_and_all_gate_states"
        )
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.root = self.fixture.root
        self.change = self.fixture.change_id
        self.provider = self.tmp / "provider"
        shutil.copytree(
            PACKAGE / "project-templates/base", self.root, dirs_exist_ok=True
        )
        shutil.copytree(
            PACKAGE / "project-templates/artifacts/validation/python",
            self.root,
            dirs_exist_ok=True,
        )
        test_consumer.ConsumerTests.prepare_locked_provider(self, self.provider)
        (self.root / "tests/test_reference.py").write_text(
            "import unittest\nclass TestUnit(unittest.TestCase):\n"
            "    def test_unit(self):\n        print('SYNTHETIC_PRIVATE_PAYLOAD')\n"
            "        self.assertTrue(True)\n"
        )
        self.config_path = self.root / ".versat/validation.yaml"
        config = yaml.safe_load(self.config_path.read_text())
        config.update(
            schema_version=2,
            reference_environment={
                "system": platform.system(),
                "architecture": platform.machine(),
                "python": platform.python_version(),
                "ruff": version("ruff"),
                "locks": {},
            },
        )
        self.config_path.write_text(yaml.safe_dump(config))
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.email", "fixture@example.invalid")
        git(self.root, "config", "user.name", "Synthetic")
        git(self.root, "config", "commit.gpgsign", "false")
        git(
            self.root,
            "remote",
            "add",
            "origin",
            "https://github.com/example/fixture.git",
        )
        (self.root / "CHANGELOG.md").write_text("# Changelog\n\n## [Unreleased]\n")
        self.base = self.commit("Base")
        git(self.root, "switch", "-qc", "feature")
        self.fixture.ready()
        self.fixture.data["tasks"]["closure"] = "prepared"
        self.fixture.write("tasks")
        archive = self.root / "specs/archive" / self.change
        archive.parent.mkdir(parents=True, exist_ok=True)
        self.fixture.change.rename(archive)
        (self.root / "CHANGELOG.md").write_text(
            "# Changelog\n\n## [Unreleased]\n\n- Add a synthetic feature.\n"
        )
        self.head = self.commit("Prepare candidate")
        self.tip = self.target_commit(self.base)
        stub = self.tmp / "gh"
        stub.write_text("""#!/usr/bin/env python3
import json,os,sys
endpoint=sys.argv[-1]
if endpoint == 'repos/example/fixture':
    reply={'full_name':'example/fixture','visibility':'private'}
elif endpoint == 'repos/example/fixture/git/ref/heads/main':
    reply={'ref':'refs/heads/main','object':{'type':'commit','sha':os.environ['TEST_TARGET']}}
elif endpoint == 'repos/example/fixture/pulls/1':
    reply={'state':'open','mergeable':True,'head':{'sha':os.environ['TEST_HEAD']},'base':{'ref':'main','sha':os.environ['TEST_TARGET'],'repo':{'full_name':'example/fixture'}}}
else:
    sys.exit(2)
print(json.dumps(reply))
""")
        stub.chmod(0o755)

    def commit(self, title):
        git(self.root, "add", ".")
        git(self.root, "commit", "-qm", title)
        return git(self.root, "rev-parse", "HEAD")

    def target_commit(self, parent):
        tip = git(
            self.root,
            "commit-tree",
            self.base + "^{tree}",
            "-p",
            parent,
            "-m",
            "Target update",
        )
        git(self.root, "update-ref", "refs/heads/main", tip)
        return tip

    def run_command(self, *args, root=None, expected=0):
        root = root or self.root
        result = subprocess.run(
            [
                "bash",
                "scripts/validate/run.sh",
                "--pre-pr",
                "--target",
                "origin/main",
                *(["--change", self.change] if self.change else ["--release"]),
                *args,
            ],
            cwd=root,
            env={
                **os.environ,
                "PYTHON": sys.executable,
                "VERSAT_HARNESS_ROOT": str(self.provider),
                "PATH": str(self.tmp) + os.pathsep + os.environ["PATH"],
                "TEST_TARGET": self.tip,
                "TEST_HEAD": git(root, "rev-parse", "HEAD"),
                "GITHUB_ACTIONS": "",
                "VERSAT_QUALITY_EVENT": "",
                "PYTHONDONTWRITEBYTECODE": "1",
            },
            capture_output=True,
            text=True,
        )
        if expected:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        else:
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        return result

    def test_release_report_and_stale_replay(self):
        import sys

        sys.path.insert(0, str(PACKAGE / "validators/release"))
        from product import contract, render

        self.change = None
        (self.root / ".versat/release.yaml").write_text(
            "schema_version: 1\nrepository: example/fixture\nbranch: main\ntag_pattern: 'v{version}'\nchangelog: CHANGELOG.md\nfields: [{path: VERSION}]\n"
        )
        (self.root / "VERSION").write_text("2.3.4\n")
        self.tip = self.commit("Adopt release contract")
        p = contract(self.root, self.tip, "example/fixture")
        for path, data in render(self.root, self.tip, p, "2.4.0", "2026-12-08").items():
            (self.root / path).write_bytes(data)
        self.commit("Release")
        result = json.loads(self.run_command().stdout)
        path = Path(result["report"])
        report = json.loads(path.read_text())
        self.assertEqual(report["schema_version"], 2)
        self.assertEqual(
            report["release_tree"], git(self.root, "rev-parse", "HEAD^{tree}")
        )
        self.assertNotIn("change", report)
        self.run_command("--pr", "1", "--candidate-report", str(path))
        report["contract_digest"] = "0" * 64
        path.write_text(json.dumps(report))
        self.run_command("--pr", "1", "--candidate-report", str(path), expected=2)

    def test_full_archive_replay_and_ref_freshness(self):
        summary = json.loads(self.run_command().stdout)
        path = Path(summary["report"])
        report = json.loads(path.read_bytes())
        self.assertEqual(
            hashlib.sha256(path.read_bytes()).hexdigest(), summary["sha256"]
        )
        self.assertNotIn("SYNTHETIC_PRIVATE_PAYLOAD", path.read_text())
        self.assertNotIn(str(self.root), path.read_text())
        self.assertEqual(report["head"], self.head)
        self.assertEqual(report["merge_base"], self.base)
        self.assertEqual(report["target_tip"], self.tip)
        self.assertEqual(report["suites"][0]["counts"]["executed"], 1)
        checkout = self.tmp / "review"
        git(self.tmp, "clone", "-q", str(self.root), str(checkout))
        git(
            checkout,
            "remote",
            "set-url",
            "origin",
            "https://github.com/example/fixture.git",
        )
        self.run_command("--pr", "1", "--candidate-report", str(path), root=checkout)
        replay = json.loads(
            Path(
                json.loads(self.run_command(root=checkout).stdout)["report"]
            ).read_text()
        )
        self.assertEqual(
            {k: v for k, v in report.items() if k != "attempt"},
            {k: v for k, v in replay.items() if k != "attempt"},
        )
        for edit in (
            {"execution": "ci"},
            {"suites": []},
            {"plan_digest": "0" * 64},
            {"quality": "fail"},
            {"extra": "SYNTHETIC_CREDENTIAL"},
            {"input_after": "0" * 64},
            {"archive": "fail"},
        ):
            wrong = self.tmp / "wrong.json"
            wrong.write_text(json.dumps(dict(report, **edit)))
            self.run_command("--pr", "1", "--candidate-report", str(wrong), expected=1)
        self.tip = self.target_commit(self.tip)
        self.run_command("--pr", "1", "--candidate-report", str(path), expected=1)
        self.assertEqual(git(self.root, "merge-base", self.head, self.tip), self.base)
        fresh = Path(json.loads(self.run_command().stdout)["report"])
        git(self.root, "commit", "--allow-empty", "-qm", "New head")
        self.run_command("--pr", "1", "--candidate-report", str(fresh), expected=1)
        self.run_command()
        self.assertEqual(git(self.root, "status", "--porcelain"), "")

    def test_report_accepts_existing_identifier_and_version_contracts(self):
        from support import contract

        report = json.loads(
            Path(json.loads(self.run_command().stdout)["report"]).read_bytes()
        )
        report["change"] = "73-private-project"
        report["provider_version"] = "0.6.0-rc.1"
        suite = "suite-" + "a" * 90
        report["required_suites"] = [suite]
        report["suites"][0]["suite"] = suite
        contract.schema_check(report, "candidate-report")

    def test_unavailable_dirty_partial_and_failed_results(self):
        self.run_command("--suite", "unit", expected=1)
        (self.root / "dirty.txt").write_text("uncommitted")
        self.run_command(expected=1)
        (self.root / "dirty.txt").unlink()
        for code in ("self.fail('SYNTHETIC_PRIVATE_PAYLOAD')", "self.skipTest('skip')"):
            (self.root / "tests/test_reference.py").write_text(
                "import unittest\n\n\nclass TestUnit(unittest.TestCase):\n    def test_unit(self):\n        "
                + code.replace("'", '"')
                + "\n"
            )
            self.commit("Test nonpassing suite")
            result = self.run_command(expected=1)
            output = Path(json.loads(result.stdout)["report"]).read_text()
            self.assertNotIn("SYNTHETIC_PRIVATE_PAYLOAD", output)
            self.assertIn("suites", json.loads(output)["failure_codes"])
        cfg = yaml.safe_load(self.config_path.read_text())
        cfg["reference_environment"]["python"] = "3.0.0"
        self.config_path.write_text(yaml.safe_dump(cfg))
        self.commit("Different reference")
        self.assertIn("Restore", self.run_command(expected=1).stderr)

    def test_private_guard_requires_report_and_verifies_every_affected_dossier(self):
        self.assertNotEqual(
            sdd.validate_repository(
                self.root, "delivery", self.change, require_archive=True
            )["status"],
            "pass",
        )
        path = Path(json.loads(self.run_command().stdout)["report"])
        cmd = [
            sys.executable,
            "-B",
            str(self.provider / "validators/sdd/validate.py"),
            "--root",
            str(self.root),
            "--change",
            self.change,
            "--phase",
            "delivery",
            "--require-archive",
            "--candidate-report",
            str(path),
            "--observed-refs",
            "example/fixture",
            "main",
            self.head,
            self.tip,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        pending = self.root / "specs/changes/sibling"
        pending.mkdir(parents=True)
        (pending / "proposal.md").write_text("Incomplete change")
        self.commit("Include active sibling")
        result = self.run_command(expected=1)
        self.assertIn(
            "archive",
            json.loads(Path(json.loads(result.stdout)["report"]).read_text())[
                "failure_codes"
            ],
        )


class DependencyEvidenceTests(unittest.TestCase):
    def test_reject_missing_and_stale_for_both_report_types(self):
        from unittest.mock import patch
        import time

        sys.path.insert(0, str(PACKAGE / "validators/testing"))
        import candidate
        from common import contract

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            info = ("a" * 40, {}, {"requirements.in": "demo==1"})
            (root / "requirements.in").write_text("demo==1")
            cfg = {"inputs": {"include": ["requirements.in"], "exclude": []}}
            trusted = candidate.dependencies.settings(root)
            now = int(time.time())
            result = dict(
                result="pass",
                inputs=candidate.dependencies.binding(root, info, trusted),
                base_graph="a" * 64,
                candidate_graph="b" * 64,
                target=candidate.dependencies.TARGET,
                policy=candidate.dependencies.policy_digest(trusted),
                source="github-reviewed-pip",
                observation="c" * 64,
                observed=now,
                expires=now + 3600,
                coverage=1,
                findings=0,
            )
            with patch.object(candidate.dependencies, "discover", return_value=info):
                candidate.verify_dependencies(root, info[0], cfg, result)
                for bad in (
                    None,
                    result | {"inputs": "0" * 64},
                    result | {"expires": now},
                    result | {"expires": now + 86401},
                    result | {"coverage": 0},
                    result | {"source": "reviewed-native"},
                    result | {"result": "fail"},
                ):
                    with self.assertRaises(ValueError):
                        candidate.verify_dependencies(root, info[0], cfg, bad)
            for kind in ("candidate-report", "release-candidate-report"):
                schema = contract.read_yaml(
                    PACKAGE / "schemas" / (kind + ".schema.yaml")
                )
                v = contract.Draft202012Validator(schema["properties"]["dependencies"])
                self.assertTrue(v.is_valid(result))
                self.assertFalse(v.is_valid(result | {"raw": "private"}))
