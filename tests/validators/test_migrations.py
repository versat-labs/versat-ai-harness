"""Exercise the public history comparator against real, disposable Git objects."""

from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
CLI = ROOT / "validators/migrations/validate.py"
SPEC = importlib.util.spec_from_file_location("migration_checks", CLI)
checks = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checks)
EXAMPLE = json.loads((ROOT / "tests/fixtures/migrations/orders.json").read_text())
FIRST = EXAMPLE["migrations"][0]
CONTRACT = dict(
    FIRST,
    sequence=2,
    id="remove",
    phase="contract",
    expansion=FIRST["id"],
    destructive=True,
    artifacts=["remove"],
)
FILL = dict(
    CONTRACT, id="copy", phase="backfill", destructive=False, artifacts=["copy"]
)


class Records(unittest.TestCase):
    def test_reject_ambiguous_json_and_untrusted_references(self):
        checks.HISTORY.check_schema(checks.HISTORY.schema)
        for raw in [b'{"service":"a","service":"b"}', b"\xff", b"{"]:
            with self.assertRaises(checks.Invalid):
                checks.parse_history(raw, "orders")
        for overrides in [
            {"scope": "bad key"},
            {"service": "billing"},
            {"owner": ""},
            {"schema_version": 2},
            {"command": "run"},
        ]:
            with self.assertRaises(checks.Invalid):
                checks.parse_history(json.dumps(EXAMPLE | overrides).encode(), "orders")
        for path in [
            "../file",
            "/absolute",
            "bad//path",
            "x/./y",
            "C:/x",
            "foo\\bar",
            "a\nb",
            "trailing/",
        ]:
            with self.subTest(path=path), self.assertRaises(checks.Invalid):
                checks.check_path(path)

    def test_phases_and_sequence(self):
        for entries in [
            [FIRST, dict(FIRST, sequence=2)],
            [dict(FIRST, sequence=2)],
            [dict(FIRST, sequence=True)],
            [dict(FIRST, destructive=True)],
            [dict(FIRST, artifacts=["a", "a"])],
            [dict(FIRST, recovery="")],
            [FIRST, dict(FILL, expansion="other")],
            [FIRST, dict(CONTRACT, destructive=False)],
            [FIRST, CONTRACT, dict(FILL, sequence=3)],
            [FIRST, CONTRACT, dict(CONTRACT, id="again", sequence=3)],
        ]:
            with self.subTest(entries=entries), self.assertRaises(checks.Invalid):
                checks.parse_history(
                    json.dumps(dict(EXAMPLE, migrations=entries)).encode(), "orders"
                )


