"""Run the documented consumer integration on disposable commits."""

import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from provider_fixture import git, make_lock, snapshot, verify_cli
from support import PACKAGE, runner, simple_test
import test_ci
import test_private_candidate
import yaml


FIXTURES = PACKAGE / "tests/fixtures/migrations"


class MigrationIntegration(unittest.TestCase):
    def commit(self):
        git(self.root, "add", "-A")
        git(
            self.root,
            "-c",
            "user.name=Tests",
            "-c",
            "user.email=test@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "-qm",
            "Fixture",
        )
        return git(self.root, "rev-parse", "HEAD")

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.package = Path(temp.name) / "provider"
        snapshot(self.package)
        self.root = Path(temp.name) / "consumer"
        shutil.copytree(PACKAGE / "project-templates/base", self.root)
        identity = yaml.safe_load((self.root / ".versat/project.yaml").read_text())
        (self.root / ".versat/standards.lock").write_text(
            yaml.safe_dump(make_lock(self.package, identity))
        )
        git(self.root, "init", "-q")
        (self.root / ".gitignore").write_text(
            ".versat/validation-runs/\n__pycache__/\n"
        )
        for name in (
            "tests",
            "src",
            "scripts",
            "rehearsals",
            ".versat/migrations",
            "orders/changes",
            "orders/recovery",
        ):
            (self.root / name).mkdir(parents=True, exist_ok=True)
        simple_test(self.root)
        shutil.copy(FIXTURES / "check_orders.py", self.root / "scripts")
        shutil.copy(FIXTURES / "validation.yaml", self.root / ".versat")
        self.rehearsal = self.root / "rehearsals/test_orders.py"
        shutil.copy(
            Path(__file__).with_name("test_migration_rehearsal.py"), self.rehearsal
        )
        manifest = self.root / ".versat/migrations/orders.json"
        data = json.loads((FIXTURES / "orders.json").read_text())
        manifest.write_text(json.dumps(data | {"migrations": []}))
        self.base = self.commit()
        shutil.copy(FIXTURES / "orders.json", manifest)
        (self.root / data["migrations"][0]["artifacts"][0]).write_text("Native fixture")
        (self.root / data["migrations"][0]["recovery"]).write_text(
            "Use verified backup"
        )
        self.head = self.commit()
        verify_cli(self.package, self.root)

    def execute(self, **changes):
        env = {
            "BASE_OID": self.base,
            "CANDIDATE_OID": self.head,
            "ORDERS_CHANGED": "yes",
        } | changes
        with patch.dict(os.environ, env), patch.object(runner, "PACKAGE", self.package):
            return runner.run_project(self.root)

    def test_exact_candidate_and_freshness(self):
        config = runner.contract.load_config(self.root)
        with patch.object(runner, "execute", side_effect=AssertionError):
            runner.inspect(self.root, config, config["inputs"])
        self.assertFalse((self.root / ".versat/validation-runs").exists())
        result, path = self.execute()
        self.assertTrue(result["readiness"], result)
        self.assertEqual(result["input_digest_before"], result["input_digest_after"])
        history = json.loads((path / "orders-history/stdout.txt").read_text())
        self.assertEqual(
            (history["base"], history["candidate"], history["service"]),
            (self.base, self.head, "orders"),
        )
        self.assertEqual(result["suites"][2]["counts"]["executed"], 3)
        for overrides in [
            {"BASE_OID": self.head},
            {"CANDIDATE_OID": self.base},
            {"ORDERS_CHANGED": ""},
            {"BASE_OID": "0" * 40},
        ]:
            result, _ = self.execute(**overrides)
            self.assertFalse(result["readiness"])
        self.assertTrue(
            self.execute(BASE_OID=self.head, ORDERS_CHANGED="no")[0]["readiness"]
        )
        self.rehearsal.write_text("raise RuntimeError")
        self.assertFalse(self.execute()[0]["readiness"])

    def test_required_suite_failures(self):
        for body in ["self.fail()", "self.skipTest('unavailable')"]:
            self.rehearsal.write_text(
                "import unittest\nclass Test(unittest.TestCase):\n    def test_run(self): "
                + body
                + "\n"
            )
            result, _ = self.execute(CANDIDATE_OID=self.commit())
            self.assertFalse(result["readiness"])
            self.assertEqual(result["suites"][1]["result"], "pass")
        shutil.copy(
            Path(__file__).with_name("test_migration_rehearsal.py"), self.rehearsal
        )
        simple_test(self.root, "self.fail()")
        result, _ = self.execute(CANDIDATE_OID=self.commit())
        self.assertFalse(result["readiness"])
        self.assertEqual(
            [s["result"] for s in result["suites"]], ["fail", "pass", "pass"]
        )
        cfg = runner.contract.load_config(self.root)
        cfg["suites"][1]["argv"][0] = "missing-migration-utility"
        with self.assertRaises(FileNotFoundError):
            runner.inspect(self.root, cfg, cfg["inputs"])


def load_tests(loader, tests, pattern):
    # Include the actual visibility and replay regressions in selected CHECK-003.
    # Full discovery already selects them from their own modules.
    if pattern == "test_migration_integration.py":
        tests.addTests(loader.loadTestsFromTestCase(test_ci.VisibilityCompositionTests))
        tests.addTest(
            test_private_candidate.CandidateTests(
                "test_full_archive_replay_and_ref_freshness"
            )
        )
    return tests
