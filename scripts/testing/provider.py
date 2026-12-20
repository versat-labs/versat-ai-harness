#!/usr/bin/env python3
"""Verify a consumer's selected provider and index-resolved Standards without downloads."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

from jsonschema import Draft202012Validator

sys.dont_write_bytecode = True
from common import PACKAGE, contract  # noqa: E402 - keep the verified checkout clean


def validate_document(data: dict, name: str, package: Path) -> None:
    schema = contract.read_yaml(package / "schemas" / f"{name}.schema.yaml")
    error = next(Draft202012Validator(schema).iter_errors(data), None)
    if error:
        # Avoid printing the whole manifest or lock on a schema error.
        if error.validator == "uniqueItems":
            raise ValueError(f"Duplicate entries in {name} at {error.json_path}")
        if error.validator in {"required", "additionalProperties", "enum"}:
            raise ValueError(f"Invalid {name} at {error.json_path}: {error.message}")
        raise ValueError(f"Invalid {name} at {error.json_path} ({error.validator})")


def read_identity(root: Path, package: Path) -> dict:
    identity = contract.read_yaml(contract.safe_path(root, ".versat/project.yaml"))
    if isinstance(identity, dict):
        project = identity.get("project")
        if isinstance(project, dict) and "domain" in project:
            raise ValueError(
                "Obsolete project.domain: review prior business rules, remove the field, "
                "set project schema_version to 3 and regenerate standards.lock"
            )
        if identity.get("schema_version") != 3:
            raise ValueError(
                "Migrate project.yaml to schema_version 3 with owner-confirmed lifecycle_stage"
            )
    validate_document(identity, "project", package)
    return identity


def required_paths(identity: dict, index: dict) -> set[str]:
    if index.get("schema_version") != 2 or "domains" in index:
        raise ValueError(
            "Use a matching provider with Standards index version 2 and no domains section"
        )
    project = identity["project"]
    paths = set(index["core"]["always"])
    contexts = [
        ("profiles", project["profile"]),
        *(("technologies", tech) for tech in identity["technologies"]),
        ("criticality", project["criticality"]),
    ]
    for group, key in contexts:
        if key not in index[group]:
            raise ValueError(f"Unknown Standards context: {group}/{key}")
        paths.update(index[group][key])
    return paths


def verify_checkout(package: Path, pin: dict) -> None:
    version = (package / "VERSION").read_text().strip()
    commit = pin["commit"]
    if pin["version"] != version or not re.fullmatch(
        "[0-9a-f]{40}|[0-9a-f]{64}", commit
    ):
        raise ValueError(
            "Expected exact provider version and full commit in standards.lock"
        )
    git = subprocess.run(
        ["git", "-C", str(package), "rev-parse", "HEAD"], capture_output=True, text=True
    )
    if git.returncode or git.stdout.strip() != commit:
        raise ValueError("Provider checkout does not match locked commit")
    status = subprocess.run(
        ["git", "-C", str(package), "status", "--porcelain", "--untracked-files=all"],
        capture_output=True,
        text=True,
    )
    if status.returncode or status.stdout.strip():
        raise ValueError(
            "Consumer provider must be clean at its locked commit; use direct commands for explicitly recorded development fixtures"
        )


def verify(root: Path, package: Path = PACKAGE) -> dict:
    identity = read_identity(root, package)
    lock = contract.read_yaml(contract.safe_path(root, ".versat/standards.lock"))
    validate_document(lock, "standards", package)
    pin = lock["harness"]
    verify_checkout(package, pin)
    expected = required_paths(
        identity, contract.read_yaml(package / "standards/index.yaml")
    )
    selected = {row["path"]: row for row in lock["standards"]}
    for name in selected:
        if name.startswith("domains/"):
            raise ValueError(
                f"Obsolete Standard {name}: review its rules and regenerate standards.lock "
                "from the pinned provider"
            )
    if len(selected) != len(lock["standards"]) or set(selected) != expected:
        raise ValueError("Locked Standards do not match the canonical index resolution")
    for name, row in selected.items():
        digest = hashlib.sha256(
            contract.safe_path(package / "standards", name).read_bytes()
        ).hexdigest()
        if row["version"] != pin["version"] or row["digest"] != digest:
            raise ValueError(f"Locked Standard version/digest mismatch: {name}")
    return {
        "result": "pass",
        "version": pin["version"],
        "commit": pin["commit"],
        "standards": sorted(selected),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.root.resolve())))
        return 0
    except Exception as exc:
        print(json.dumps({"result": "unverified", "reason": str(exc)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
