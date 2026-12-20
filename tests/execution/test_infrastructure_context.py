"""Independent ownership, operational and validation coverage regressions."""

import json
from pathlib import Path
import sys
import tempfile
import unittest
import yaml
from check_terraform_reference import fixture, ROOT
from provider_fixture import git, snapshot

sys.path.insert(0, str(ROOT / "scripts/infrastructure"))
from discover import discover  # noqa: E402
from infrastructure.policy import BASE, LIVE, readiness, plan_findings  # noqa: E402
from infrastructure.native import counts, preflight  # noqa: E402
from provider import required_paths  # noqa: E402


class Stage(unittest.TestCase):
    def test_contexts(self):
        index = yaml.safe_load((ROOT / "standards/index.yaml").read_text())
        for profile in index["profiles"]:
            for technologies in ([], ["python", "fastapi"], ["terraform"]):
                manifest = dict(
                    project=dict(profile=profile, criticality="high"),
                    technologies=technologies,
                )
                paths = required_paths(manifest, index)
                self.assertIn("core/infrastructure.md", paths)
                self.assertEqual(
                    "technologies/terraform.md" in paths, "terraform" in technologies
                )
        with self.assertRaises(ValueError):
            required_paths(dict(manifest, technologies=["unknown"]), index)

    def test_use_target_commitments_and_retirement(self):
        decision = dict(
            owner="team",
            rationale="prelaunch",
            review="review.md",
            use="none",
            intended="none",
            target="development",
            stage="development",
            observations=dict.fromkeys(BASE, "pass"),
            commitments=[],
            defer={c: dict(reason="not live", trigger="first use") for c in LIVE},
        )

        def evaluate(stage="development", **overrides):
            return readiness(stage, {**decision, "stage": stage, **overrides})

        self.assertEqual(set(evaluate()["deferred"]), LIVE)
        for kw in [
            dict(use="internal"),
            dict(intended="customer"),
            dict(target="production"),
        ]:
            self.assertTrue(evaluate(**kw)["failed"])
            self.assertFalse(evaluate(**kw)["deferred"])
        for stage in (None, "unknown", "production", "deprecated"):
            self.assertTrue(evaluate(stage, target="staging")["unverified"])
        self.assertEqual(evaluate(commitments=["recovery"])["unverified"], ["recovery"])
        self.assertTrue(evaluate(defer={})["unverified"])
        self.assertTrue(evaluate(observations={"testing": "failed"})["failed"])
        retired = dict(retired=True, shutdown=True, retention=True, disposal=True)
        self.assertFalse(evaluate("deprecated", **retired)["unverified"])
        self.assertTrue(evaluate("deprecated", **retired, use="internal")["failed"])
        self.assertTrue(evaluate("deprecated", retired=True)["unverified"])
        self.assertTrue(readiness("production", decision)["unverified"])

    def test_inventory_mutations(self):
        with tempfile.TemporaryDirectory() as tmp:
            app, provider = Path(tmp) / "project", Path(tmp) / "provider"
            snapshot(provider)
            fixture(app, provider, True)
            base = git(app, "rev-parse", "HEAD")
            self.assertTrue(discover(app, base))
            inv = app / ".versat/infrastructure.yaml"
            for file, mutations in [
                (
                    inv,
                    [
                        lambda d: d["roots"].clear(),
                        lambda d: d["roots"].append(d["roots"][0]),
                        lambda d: d["roots"][0].update(path="../infra"),
                        lambda d: d["roots"][0].update(scope="different"),
                        lambda d: d["decision"].update(use="internal"),
                    ],
                ),
                (
                    app / ".versat/validation.yaml",
                    [
                        lambda d: d["required_suites"].remove("terraform"),
                        lambda d: d["inputs"]["exclude"].append("infra"),
                    ],
                ),
            ]:
                original = file.read_text()
                for mutate in mutations:
                    d = yaml.safe_load(original)
                    mutate(d)
                    file.write_text(yaml.safe_dump(d))
                    with self.assertRaises(ValueError):
                        discover(app, base)
                    file.write_text(original)
            (app / "rogue.tf").touch()
            with self.assertRaises(ValueError):
                discover(app, base)
            git(app, "add", "rogue.tf")
            with self.assertRaises(ValueError):
                discover(app, base)

    def test_state_and_plan(self):
        change = dict(
            address="service",
            action="update",
            private_data_public=False,
            access_reviewed=True,
            egress_restricted=True,
        )
        plan = dict(
            digest="b" * 64,
            repository="repo",
            revision="reviewed",
            inputs="input",
            providers="lock",
            modules="digest",
            account="account",
            workspace="target",
            lineage="lineage",
            serial=2,
            expires=101,
            reviewer="person",
            changes=[change],
        )
        actual = dict(
            plan,
            exclusive=True,
            encrypted=True,
            restricted=True,
            remote=True,
            versioned=True,
            identities_match=True,
            scheduled_drift=True,
            pre_change_drift=True,
            reconciled=True,
            authorized=True,
        )
        self.assertFalse(plan_findings(plan, actual, 100))
        for key in actual.keys() - {"expires"}:
            self.assertTrue(plan_findings(plan, {**actual, key: None}, 100), key)
        self.assertIn("expired", plan_findings(plan, actual, 101))
        for action in ("delete", "replace"):
            change["action"] = action
            self.assertIn("destructive", plan_findings(plan, actual, 100))
            self.assertFalse(
                plan_findings(dict(plan, destructive=["service"]), actual, 100)
            )
        unsafe = json.loads(
            (ROOT / "tests/fixtures/infrastructure/public-data.json").read_text()
        )
        self.assertIn(
            "network or access",
            plan_findings(
                dict(plan, changes=[unsafe]), dict(actual, changes=[unsafe]), 100
            ),
        )
        change.update(action="update", private_data_public=None)
        self.assertIn("network or access", plan_findings(plan, actual, 100))

    def test_preflight(self):
        terraform = dict(required_version="= 1.14.5")
        run = {"command": "${plan}", "assert": [{}]}
        docs = {
            "main.tf": {"terraform": [terraform]},
            "test.tftest.hcl": {"run": [{"contract": run}]},
        }
        expected = preflight(docs, {}, {})[0]
        for cmd in (None, "${apply}"):
            run["command"] = cmd
            with self.assertRaises(ValueError):
                preflight(docs, {}, {})
        run["command"] = "${plan}"
        for unsafe in [
            {"data": [{"external": {}}]},
            {"terraform": [dict(terraform, backend=[])]},
            {"resource": [{"terraform_data": {"x": {"provisioner": []}}}]},
            {"module": [{"floating": {"source": "git::example?ref=main"}}]},
        ]:
            with self.assertRaises(ValueError):
                preflight({**docs, "bad.tf": unsafe}, {}, {})
        rows = [
            dict(
                type="test_run",
                test_run=dict(
                    path="test.tftest.hcl",
                    run="contract",
                    status="pass",
                    progress="complete",
                ),
            ),
            dict(
                type="test_summary",
                test_summary=dict(
                    status="pass", passed=1, failed=0, errored=0, skipped=0
                ),
            ),
        ]
        payload = "\n".join(map(json.dumps, rows))
        self.assertEqual(counts(payload, expected), 1)
        for invalid in (
            "",
            "{",
            json.dumps(rows[1]),
            payload.replace("pass", "skip"),
            payload + "\n" + payload,
        ):
            with self.assertRaises(ValueError):
                counts(invalid, expected)
