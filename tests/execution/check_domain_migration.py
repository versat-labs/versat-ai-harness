"""Rehearse an explicit provider migration using trusted local history only."""

import argparse
from copy import deepcopy
import json
from pathlib import Path
import shutil
import tempfile

import yaml

from provider_fixture import ROOT, git, make_lock, snapshot, verify_cli

PREVIOUS = "0e8c64ffa1897aa1142f74fb769edd802872a90a"


def files(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def rehearse(work, previous):
    old, new = work / "previous", work / "candidate"
    git(ROOT, "cat-file", "-e", previous + "^{commit}")
    git(work, "clone", "--quiet", "--shared", "--no-checkout", str(ROOT), str(old))
    git(old, "checkout", "--quiet", "--detach", previous)
    snapshot(new)
    control = work / "control"
    shutil.copytree(old / "project-templates/base", control)
    manifest = Path(".versat/project.yaml")
    lock = Path(".versat/standards.lock")
    identity = yaml.safe_load((control / manifest).read_text())
    identity["project"].update(name="ledger", owner="accounting", domain="finance")
    identity["technologies"] = ["python"]
    legacy_lock = make_lock(old, identity)
    (control / manifest).write_text(yaml.safe_dump(identity))
    (control / lock).write_text(yaml.safe_dump(legacy_lock))
    original = files(control)
    baseline = verify_cli(old, control)
    require("domains/finance.md" in baseline["standards"], "Missing finance baseline")
    require(baseline["commit"] == previous, "Wrong previous provider")

    obsolete = work / "obsolete"
    shutil.copytree(control, obsolete)
    field_error = verify_cli(new, obsolete, 2)["reason"]
    require("project.domain" in field_error and "remove" in field_error, field_error)
    require(files(obsolete) == original, "Verifier changed the legacy project")

    migrated = deepcopy(identity)
    migrated["schema_version"] = 3
    migrated["project"]["lifecycle_stage"] = "development"
    del migrated["project"]["domain"]
    current_lock = make_lock(new, migrated)
    stale = work / "stale"
    shutil.copytree(control, stale)
    (stale / manifest).write_text(yaml.safe_dump(migrated))
    finance = next(
        s for s in legacy_lock["standards"] if s["path"] == "domains/finance.md"
    )
    (stale / lock).write_text(
        yaml.safe_dump(
            current_lock | {"standards": current_lock["standards"] + [finance]}
        )
    )
    before = files(stale)
    path_error = verify_cli(new, stale, 2)["reason"]
    require(
        "domains/finance.md" in path_error and "regenerate" in path_error, path_error
    )
    require(files(stale) == before, "Verifier modified stale inputs")

    consumer = work / "consumer"
    shutil.copytree(control, consumer)
    (consumer / manifest).write_text(yaml.safe_dump(migrated))
    (consumer / lock).write_text(yaml.safe_dump(current_lock))
    adopted = verify_cli(new, consumer)
    require(
        adopted["standards"] == [s["path"] for s in current_lock["standards"]],
        "Unexpected selection",
    )
    require(
        not any(p.startswith("domains/") for p in adopted["standards"]),
        "Domain selection survived",
    )
    restored = yaml.safe_load((consumer / manifest).read_text())
    restored["schema_version"] = 1
    del restored["project"]["lifecycle_stage"]
    restored["project"]["domain"] = "finance"
    require(restored == identity, "Unrelated identity change")
    require(
        verify_cli(old, control) == baseline and files(control) == original,
        "Control changed",
    )
    for name in (manifest, lock):
        (consumer / name).write_bytes(original[name])
    require(
        verify_cli(old, consumer) == baseline and files(consumer) == original,
        "Rollback mismatch",
    )
    return {
        "previous": baseline,
        "obsolete_field": field_error,
        "obsolete_path": path_error,
        "candidate": adopted,
        "control": "unchanged",
        "rollback": "byte-identical",
        "result": "pass",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", choices=[PREVIOUS], required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        print(json.dumps(rehearse(Path(directory), args.previous), indent=2))
