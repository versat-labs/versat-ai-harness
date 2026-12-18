"""Run full private pre-PR validation or verify an observed PR with its report."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import uuid
from urllib.parse import quote

from common import PACKAGE, atomic_json, clean_environment, contract, execute, sdd
from run import run_project

sys.path.insert(0, str(PACKAGE / "validators/testing"))
import candidate


def api(endpoint):
    result = subprocess.run(
        ["gh", "api", "--hostname", "github.com", endpoint],
        capture_output=True,
        timeout=30,
        check=False,
    )
    if result.returncode:
        raise ValueError(
            "GitHub observation unavailable; check read access and the target"
        )
    return json.loads(result.stdout)


def observe(root, target, pr):
    remote, sep, branch = target.partition("/")
    if not sep or not branch:
        raise ValueError("Use a remote-qualified target such as origin/main")
    candidate.git(root, "check-ref-format", "refs/heads/" + branch)
    repo = candidate.repository(root, remote)
    info = api("repos/" + repo)
    if info["visibility"] != "private" or info["full_name"].lower() != repo.lower():
        raise ValueError("GitHub repository identity or visibility differs")
    head = candidate.git(root, "rev-parse", "HEAD")
    if pr:
        pull = api(f"repos/{repo}/pulls/{pr}")
        if (
            pull["state"] != "open"
            or pull["base"]["ref"] != branch
            or pull["base"]["repo"]["full_name"].lower() != repo.lower()
            or pull["head"]["sha"] != head
            or pull["mergeable"] is not True
        ):
            raise ValueError("PR refs or mergeability are not verified")
        tip = pull["base"]["sha"]
    else:
        ref = api(f"repos/{repo}/git/ref/heads/{quote(branch, safe='/')}")
        if ref["ref"] != "refs/heads/" + branch or ref["object"]["type"] != "commit":
            raise ValueError("Unexpected target ref")
        tip = ref["object"]["sha"]
    return repo, branch, head, tip


def mergeable(root, head, tip):
    objects = candidate.git(
        root, "rev-parse", "--path-format=absolute", "--git-path", "objects"
    )
    with tempfile.TemporaryDirectory() as scratch:
        process = subprocess.run(
            ["git", "-C", root, "merge-tree", "--write-tree", head, tip],
            env={
                **clean_environment(),
                "GIT_OBJECT_DIRECTORY": scratch,
                "GIT_ALTERNATE_OBJECT_DIRECTORIES": objects,
            },
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=60,
        )
    if process.returncode:
        raise ValueError("Resolve the merge conflict or restore complete Git history")


def archive_status(root, change, expected):
    return sdd.RepositoryValidator(
        root, "delivery", change, expected["merge_base"], True
    ).run()


def run(root, target, change, pr=None, report_path=None):
    if report_path:
        refs = observe(root, target, pr)
        expected = candidate.identity(root, change, *refs)
        if not pr:
            raise ValueError("Review requires an observed PR number")
        report = candidate.read_report(report_path)
        candidate.verify(root, report, expected)
        if (
            archive_status(root, change, expected)["status"] != "pass"
            or observe(root, target, pr) != refs
        ):
            raise ValueError("Archive or PR changed during verification")
        return {
            "result": "pass",
            "execution": "local",
            "head": refs[2],
            "target_tip": refs[3],
        }
    candidate.git(root, "check-ignore", "--", candidate.OUTPUT + "/probe")
    attempt = uuid.uuid4().hex
    directory = contract.safe_path(root, candidate.OUTPUT + "/" + attempt)
    directory.mkdir(parents=True, mode=0o700)
    outcome = {"attempt": attempt, "result": "unverified"}
    atomic_json(directory / "attempt.json", outcome)
    try:
        result = execute_candidate(root, target, change, pr, directory)
        outcome["result"] = result["result"]
        return result
    finally:
        atomic_json(directory / "attempt.json", outcome)


def execute_candidate(root, target, change, pr, directory):
    refs = observe(root, target, pr)
    expected = candidate.identity(root, change, *refs)
    mergeable(root, refs[2], refs[3])
    config = contract.load_config(root)
    candidate.environment(root, config, observe=True)
    # Quality diagnostics, raw suite output and argv stay in private attempt storage.
    quality = execute(
        [
            sys.executable,
            "-B",
            str(PACKAGE / "validators/quality/validate.py"),
            "--root",
            str(root),
            "--base",
            expected["merge_base"],
        ],
        root,
        directory,
        600,
        clean_environment(),
    )
    dependency_summary = None
    try:
        status, dependency_summary = candidate.dependencies.assess(root, refs[3])
        dependency_failure = status != 0
    except (
        ValueError,
        OSError,
        KeyError,
        TypeError,
        AttributeError,
        subprocess.SubprocessError,
    ):
        dependency_failure = True
    raw, suite_dir = run_project(root)
    atomic_json(directory / "suite-attempt.json", {"attempt": suite_dir.name})
    rows = []
    for record in raw["suites"]:
        row = {"suite": record["suite"], "result": record["result"]}
        if "counts" in record:
            row["counts"] = record["counts"]
        elif (
            record["result"] != "pass" and record["suite"] in config["required_suites"]
        ):
            counts_path = contract.safe_path(
                root,
                str((suite_dir / record["suite"] / "counts.json").relative_to(root)),
            )
            if counts_path.is_file() and counts_path.stat().st_size <= 1024 * 1024:
                try:
                    counts = json.loads(counts_path.read_bytes())
                    contract.schema_check(counts, "validation-result")
                    row["counts"] = counts
                except (OSError, ValueError):
                    pass  # An unreadable count record stays absent on the failed row.
        rows.append(row)
    archived = archive_status(root, change, expected)
    gate = "archive" if change is not None else "classification"
    atomic_json(directory / (gate + ".json"), archived)
    report = dict(
        expected,
        schema_version=1 if change is not None else 2,
        attempt=directory.name,
        execution="local",
        suites=rows,
        input_after=raw.get("input_digest_after"),
        quality=quality["result"],
        **{gate: "pass" if archived["status"] == "pass" else "fail"},
        result="fail",
    )
    if dependency_summary:
        report["dependencies"] = dependency_summary
    reasons = ["dependencies"] if dependency_failure else []
    for name, result in (
        ("quality", quality["result"]),
        ("suites", raw["result"]),
        (gate, archived["status"]),
    ):
        if result != "pass":
            reasons.append(name)
    if not raw["fresh"] or raw["input_digest_before"] != expected["input_before"]:
        reasons.append("stale")
    try:
        refreshed_refs = observe(root, target, pr)
        if refreshed_refs != refs:
            reasons.append("refs")
        if (
            candidate.identity(root, change, *refreshed_refs) != expected
            and "stale" not in reasons
        ):
            reasons.append("stale")
        candidate.environment(root, config, observe=True)
    except (ValueError, OSError, subprocess.SubprocessError):
        reasons.append("environment")
    report["failure_codes"] = reasons
    if not reasons:
        report["result"] = "pass"
        candidate.verify(root, report, expected)
    contract.schema_check(report, candidate.report_schema(expected))
    path = directory / "candidate.json"
    atomic_json(path, report)
    return {
        "result": report["result"],
        "report": str(path),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--target", required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--change")
    mode.add_argument("--release", action="store_true")
    parser.add_argument("--pr", type=int)
    parser.add_argument("--candidate-report", type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    if os.environ.get("VERSAT_QUALITY_EVENT") or os.environ.get("GITHUB_ACTIONS"):
        parser.error("Private pre-PR validation requires local execution")
    try:
        result = run(
            args.root.resolve(),
            args.target,
            args.change,
            args.pr,
            args.candidate_report,
        )
        print(json.dumps(result))
        return 0 if result["result"] == "pass" else 1
    except (
        OSError,
        ValueError,
        KeyError,
        subprocess.SubprocessError,
        contract.yaml.YAMLError,
    ) as error:
        print(f"Local validation unavailable: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
