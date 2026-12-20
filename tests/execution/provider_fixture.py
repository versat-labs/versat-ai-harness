"""Independent test selection and clean local provider snapshots."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import yaml

ROOT = Path(__file__).resolve().parents[2]


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def snapshot(package, index_update=None):
    for name in (
        "standards",
        "schemas",
        "scripts/testing",
        "scripts/dependencies",
        "scripts/infrastructure",
        "scripts/release",
        "scripts/validate",
        "validators",
        "sdd",
        "project-templates",
    ):
        shutil.copytree(
            ROOT / name, package / name, ignore=shutil.ignore_patterns("__pycache__")
        )
    shutil.copy(ROOT / "VERSION", package / "VERSION")
    if index_update:
        file = package / "standards/index.yaml"
        index = yaml.safe_load(file.read_text())
        index.update(index_update)
        file.write_text(yaml.safe_dump(index))
    git(package, "init", "-q")
    git(package, "add", ".")
    git(
        package,
        "-c",
        "user.name=Synthetic",
        "-c",
        "user.email=fixture@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-qm",
        "Synthetic provider",
    )


def make_lock(package, identity):
    index = yaml.safe_load((package / "standards/index.yaml").read_text())
    project = identity["project"]
    paths = set(
        index["core"]["always"]
        + index["profiles"][project["profile"]]
        + index["criticality"][project["criticality"]]
    )
    for tech in identity["technologies"]:
        paths.update(index["technologies"][tech])
    if identity["schema_version"] == 1:
        paths.update(index["domains"][project["domain"]])
    version = (package / "VERSION").read_text().strip()
    return {
        "schema_version": 1,
        "harness": {"version": version, "commit": git(package, "rev-parse", "HEAD")},
        "resolved_at": "synthetic-fixture",
        "standards": [
            {
                "path": p,
                "version": version,
                "digest": hashlib.sha256(
                    (package / "standards" / p).read_bytes()
                ).hexdigest(),
            }
            for p in sorted(paths)
        ],
    }


def verify_cli(package, consumer, expected_exit=0):
    run = subprocess.run(
        [
            sys.executable,
            "-B",
            str(package / "scripts/testing/provider.py"),
            "--root",
            str(consumer),
        ],
        capture_output=True,
        text=True,
    )
    if run.returncode != expected_exit:
        raise AssertionError((run.returncode, run.stdout, run.stderr))
    result = json.loads(run.stdout)
    if result["result"] != ("pass" if expected_exit == 0 else "unverified"):
        raise AssertionError(result)
    return result
