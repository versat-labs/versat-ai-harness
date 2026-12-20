"""Rehearse full consumer validation on isolated synthetic Git trees."""

from pathlib import Path
import json
import os
import shutil
import subprocess
import tempfile
import yaml
from provider_fixture import ROOT, git, make_lock, snapshot

FIXTURES = ROOT / "tests/fixtures/infrastructure"
ASSETS = ROOT / "project-templates/artifacts/validation"
MARKER = "PRIVATE_FIXTURE_SENTINEL"


def commit_all(root):
    git(root, "add", ".")
    git(
        root,
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=review@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-qm",
        "Review",
    )
    return git(root, "rev-parse", "HEAD")


def fixture(app, package, development=False):
    shutil.copytree(ROOT / "project-templates/base", app)
    shutil.copytree(ASSETS / "python", app, dirs_exist_ok=True)
    git(app, "init", "-q")
    (app / "src").mkdir()
    (app / "tests").mkdir()
    (app / "tests/test_sample.py").write_text(
        "import unittest\n\n\nclass Retained(unittest.TestCase):\n    def test_contract(self):\n        self.assertTrue(True)\n"
    )
    (app / ".gitignore").write_text(".versat/validation-runs/\n")
    base = commit_all(app)
    (app / "CHANGELOG.md").write_text(
        "# Changes\n\n## [Unreleased]\n\n- Add reviewed service targets.\n"
    )
    project = app / ".versat/project.yaml"
    config = app / ".versat/validation.yaml"
    data = yaml.safe_load(project.read_text())
    stage = "development" if development else "production"
    data["project"].update(
        owner="fixture", lifecycle_stage=stage, visibility="private", name="fixture"
    )
    data["technologies"] = ["terraform"]
    project.write_text(yaml.safe_dump(data))
    (app / ".versat/standards.lock").write_text(
        yaml.safe_dump(make_lock(package, data))
    )
    validation = yaml.safe_load(config.read_text())
    validation["required_suites"].append("terraform")
    validation["suites"].append(
        yaml.safe_load((ASSETS / "terraform/suite.yaml").read_text())
    )
    validation["inputs"]["include"] += [
        "infra",
        "decision.md",
        "runbook.md",
        ".versat/infrastructure.yaml",
    ]
    config.write_text(yaml.safe_dump(validation))
    for name in ("decision", "runbook"):
        (app / (name + ".md")).write_text(
            "Synthetic owner fixture. Offline rehearsal only.\n"
        )
    use = "none" if development else "internal"
    controls = ["availability", "monitoring", "rollout", "recovery"]
    observations = dict.fromkeys(
        ["ownership", "security", "testing", "backup_review"], "pass"
    )
    defer = {}
    if development:
        defer = {
            k: dict(
                reason="No operational use",
                trigger="Before first use or new commitment",
            )
            for k in controls
        }
    else:
        observations.update(dict.fromkeys(controls, "pass"))
    decision = dict(
        owner="fixture",
        review="decision.md",
        runbook="runbook.md",
        rationale="Synthetic rehearsal",
        stage=stage,
        use=use,
        intended=use,
        target=stage,
        commitments=[],
        observations=observations,
        defer=defer,
    )
    roots = []
    for path in (
        ["mvp"]
        if development
        else ["production/azure", "production/google", "production/aws", "supabase"]
    ):
        shutil.copytree(FIXTURES / path, app / "infra" / path)
        roots.append(
            dict(
                owner="fixture",
                path="infra/" + path,
                target=stage,
                scope=path,
                capabilities=["cms", "list"] if development else [path],
                cli="1.14.5",
                integrity="288cee1f5cc6d6c189c523427976f753e526b69ea2dfc016bd1de8a9fa8e2ad3",
                drift_days=7,
            )
        )
    inventory = dict(
        schema_version=1,
        decision=decision,
        roots=roots,
        modules=[],
        fixtures=[],
        retirements=[],
    )
    (app / ".versat/infrastructure.yaml").write_text(yaml.safe_dump(inventory))
    commit_all(app)
    return base


def exercise(app, package, dev):
    base = fixture(app, package, dev)

    def check(expect, *extra):
        result = subprocess.run(
            ["bash", "scripts/validate/run.sh", "--quality-base", base, *extra],
            cwd=app,
            env=dict(os.environ, VERSAT_HARNESS_ROOT=str(package)),
            capture_output=True,
            timeout=900,
        )
        output = result.stdout + result.stderr
        reports = list((app / ".versat/validation-runs").rglob("result.json"))
        if not reports or any(
            MARKER.encode() in f.read_bytes()
            for f in (app / ".versat/validation-runs").rglob("*")
            if f.is_file()
        ):
            raise AssertionError("Missing reports or synthetic marker escaped")
        if expect and not extra:
            report = json.loads(result.stdout.splitlines()[-1])["report"]
            path = Path(report).parent / "terraform/counts.json"
            count = json.loads(path.read_text())["executed"]
            if count != (1 if dev else 4):
                raise AssertionError("Unexpected test count")
            print("mock plans", count, flush=True)
        if MARKER.encode() in output or (result.returncode == 0) != expect:
            raise AssertionError(
                "Unexpected result, inspect restricted fixture"
                if MARKER.encode() in output
                else output[-1400:]
            )
        print(app.name, extra or "full", result.returncode, flush=True)

    check(True)
    if dev:
        path = app / "infra/mvp/contract.tftest.hcl"
        path.write_text(
            path.read_text().replace("command = plan", "command = apply")
            + "\n# "
            + MARKER
        )
        check(True, "--suite", "unit")
        check(False)
    else:
        path = app / "infra/production/azure/main.tf"
        path.write_text(
            path.read_text().replace("public_data = false", "public_data = true")
        )
        check(False)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        package = work / "provider"
        snapshot(package)
        exercise(work / "development", package, True)
        exercise(work / "production", package, False)
