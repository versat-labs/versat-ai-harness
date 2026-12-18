"""Produce one reviewable package diff on stdout. Run only on a trusted local checkout."""

import argparse
from collections import defaultdict
import difflib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from packaging.utils import parse_wheel_filename
from packaging.version import Version

PROVIDER = Path(os.environ["VERSAT_HARNESS_ROOT"]).resolve()
sys.path.insert(0, str(PROVIDER / "scripts/dependencies"))
import check  # noqa: E402


def choices(current, wheels, security):
    versions = defaultdict(set)
    for file in wheels.glob("*.whl"):
        name, v, _, _ = parse_wheel_filename(file.name)
        if name in current and not v.is_prerelease and v > current[name]:
            versions[name].add(v)
    groups = defaultdict(dict)
    for name, options in sorted(versions.items()):
        for v in sorted(options):
            if current[name].major == 0 or v.major != current[name].major:
                group = "breaking-" + name
            else:
                group = "security" if name in security else "compatible"
            groups[group][name] = v
    return groups


def render(direct, locked, updates, wheels, uv):
    parsed = check.policy.parse(direct)
    pins = check.policy.parse(locked, True)
    for name in updates:
        if name in parsed:
            req = parsed[name][0]
            if (
                req.marker
                or req.extras
                or len(list(req.specifier)) != 1
                or next(iter(req.specifier)).operator != "=="
            ):
                raise ValueError("Review complex direct constraints before an update")
            old = [
                line
                for line in direct.splitlines()
                if line.strip().lower() == str(req).lower()
            ]
            if len(old) != 1:
                raise ValueError("Review ambiguous direct pins")
            direct = "\n".join(
                f"{req.name}=={updates[name]}" if line == old[0] else line
                for line in direct.split("\n")
            )
    with tempfile.TemporaryDirectory() as directory:
        d = Path(directory)
        source = d / "requirements.in"
        source.write_text(direct)
        output = d / "requirements.txt"
        output.write_text(locked)
        flags = [
            item
            for name, v in sorted(updates.items())
            for item in ("--upgrade-package", f"{name}=={v}")
        ]
        run = subprocess.run(
            [
                uv,
                "pip",
                "compile",
                "--offline",
                "--no-index",
                "--find-links",
                wheels,
                "--no-config",
                "--no-cache",
                "--no-header",
                "--no-annotate",
                "--only-binary",
                ":all:",
                "--python-version",
                "3.11.4",
                "--generate-hashes",
                *flags,
                source,
                "-o",
                output,
            ],
            cwd=d,
            env={"PATH": os.defpath, "HOME": directory},
            capture_output=True,
            timeout=120,
        )
        if run.returncode:
            raise ValueError(
                "Resolve conflicting constraints or restore wheels for "
                + ", ".join(sorted(updates))
            )
        generated = output.read_text()
        candidate = check.policy.parse(generated, True)
        for name, version in updates.items():
            if name not in candidate or version not in candidate[name][0].specifier:
                raise ValueError("Unresolved proposed constraint for " + name)
        for name in pins.keys() & candidate.keys():
            if pins[name][0].specifier == candidate[name][0].specifier and not set(
                pins[name][1]
            ) <= set(candidate[name][1]):
                raise ValueError("Restore missing cross-platform wheels for " + name)
        return direct, generated


def propose(root, manifest, wheels, uv, group):
    if check.git(root, "status", "--porcelain"):
        raise ValueError("Start from a clean trusted checkout")
    files = check.inputs(root)
    if (
        manifest not in files
        or not manifest.endswith(".in")
        or not check.NATIVE.fullmatch(Path(manifest).name)
    ):
        raise ValueError("Select a tracked Python manifest")
    lock = manifest[:-3] + ".txt"
    pins = check.policy.parse(files[lock], True)
    versions = {
        k: Version(next(iter(req.specifier)).version) for k, (req, _) in pins.items()
    }
    if subprocess.check_output([uv, "--version"], text=True).split()[1] != "0.13.10":
        raise ValueError("Restore reviewed uv 0.13.10")
    if not set(pins) <= set(check.settings(root)["public"]):
        raise ValueError("Use a reviewed source for these packages")
    keys = sorted(f"{k}@{v}" for k, v in versions.items())
    graph = check.resolve(files[manifest], files[lock], pins, wheels)
    forms = {
        k + "@" + node["version"]: [node["distribution"]] for k, node in graph.items()
    }
    cache = os.environ.get("VERSAT_ADVISORY_CACHE")
    data = check.observe(
        keys,
        check.TARGET,
        check.policy_digest(check.settings(root)),
        check.trusted_path(root, cache) if cache else None,
        forms,
    )
    security = {key.split("@")[0] for key, entries in data["rows"].items() if entries}
    groups = choices(versions, wheels, security)
    if not groups:
        print("No newer versions in the approved wheelhouse", file=sys.stderr)
        return 0
    selected = group or min(
        groups,
        key=lambda g: (
            not bool(security & groups[g].keys()),
            g.startswith("breaking-"),
            g,
        ),
    )
    if selected not in groups:
        raise ValueError("Select an available group")
    print(
        json.dumps(
            {
                "available": sorted(groups),
                "selected": selected,
                "security": sorted(security),
            }
        ),
        file=sys.stderr,
    )
    updated = render(files[manifest], files[lock], groups[selected], wheels, uv)
    with tempfile.TemporaryDirectory() as folder:
        tree = Path(folder) / "candidate"
        subprocess.run(
            ["git", "clone", "--quiet", "--no-local", root, tree],
            check=True,
            timeout=120,
        )
        check.git(tree, "remote", "remove", "origin")
        for filename, content in zip((manifest, lock), updated):
            (tree / filename).write_text(content)
        status, _ = check.assess(tree, "HEAD", details=True)
        if status:
            return status
        for filename, content in zip((manifest, lock), updated):
            sys.stdout.writelines(
                difflib.unified_diff(
                    files[filename].splitlines(True),
                    content.splitlines(True),
                    "a/" + filename,
                    "b/" + filename,
                )
            )
        validation = subprocess.run(
            ["bash", "scripts/validate/run.sh", "--quality-base", "HEAD"],
            cwd=tree,
            stdout=sys.stderr,
            timeout=1200,
        )
        return validation.returncode


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("manifest")
    cli.add_argument("--uv", type=Path, required=True)
    cli.add_argument("--group")
    args = cli.parse_args()
    try:
        root = Path.cwd()
        sys.exit(
            propose(
                root,
                args.manifest,
                check.trusted_path(root, os.environ["VERSAT_WHEELS"]),
                check.trusted_path(root, args.uv.resolve()),
                args.group,
            )
        )
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as exc:
        print(
            str(exc)
            if type(exc) is ValueError
            else "Check trusted tools, inputs and sources",
            file=sys.stderr,
        )
        sys.exit(2)
