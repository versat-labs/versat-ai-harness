"""Reconcile ownership with a trusted Git base before running candidate suites."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import yaml

PACKAGE = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(PACKAGE / "scripts/testing"), str(PACKAGE / "validators")]
from common import contract  # noqa: E402
from infrastructure.policy import inventory, readiness  # noqa: E402
from quality.validate import commit, event_base  # noqa: E402

INVENTORY = ".versat/infrastructure.yaml"
SUITE = PACKAGE / "project-templates/artifacts/validation/terraform/suite.yaml"
EXTENSIONS = (
    ".tf",
    ".tf.json",
    ".tfvars",
    ".tfvars.json",
    ".tftest.hcl",
    ".tftest.json",
    ".terraform.lock.hcl",
    ".tfmock.hcl",
    ".tfmock.json",
)


def git(root, *args):
    return subprocess.check_output(
        ["git", "-C", root, *args], stderr=subprocess.DEVNULL, timeout=30
    ).decode()


def discover(root, base=None):
    tracked = set(git(root, "ls-files", "-z").split("\0"))
    files = {p for p in tracked if p.endswith(EXTENSIONS)}
    prior = set()
    if base:
        base = commit(root, base)
        prior = set(git(root, "ls-tree", "-r", "-z", "--name-only", base).split("\0"))
    manifest = contract.read_yaml(contract.safe_path(root, ".versat/project.yaml"))
    selected = "terraform" in manifest["technologies"]
    if any(
        p.endswith(EXTENSIONS) or p == INVENTORY
        for p in git(root, "ls-files", "--others", "--exclude-standard", "-z").split(
            "\0"
        )
    ):
        raise ValueError("Track new Terraform inputs before validation")
    if not (
        selected
        or files
        or INVENTORY in tracked | prior
        or any(p.endswith(EXTENSIONS) for p in prior)
    ):
        return None
    if INVENTORY not in tracked:
        raise ValueError(
            "Declare Terraform ownership, classification or reviewed retirement"
        )
    data = contract.read_yaml(contract.safe_path(root, INVENTORY))
    contract.schema_check(data, "infrastructure")
    old = []
    if INVENTORY in prior:
        previous = yaml.load(
            git(root, "show", base + ":" + INVENTORY), Loader=contract.UniqueLoader
        )
        contract.schema_check(previous, "infrastructure")
        old = previous["roots"]
    elif any(p.endswith(EXTENSIONS) and p not in files for p in prior):
        raise ValueError("Classify prior unowned inputs before removal")
    inventory(data, files, old)
    if selected != bool(data["roots"] or data["modules"]):
        raise ValueError(
            "Reconcile Terraform technology with managed roots and modules"
        )
    decision = data["decision"]
    verdict = readiness(manifest["project"]["lifecycle_stage"], decision)
    if verdict["failed"] or verdict["unverified"]:
        raise ValueError(
            "Review stage, obligations and evidence: "
            + str(verdict["failed"] + verdict["unverified"])
        )
    config = contract.load_config(root)
    scope = config["inputs"]
    for p in (
        files
        | {
            INVENTORY,
            decision["review"],
            decision["runbook"],
            ".versat/project.yaml",
            ".versat/standards.lock",
        }
        | {r["review"] for r in data["retirements"]}
    ):
        file = contract.safe_path(root, p)
        if (
            p not in tracked
            or not file.is_file()
            or not contract.covered(root, file, scope)
        ):
            raise ValueError(
                "Track and include all infrastructure inputs and decisions"
            )
    for module in data["modules"]:
        prefix = module["path"] + "/"
        h = hashlib.sha256()
        for path in sorted(p for p in files if p.startswith(prefix)):
            h.update(
                path[len(prefix) :].encode()
                + b"\0"
                + hashlib.sha256((root / path).read_bytes()).digest()
            )
        if h.hexdigest() != module["digest"]:
            raise ValueError("Reconcile reviewed module content")
    if selected:
        if (
            not data["roots"]
            or "terraform" not in config["required_suites"]
            or contract.read_yaml(SUITE) not in config["suites"]
        ):
            raise ValueError(
                "Require the pinned Terraform test adapter and a testable root"
            )
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--base")
    group.add_argument("--github-event", type=Path)
    args = parser.parse_args()
    try:
        base = args.base or event_base(
            args.root,
            os.getenv("GITHUB_EVENT_NAME"),
            json.loads(args.github_event.read_bytes()),
        )
        discover(args.root, base)
    except (
        ValueError,
        KeyError,
        TypeError,
        OSError,
        subprocess.SubprocessError,
        yaml.YAMLError,
    ) as error:
        print(
            "FAIL infrastructure:",
            str(error)
            if type(error) is ValueError
            and str(error).startswith(
                (
                    "Track ",
                    "Declare ",
                    "Reconcile ",
                    "Require ",
                    "Review ",
                    "Classify ",
                    "Separate ",
                    "Missing ",
                )
            )
            else "verify inventory schema, paths and base",
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