class Histories(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def save(self):
        self.git("add", "-A")
        self.git(
            "-c",
            "user.name=Fixture",
            "-c",
            "user.email=test@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "--allow-empty",
            "-qm",
            "Fixture",
        )
        return self.git("rev-parse", "HEAD")

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q")
        self.empty = self.save()
        self.record = self.root / ".versat/migrations/orders.json"
        self.record.parent.mkdir(parents=True)
        self.record.write_text(json.dumps(dict(EXAMPLE, migrations=[])))
        self.base = self.save()
        self.record.write_text(json.dumps(EXAMPLE))
        self.artifact = self.root / FIRST["artifacts"][0]
        self.artifact.parent.mkdir(parents=True)
        self.artifact.write_text("#!/bin/sh\ntouch sentinel\n")
        self.artifact.chmod(0o755)
        self.recovery = self.root / FIRST["recovery"]
        self.recovery.parent.mkdir()
        self.recovery.write_text("Restore verified fixture")
        self.release = self.save()

    def result(self, code=0, diagnostic=None, **options):
        args = dict(
            root=self.root,
            base=self.base,
            candidate=self.release,
            service="orders",
            adopt=False,
            expect_change=False,
        )
        status, report = checks.evaluate(SimpleNamespace(**(args | options)))
        self.assertEqual(status, code, report)
        self.assertEqual(report.get("diagnostic"), diagnostic, report)
        return report

    def test_cli_is_deterministic_and_reads_only_commits(self):
        expected = hashlib.sha256(self.artifact.read_bytes()).hexdigest()
        self.artifact.write_text("dirty")
        self.record.write_text("dirty")
        command = [
            sys.executable,
            str(CLI),
            "--root",
            str(self.root),
            "--base",
            self.base,
            "--candidate",
            self.release,
            "--service",
            "orders",
            "--expect-change",
        ]
        output = subprocess.check_output(command)
        self.assertEqual(output, subprocess.check_output(command))
        data = json.loads(output)
        self.assertEqual(data["files"][FIRST["artifacts"][0]]["sha256"], expected)
        self.assertEqual(data["appended"], [FIRST["id"]])
        self.assertFalse((self.root / "sentinel").exists())
        self.assertEqual(self.artifact.read_text(), "dirty")
        self.assertNotIn(b"touch sentinel", output)

    def test_explicit_adoption_and_unknown_inputs(self):
        self.result(base=self.empty, adopt=True, candidate=self.base)
        self.result(2, "unregistered-service", base=self.empty)
        self.result(1, "already-registered", adopt=True)
        self.result(2, "base-unavailable", base="0" * 40, adopt=True)
        self.result(2, "candidate-unavailable", candidate="HEAD")
        self.result(1, "missing-history", candidate=self.empty)
        self.result(1, "invalid-service", service="../a")
        self.result(1, "migration-required", base=self.release, expect_change=True)
        self.assertEqual(self.result(base=self.release)["appended"], [])
        self.record.write_bytes(b" " * (1024 * 1024 + 1))
        self.result(1, "history-too-large", candidate=self.save())

    def test_files_modes_and_frozen_prefix(self):
        self.result(1, "history-rewritten", base=self.release, candidate=self.base)
        for override in [
            {"scope": "elsewhere"},
            {"baseline": "new"},
            {"migrations": [dict(FIRST, id="other")]},
        ]:
            self.record.write_text(json.dumps(EXAMPLE | override))
            self.result(
                1, "history-rewritten", base=self.release, candidate=self.save()
            )
        self.record.write_text(json.dumps(dict(EXAMPLE, owner="new")))
        self.result(base=self.release, candidate=self.save())
        self.artifact.chmod(0o644)
        self.result(1, "history-rewritten", base=self.release, candidate=self.save())
        self.artifact.chmod(0o755)
        self.recovery.write_text("modified")
        self.result(1, "history-rewritten", base=self.release, candidate=self.save())
        self.recovery.write_bytes(b"")
        self.result(1, "empty-artifact", candidate=self.save())
        self.recovery.unlink()
        self.result(1, "missing-artifact", candidate=self.save())
        self.recovery.symlink_to("../changes/add-address.v2")
        self.result(1, "unsafe-file", candidate=self.save())

    def test_correction_preserves_native_bytes(self):
        self.artifact.write_bytes(b"new content")
        self.result(1, "history-rewritten", base=self.release, candidate=self.save())
        self.artifact.write_bytes(b"#!/bin/sh\ntouch sentinel\n")
        correction = dict(FIRST, sequence=2, id="fix", artifacts=["correction"])
        (self.root / "correction").write_bytes(b"new content")
        self.record.write_text(
            json.dumps(dict(EXAMPLE, migrations=[FIRST, correction]))
        )
        report = self.result(
            base=self.release, candidate=self.save(), expect_change=True
        )
        self.assertEqual(report["appended"], ["fix"])

    def test_contract_requires_prior_release(self):
        self.record.write_text(
            json.dumps(
                dict(EXAMPLE, migrations=[FIRST, FILL, dict(CONTRACT, sequence=3)])
            )
        )
        for file in ("copy", "remove"):
            (self.root / file).write_text(file)
        candidate = self.save()
        self.result(1, "premature-contract", candidate=candidate)
        self.assertEqual(
            self.result(base=self.release, candidate=candidate)["appended"],
            ["copy", "remove"],
        )

    def test_two_scopes_and_native_formats(self):
        other = deepcopy(EXAMPLE)
        other.update(service="ledger", scope="documents")
        other["migrations"][0]["artifacts"] = ["ledger.json"]
        self.record.with_name("ledger.json").write_text(json.dumps(other))
        (self.root / "ledger.json").write_text('{"nested":true}')
        head = self.save()
        orders = self.result(candidate=head)
        ledger = self.result(
            service="ledger", base=self.empty, candidate=head, adopt=True
        )
        self.assertEqual(orders["appended"], ledger["appended"])
        self.assertNotIn("ledger.json", orders["files"])
        self.assertNotIn(FIRST["artifacts"][0], ledger["files"])
        self.recovery.write_text("modified")
        for service in ("orders", "ledger"):
            self.result(
                1,
                "history-rewritten",
                base=head,
                candidate=self.save(),
                service=service,
            )
