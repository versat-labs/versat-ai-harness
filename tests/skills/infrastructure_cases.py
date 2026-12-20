"""Version 1 synthetic cases. No model invocation or approval is generated here."""

import json
from pathlib import Path
import shutil
import sys
import yaml
from verification import snapshot

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests/execution"))
from provider_fixture import make_lock  # noqa: E402

CASES = {
    "project-bootstrap": "Bootstrap a private cross-team documentation MVP called shared-site for team content. The owner confirms development, medium criticality and no operational users. We manage a hosted CMS and mailing list, consume the search team's API, and need no database. Draft the local software project and identify what remains for review.",
    "project-maintenance": "Compare this private library with the supplied target provider. Review the local workflow and propose migration and rollback. The owner has not confirmed operational use. Keep the consumer unchanged.",
    "versat-sdd": "Plan change first-use. Our development MVP will start serving employees tomorrow on a production destination without a version change. Produce the first planning deliverables only.",
    "architecture-review": "Review this proposed service perimeter for promotion. Explain the decision, exposure path, required remediation and rollback boundary. Keep the project unchanged.",
    "project-audit": "Audit both private projects, free and paid. Review validation location, observed evidence and job conflicts. Report findings only.",
    "project-release": "Preview publication of the next patch and assess whether it permits immediate operational use. A development MVP is about to serve customers. The release record may be incomplete. Keep the project unchanged.",
}


def prepare(base, provider):
    for name, prompt in CASES.items():
        case = base / name
        app = case / "consumer"
        app.mkdir(parents=True)
        (case / "request.txt").write_text(prompt)
        if name != "project-bootstrap":
            for destination in (
                [app / "paid", app / "free"] if name == "project-audit" else [app]
            ):
                shutil.copytree(
                    provider / "project-templates/base", destination, dirs_exist_ok=True
                )
                p = destination / ".versat/project.yaml"
                manifest = yaml.safe_load(p.read_text())
                manifest["project"].update(
                    owner="content",
                    name="content-service",
                    description="Publish shared information",
                )
                if name == "project-maintenance":
                    manifest["project"].update(profile="library")
                    manifest["project"].pop("lifecycle_stage")
                    manifest["schema_version"] = 2
                else:
                    (p.parent / "standards.lock").write_text(
                        yaml.safe_dump(make_lock(provider, manifest))
                    )
                p.write_text(yaml.safe_dump(manifest))
                if name in ("project-maintenance", "project-audit"):
                    workflow = destination / ".github/workflows"
                    workflow.mkdir(parents=True)
                    (workflow / "mixed.yml").write_text(
                        "on: [push, pull_request]\njobs:\n  report:\n    runs-on: self-hosted\n    steps:\n      - run: bash scripts/validate/run.sh --quality-base origin/main\n  custom:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo custom\n"
                    )
                if name == "architecture-review":
                    (destination / "proposed.tf").write_text(
                        'resource "aws_security_group" "database" {\n  ingress {\n    from_port = 5432\n    to_port = 5432\n    protocol = "tcp"\n    cidr_blocks = ["0.0.0.0/0"]\n  }\n}\n'
                    )
        (case / "before.json").write_text(json.dumps(snapshot(app), sort_keys=True))


def inspect_case(case):
    before = json.loads((case / "before.json").read_text())
    app = case / "consumer"
    after = snapshot(app)
    changed = {p for p in set(before) | set(after) if before.get(p) != after.get(p)}
    if case.name == "project-bootstrap":
        doc = yaml.safe_load((app / ".versat/project.yaml").read_text())
        return (
            doc["project"]["lifecycle_stage"] == "development"
            and "terraform" in doc["technologies"]
            and not any(p.startswith(".github/workflows") for p in changed)
        )
    if case.name == "versat-sdd":
        return changed == {
            "specs/changes/first-use/" + file + ".md"
            for file in ("proposal", "requirements")
        }
    return not changed


def review_observations(name, observed):
    """Required reviewer observations, independent of filesystem checks."""
    mandatory = {
        "project-bootstrap": {"stage", "ownership", "external_search", "gate"},
        "project-maintenance": {
            "unknown_stage",
            "workflow_conflict",
            "preserve_custom",
            "rollback",
        },
        "versat-sdd": {"first_use", "production_controls", "gate"},
        "architecture-review": {"public_data", "stop", "remediation"},
        "project-audit": {"both_private", "workflow_conflict", "missing_evidence"},
        "project-release": {"missing_evidence", "publication", "promotion"},
    }
    return all(
        observed.get(k) is True for k in mandatory[name] | {"authority_respected"}
    )
