from copy import deepcopy
from provider_fixture import make_lock, snapshot, verify_cli
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import yaml
from support import PACKAGE, runner
import provider

GOOD = """def charge(seen, key, amount):
    if not key or amount <= 0:
        raise ValueError("key and positive amount required")
    if key in seen:
        return False
    seen.add(key)
    return True
"""
TESTS = """import unittest
from src.payment import charge
class Payment(unittest.TestCase):
    def test_new(self): self.assertTrue(charge(set(), 'a', 1))
    def test_duplicate(self):
        seen=set(); charge(seen,'a',1)
        self.assertFalse(charge(seen,'a',1))
    def test_boundary(self):
        with self.assertRaises(ValueError): charge(set(),'a',0)
    def test_error(self):
        with self.assertRaises(ValueError): charge(set(),'',1)
"""


class ConsumerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(
            PACKAGE / "project-templates/base", self.root, dirs_exist_ok=True
        )
        shutil.copytree(
            PACKAGE / "project-templates/artifacts/validation/python",
            self.root,
            dirs_exist_ok=True,
        )
        (self.root / "src").mkdir()
        (self.root / "tests").mkdir()
        (self.root / "src/payment.py").write_text(GOOD)
        (self.root / "tests/test_payment.py").write_text(TESTS)

    def test_reference_and_seeded_regressions(self):
        baseline, _ = runner.run_project(self.root)
        self.assertEqual(baseline["result"], "pass")
        for mutant in [
            GOOD.replace("if key in seen:", "if False:"),
            GOOD.replace("amount <= 0", "amount < 0"),
            GOOD.replace("not key or ", ""),
        ]:
            (self.root / "src/payment.py").write_text(mutant)
            result, _ = runner.run_project(self.root)
            self.assertEqual(result["result"], "fail")
        (self.root / "src/payment.py").write_text(GOOD)
        result, _ = runner.run_project(self.root)
        self.assertEqual(result["result"], "pass")

    def test_adequate_coverage_reuse_and_missing_history(self):
        tests = self.root / "tests/test_payment.py"
        original = tests.read_bytes()
        runner.run_project(self.root)
        runner.run_project(self.root)
        self.assertEqual(tests.read_bytes(), original)
        tests.write_text(TESTS.split("    def test_duplicate")[0])
        (self.root / "src/payment.py").write_text(
            GOOD.replace("if key in seen:", "if False:")
        )
        insufficient, _ = runner.run_project(self.root)
        self.assertEqual(insufficient["result"], "pass")
        # Full command success cannot establish semantic coverage. Add the missing retained check.
        tests.write_text(TESTS)
        covered, _ = runner.run_project(self.root)
        self.assertEqual(covered["result"], "fail")

    def test_custom_command_preserved_and_rollback(self):
        config_path = self.root / ".versat/validation.yaml"
        original = config_path.read_bytes()
        config = yaml.safe_load(original)
        config["suites"][0]["argv"] += ["-p", "test_payment.py"]
        config_path.write_text(yaml.safe_dump(config))
        expected = config_path.read_bytes()
        result, _ = runner.run_project(self.root)
        self.assertEqual(result["result"], "pass")
        self.assertEqual(config_path.read_bytes(), expected)
        config_path.write_bytes(original)
        self.assertEqual(runner.run_project(self.root)[0]["result"], "pass")

    def test_provider_rejects_unresolved_pin(self):
        with self.assertRaises(ValueError):
            provider.verify(self.root)

    def test_manual_and_replacement_dispositions_require_review(self):
        # Reuse the canonical SDD fixture so this integration does not invent a second policy.
        sys.path.insert(0, str(PACKAGE / "tests/validators"))
        import test_sdd_v3

        for method in (
            "test_manual_check_needs_reason_and_observed_result",
            "test_supersession_uses_local_replacement",
            "test_unapproved_exclusion_is_rejected",
        ):
            case = test_sdd_v3.V3Tests(method)
            result = unittest.TestResult()
            case.run(result)
            self.assertTrue(
                result.wasSuccessful(), (method, result.errors, result.failures)
            )

    def prepare_locked_provider(self, package):
        snapshot(package)
        identity = {
            "schema_version": 3,
            "project": {
                "name": "fixture",
                "description": "Synthetic consumer",
                "profile": "software",
                "owner": "Synthetic",
                "visibility": "private",
                "criticality": "medium",
                "lifecycle_stage": "development",
            },
            "technologies": ["python"],
        }
        lock = make_lock(package, identity)
        (self.root / ".versat/project.yaml").write_text(yaml.safe_dump(identity))
        (self.root / ".versat/standards.lock").write_text(yaml.safe_dump(lock))
        self.assertEqual(provider.verify(self.root, package)["result"], "pass")

    def test_translation_adoption(self):
        example = PACKAGE / "tests/fixtures/localization"
        shutil.copytree(example, self.root, dirs_exist_ok=True)
        assets = PACKAGE / "project-templates/artifacts/validation/localization"
        shutil.copy2(
            assets / "check.sh", self.root / "scripts/validate/translations.sh"
        )
        config_path = self.root / ".versat/validation.yaml"
        config = yaml.safe_load(config_path.read_text())
        translation = yaml.safe_load((assets / "suite.yaml").read_text())
        config["suites"].append(translation)
        config["required_suites"].append(translation["id"])
        config["inputs"]["include"].extend(["messages", "guides", "screen.py"])
        config_path.write_text(yaml.safe_dump(config))
        with tempfile.TemporaryDirectory() as directory:
            package = Path(directory)
            self.prepare_locked_provider(package)
            (self.root / "CHANGELOG.md").write_text("# Changelog\n\n## [Unreleased]\n")
            for args in (
                ["init", "-q"],
                ["add", "."],
                [
                    "-c",
                    "user.name=Fixture",
                    "-c",
                    "user.email=fixture@example.invalid",
                    "-c",
                    "commit.gpgsign=false",
                    "commit",
                    "-qm",
                    "Adopt translation validation",
                ],
            ):
                subprocess.run(["git", *args], cwd=self.root, check=True)

            def run(expected_code):
                process = subprocess.run(
                    ["bash", "scripts/validate/run.sh", "--quality-base", "HEAD"],
                    cwd=self.root,
                    env={
                        **os.environ,
                        "VERSAT_HARNESS_ROOT": str(package),
                        "PYTHON": sys.executable,
                    },
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(
                    process.returncode, expected_code, (process.stdout, process.stderr)
                )
                report_path = Path(
                    json.loads(process.stdout.splitlines()[-1])["report"]
                )
                return json.loads(report_path.read_text()), report_path.parent

            report, _ = run(0)
            self.assertEqual([s["result"] for s in report["suites"]], ["pass", "pass"])
            (self.root / "guides/start.pt.md").unlink()
            (self.root / "src/payment.py").write_text(
                GOOD.replace("return True", "return False")
            )
            report, _ = run(1)
            self.assertEqual([s["result"] for s in report["suites"]], ["fail", "fail"])
            (self.root / "src/payment.py").write_text(GOOD)
            shutil.copy2(
                example / "guides/start.pt.md", self.root / "guides/start.pt.md"
            )
            translation["argv"].append("--docs-only")
            config["inputs"]["include"].remove("messages")
            config["inputs"]["include"].remove("screen.py")
            config_path.write_text(yaml.safe_dump(config))
            (self.root / "tests/test_screen.py").unlink()
            (self.root / "screen.py").unlink()
            shutil.rmtree(self.root / "messages")
            (self.root / "CHANGELOG.md").write_text(
                "# Changelog\n\n## [Unreleased]\n\n- Document translation checks.\n"
            )
            _, runs = run(0)
            self.assertTrue(
                any(
                    "ui: inapplicable" in log.read_text()
                    for log in runs.rglob("stdout*")
                )
            )
            (self.root / "guides").rename(self.root / "unpublished")
            report, _ = run(1)
            self.assertEqual([s["result"] for s in report["suites"]], ["pass", "fail"])

    def test_clean_provider_resolves_canonical_index(self):
        with tempfile.TemporaryDirectory() as directory:
            package = Path(directory)
            self.prepare_locked_provider(package)

            def project_git(*args):
                return subprocess.check_output(
                    ["git", "-C", str(self.root), *args], text=True
                ).strip()

            script = self.root / "scripts/validate/run.sh"
            adopted = script.read_bytes()
            script.write_text(
                "#!/bin/bash\nset -eu\n"
                '"$PYTHON" "$VERSAT_HARNESS_ROOT/scripts/testing/provider.py" --root .\n'
                'exec "$PYTHON" "$VERSAT_HARNESS_ROOT/scripts/testing/run.py" run --root . "$@"\n'
            )
            original = script.read_bytes()
            custom = self.root / ".versat/validation.yaml"
            cfg = yaml.safe_load(custom.read_text())
            cfg["suites"][0]["argv"] += ["-p", "test_payment.py"]
            custom.write_text(yaml.safe_dump(cfg))
            custom_before = custom.read_bytes()
            changelog = self.root / "CHANGELOG.md"
            changelog.write_text("# Changelog\n\n## [Unreleased]\n")
            project_git("init", "-q")
            project_git("add", ".")
            project_git(
                "-c",
                "user.name=Synthetic",
                "-c",
                "user.email=fixture@example.invalid",
                "-c",
                "commit.gpgsign=false",
                "commit",
                "-qm",
                "Consumer before adoption",
            )
            project_git(
                "update-ref",
                "refs/remotes/origin/main",
                project_git("rev-parse", "HEAD"),
            )
            script.write_bytes(adopted)
            source = self.root / "src/payment.py"
            source.write_text(GOOD + '\n\nDEFAULT_CURRENCY = "PYG"\n')

            def run(*args, **environment):
                return subprocess.run(
                    ["bash", str(script), *args],
                    cwd=self.root,
                    env={
                        **os.environ,
                        "VERSAT_HARNESS_ROOT": str(package),
                        "PYTHON": sys.executable,
                        **environment,
                    },
                    capture_output=True,
                    text=True,
                )

            base = ("--quality-base", "origin/main")
            no_note = run(*base)
            self.assertEqual(no_note.returncode, 1, (no_note.stdout, no_note.stderr))
            self.assertIn("Add a new entry", no_note.stderr)
            self.assertEqual(
                json.loads(no_note.stdout.splitlines()[-1])["result"], "pass"
            )
            partial = run("--suite", "unit")
            self.assertEqual(partial.returncode, 0, (partial.stdout, partial.stderr))
            self.assertEqual(
                json.loads(partial.stdout.splitlines()[-1])["scope"], "targeted"
            )
            self.assertIn("Targeted suites only", partial.stderr)
            changelog.write_text(
                "# Changelog\n\n## [Unreleased]\n\n- Define the default currency.\n"
            )
            result = run(*base)
            self.assertEqual(result.returncode, 0, (result.stdout, result.stderr))
            self.assertIn("checking 1 changed Python source", result.stderr)
            self.assertEqual(
                json.loads(result.stdout.splitlines()[-1])["scope"], "full"
            )
            previous = project_git("rev-parse", "HEAD")
            project_git(
                "add", "CHANGELOG.md", "src/payment.py", "scripts/validate/run.sh"
            )
            project_git(
                "-c",
                "user.name=Synthetic",
                "-c",
                "user.email=fixture@example.invalid",
                "-c",
                "commit.gpgsign=false",
                "commit",
                "-qm",
                "Adopt consumer quality validation",
            )
            event = self.root / "push.json"
            event.write_text(
                json.dumps(
                    {
                        "ref": "refs/heads/feature",
                        "before": previous,
                        "after": project_git("rev-parse", "HEAD"),
                        "repository": {"default_branch": "main"},
                    }
                )
            )
            ci = run(
                "--execution",
                "ci",
                VERSAT_QUALITY_EVENT=str(event),
                GITHUB_EVENT_NAME="push",
            )
            self.assertEqual(ci.returncode, 0, (ci.stdout, ci.stderr))
            self.assertIn(f"Quality comparison base: {previous}", ci.stderr)
            self.assertEqual(json.loads(ci.stdout.splitlines()[-1])["scope"], "full")

            source.write_text(
                GOOD.replace("return True", "return False")
                + '\n\nDEFAULT_CURRENCY = "PYG"\n'
            )
            regression = run(*base)
            self.assertEqual(
                regression.returncode, 1, (regression.stdout, regression.stderr)
            )
            self.assertIn("found a new Unreleased entry", regression.stderr)
            self.assertIn("All checks passed!", regression.stderr)
            self.assertEqual(
                json.loads(regression.stdout.splitlines()[-1])["result"], "fail"
            )
            source.write_text(GOOD)
            script.write_bytes(original)
            restored = run()
            self.assertEqual(restored.returncode, 0, (restored.stdout, restored.stderr))
            self.assertEqual(custom.read_bytes(), custom_before)
            (package / "standards/core/testing.md").write_text("changed")
            with self.assertRaises(ValueError):
                provider.verify(self.root, package)


class ProviderContractTests(unittest.TestCase):
    def test_migration_policy_follows_ownership_without_engine_registration(self):
        path = "core/database-migrations.md"
        index = yaml.safe_load((PACKAGE / "standards/index.yaml").read_text())
        self.assertEqual(index["core"]["always"].count(path), 1)
        previous = self.package.parent / "previous"
        core = deepcopy(index["core"])
        core["always"].remove(path)
        snapshot(previous, {"core": core})
        self.lock.write_text(yaml.safe_dump(make_lock(previous, self.identity)))
        snapshot(self.package)
        self.assertNotIn(path, provider.verify(self.root, previous)["standards"])
        with self.assertRaises(ValueError):
            provider.verify(self.root, self.package)
        for profile in index["profiles"]:
            for level in index["criticality"]:
                for tech in ([], ["python"], ["python", "fastapi", "postgres"]):
                    with self.subTest(profile=profile, level=level, tech=tech):
                        self.identity["technologies"] = tech
                        self.identity["project"].update(
                            profile=profile, criticality=level
                        )
                        self.project.write_text(yaml.safe_dump(self.identity))
                        self.pin()
                        paths = provider.verify(self.root, self.package)["standards"]
                        self.assertEqual(paths.count(path), 1)
                        self.assertEqual(paths.count("core/dependencies.md"), 1)
                        self.assertEqual(
                            "technologies/postgres.md" in paths, "postgres" in tech
                        )
        self.assertFalse((self.root / ".versat/migrations").exists())

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "consumer"
        self.package = Path(temp.name) / "provider"
        shutil.copytree(PACKAGE / "project-templates/base", self.root)
        self.project = self.root / ".versat/project.yaml"
        self.lock = self.root / ".versat/standards.lock"
        self.identity = yaml.safe_load(self.project.read_text())

    def pin(self):
        lock = make_lock(self.package, self.identity)
        self.lock.write_text(yaml.safe_dump(lock))
        return lock

    def test_shipped_base_and_overlapping_technologies(self):
        snapshot(self.package)
        index = yaml.safe_load((self.package / "standards/index.yaml").read_text())
        self.assertEqual(index["schema_version"], 2)
        self.assertNotIn("domains", index)
        self.assertFalse(list((self.package / "standards/domains").glob("*.md")))
        self.assertEqual(self.identity["technologies"], [])
        self.assertEqual(self.identity["schema_version"], 3)
        self.assertNotIn("domain", self.identity["project"])
        for tech in ([], ["python", "fastapi"], ["fastapi", "python"]):
            if tech:
                self.identity["technologies"] = tech
                self.project.write_text(yaml.safe_dump(self.identity))
            lock = self.pin()
            result = verify_cli(self.package, self.root)
            self.assertEqual(
                result["standards"], [s["path"] for s in lock["standards"]]
            )
            self.assertEqual(result["standards"].count("core/observability.md"), 1)
            if tech:
                self.assertEqual(result["standards"].count("technologies/python.md"), 1)
                self.assertIn("technologies/fastapi.md", result["standards"])
            else:
                self.assertEqual(
                    self.project.read_bytes(),
                    (
                        PACKAGE / "project-templates/base/.versat/project.yaml"
                    ).read_bytes(),
                )

    def test_composed_profiles_share_identity(self):
        from jsonschema import Draft202012Validator

        templates = PACKAGE / "project-templates"
        schema = yaml.safe_load((PACKAGE / "schemas/project.schema.yaml").read_text())
        index = yaml.safe_load((PACKAGE / "standards/index.yaml").read_text())
        self.assertEqual(
            set(index["profiles"]),
            set(schema["properties"]["project"]["properties"]["profile"]["enum"]),
        )
        for profile in index["profiles"]:
            with self.subTest(profile=profile):
                target = self.root.parent / profile
                shutil.copytree(templates / "base", target)
                modules = [profile]
                if profile == "hybrid":
                    composition = yaml.safe_load(
                        (templates / "hybrid/composition.yaml").read_text()
                    )
                    self.assertEqual(
                        composition["extends"], ["base", "software", "agent"]
                    )
                    modules = composition["extends"][1:]
                for module in modules:
                    overlay = templates / module
                    structure = yaml.safe_load((overlay / "structure.yaml").read_text())
                    self.assertEqual(structure["extends"], ["base"])
                    for folder in structure["directories"]:
                        (target / folder).mkdir(parents=True, exist_ok=True)
                    shutil.copytree(
                        overlay,
                        target,
                        dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("structure.yaml"),
                    )
                self.assertEqual(
                    (target / ".versat/project.yaml").read_bytes(),
                    self.project.read_bytes(),
                )
                identity = yaml.safe_load((target / ".versat/project.yaml").read_text())
                identity["project"]["profile"] = profile
                Draft202012Validator(schema).validate(identity)
                if profile == "hybrid":
                    self.assertTrue((target / "src").is_dir())
                    self.assertTrue((target / ".agents/skills").is_dir())

    def test_invalid_identity(self):
        snapshot(self.package)
        self.pin()
        for field, value, reason in [
            ("domain", "finance", "obsolete project.domain"),
            ("profile", "other", "profile"),
            ("criticality", "other", "criticality"),
            ("unexpected", True, "unexpected"),
            ("owner", None, "owner"),
        ]:
            with self.subTest(field=field):
                identity = deepcopy(self.identity)
                if value is None:
                    del identity["project"][field]
                else:
                    identity["project"][field] = value
                self.project.write_text(yaml.safe_dump(identity))
                self.assertIn(
                    reason, verify_cli(self.package, self.root, 2)["reason"].lower()
                )
        for overrides, reason in [
            ({"schema_version": 1}, "schema_version"),
            ({"technologies": ["missing"]}, "technologies/missing"),
        ]:
            self.project.write_text(yaml.safe_dump(self.identity | overrides))
            self.assertIn(reason, verify_cli(self.package, self.root, 2)["reason"])

    def test_wrong_index(self):
        for i, update in enumerate(({"schema_version": 1}, {"domains": {}})):
            self.package = self.package.parent / f"provider-{i}"
            snapshot(self.package, update)
            self.pin()
            self.assertIn(
                "index version 2", verify_cli(self.package, self.root, 2)["reason"]
            )

    def test_invalid_pin_or_lock_blocks_wrapper(self):
        snapshot(self.package)
        original = self.pin()
        first = original["standards"][0]
        shutil.copytree(
            PACKAGE / "project-templates/artifacts/validation/python",
            self.root,
            dirs_exist_ok=True,
        )
        sentinel = self.root / "suite-started"
        (self.root / "tests").mkdir()
        (self.root / "src").mkdir()
        (self.root / "tests/test_sentinel.py").write_text(
            "import unittest\nfrom pathlib import Path\n"
            "class Sentinel(unittest.TestCase):\n"
            "    def test_started(self):\n"
            "        Path('suite-started').touch()\n"
        )

        def wrapper():
            return subprocess.run(
                ["bash", "scripts/validate/run.sh", "--suite", "unit"],
                cwd=self.root,
                env=dict(
                    os.environ,
                    PYTHON=sys.executable,
                    VERSAT_HARNESS_ROOT=str(self.package),
                ),
                capture_output=True,
                text=True,
            )

        def blocked(lock, reason):
            self.lock.write_text(yaml.safe_dump(lock))
            run = wrapper()
            self.assertEqual(run.returncode, 2, (run.stdout, run.stderr))
            report = json.loads(run.stdout)
            self.assertEqual(report["result"], "unverified")
            self.assertIn(reason, report["reason"])
            self.assertFalse(sentinel.exists())
            self.assertFalse((self.root / ".versat/validation-runs").exists())

        for key, value, reason in [
            ("commit", "unresolved", "full commit"),
            ("commit", "0" * 40, "locked commit"),
            ("version", "999.0.0", "provider version"),
        ]:
            blocked(original | {"harness": original["harness"] | {key: value}}, reason)
        rows = original["standards"]
        for invalid, reason in [
            (rows[1:], "index resolution"),
            (rows + [first | {"path": "profiles/library.md"}], "index resolution"),
            (rows + [first], "Duplicate"),
            (rows + [first | {"digest": "0" * 64}], "index resolution"),
            (rows + [first | {"path": "domains/sales.md"}], "domains/sales.md"),
            ([first | {"version": "999.0.0"}] + rows[1:], first["path"]),
            ([first | {"digest": "0" * 64}] + rows[1:], first["path"]),
        ]:
            blocked(original | {"standards": invalid}, reason)
        (self.package / "dirty").touch()
        blocked(original, "must be clean")
        (self.package / "dirty").unlink()
        valid = wrapper()
        self.assertEqual(valid.returncode, 0, (valid.stdout, valid.stderr))
        self.assertTrue(sentinel.exists())
