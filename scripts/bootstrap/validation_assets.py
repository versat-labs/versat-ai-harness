"""Identify composable validation assets and existing workflow files for review."""

import argparse
import json
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PACKAGE / "validators/testing"))
from validate import read_yaml, safe_path, schema_check  # noqa: E402 - resolve modules from the pinned provider tree


def composition(root, observed_visibility=None):
    manifest = read_yaml(safe_path(root, ".versat/project.yaml"))
    schema_check(manifest, "project")
    visibility = manifest["project"]["visibility"]
    workflows = safe_path(root, ".github/workflows")
    inventory = sorted(
        p.relative_to(root).as_posix()
        for p in workflows.glob("*")
        if p.suffix.lower() in {".yml", ".yaml"}
    )
    assets = {"private": ["python"], "public": ["python", "public"], "internal": []}
    if "terraform" in manifest["technologies"]:
        assets[visibility].append("terraform")
    if observed_visibility is not None and visibility != observed_visibility:
        raise ValueError("Manifest visibility differs from the observed target")
    return {
        "visibility": visibility,
        "assets": assets[visibility],
        "workflow_files_to_review": inventory,
        "remote_visibility_observed": observed_visibility is not None,
        "readiness": "requires-review",
        "private_review": (
            [
                "reusable and mixed-purpose jobs",
                "inherited workflows",
                "optional reports",
                "branch protections and required status contexts",
            ]
            if visibility == "private"
            else []
        ),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument(
        "--observed-visibility", choices=("private", "public", "internal")
    )
    args = parser.parse_args()
    try:
        print(
            json.dumps(
                composition(args.root.resolve(), args.observed_visibility), indent=2
            )
        )
    except (ValueError, OSError) as exc:
        parser.exit(2, str(exc) + "\n")
