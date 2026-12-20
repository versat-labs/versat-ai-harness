"""Read-only comparison of a private candidate with the reviewed project and Git refs."""

import hashlib
import json
import platform
import re
import subprocess
import sys
import time
from importlib.metadata import version
from pathlib import Path

from jsonschema.exceptions import ValidationError

PACKAGE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PACKAGE / "scripts/testing"))
from common import contract, digest_file, sdd  # noqa: E402 - resolve modules from the pinned provider tree
from provider import verify as verify_provider  # noqa: E402 - resolve modules from the pinned provider tree

sys.path.insert(0, str(PACKAGE / "scripts/dependencies"))
import check as dependencies  # noqa: E402

sys.path.insert(0, str(PACKAGE / "scripts/infrastructure"))
from discover import discover as infrastructure_inventory  # noqa: E402

OUTPUT = ".versat/validation-runs"
OID = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})")


def git(root, *args):
    process = subprocess.run(
        ["git", "-C", root, *args], capture_output=True, timeout=30, check=False
    )
    if process.returncode:
        raise ValueError(f"Git {args[0]} failed; check repository history and refs")
    return process.stdout.decode().strip()


def repository(root, remote):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", remote):
        raise ValueError("Invalid remote name")
    url = git(root, "remote", "get-url", remote).removesuffix(".git")
    match = re.fullmatch(
        r"(?:https://github\.com/|(?:ssh://git@github\.com/|git@github\.com:))"
        r"([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)",
        url,
    )
    if not match:
        raise ValueError("Expected a credential-free GitHub remote URL")
    return match.group(1)


def verify_clean(root):
    if git(root, "status", "--porcelain=v1", "--untracked-files=all"):
        raise ValueError("Commit the reviewed tree and remove untracked inputs")
    if git(root, "ls-files", "--", OUTPUT):
        raise ValueError("Attempt output must be outside tracked files")
    git(root, "check-ignore", "--", OUTPUT + "/probe")


def environment(root, config, observe=False):
    expected = config.get("reference_environment")
    if not expected:
        raise ValueError("Configure the reviewed v2 reference environment")
    observed = {k: expected[k] for k in ("system", "architecture", "python", "ruff")}
    if observe:
        actual = dict(
            system=platform.system(),
            architecture=platform.machine(),
            python=platform.python_version(),
            ruff=version("ruff"),
        )
        if observed != actual:
            raise ValueError(
                "Restore the reviewed OS, architecture, Python and Ruff versions"
            )
    for path, digest in expected["locks"].items():
        if digest_file(contract.safe_path(root, path)) != digest:
            raise ValueError("Restore the reviewed dependency lock")
        git(root, "ls-files", "--error-unmatch", "--", path)
    observed["locks_digest"] = hashlib.sha256(
        json.dumps(expected["locks"], sort_keys=True).encode()
    ).hexdigest()
    return observed


def identity(root, change, repo, branch, head, tip):
    if (
        (change is not None and not sdd.CHANGE_ID.fullmatch(change))
        or not OID.fullmatch(head)
        or not OID.fullmatch(tip)
    ):
        raise ValueError("Expected a change ID and full observed Git commit IDs")
    git(root, "check-ref-format", "refs/heads/" + branch)
    if git(root, "rev-parse", "HEAD") != head:
        raise ValueError("Checkout does not match the observed head")
    verify_clean(root)
    bases = git(root, "merge-base", "--all", head, tip).splitlines()
    if len(bases) != 1 or git(root, "rev-parse", "--is-shallow-repository") == "true":
        raise ValueError("Fetch complete history and resolve a unique merge base")
    if change is not None:
        if change not in sdd.changed_dossiers(root, bases[0]):
            raise ValueError("Named change is absent from the candidate comparison")
        directory = contract.safe_path(root, "specs/archive/" + change)
        binding = dict(change=change, plan_digest=sdd.stage_digest(directory, "tasks"))
    else:
        sys.path.insert(0, str(PACKAGE / "validators/release"))
        from product import classify, contract as release_contract, slug

        if (
            slug(root) != repo.lower()
            or tip != bases[0]
            or git(root, "show", "-s", "--format=%P", head) != tip
            or release_contract(root, tip, repo).branch != branch
        ):
            raise ValueError("Stale release comparison or incorrect target branch")
        release = classify(root, tip, head, repo)
        binding = dict(
            release_version=release["version"],
            contract_digest=release["contract_digest"],
            release_tree=release["tree"],
        )
    infrastructure_inventory(root, bases[0])
    config = contract.load_config(root)
    manifest = contract.read_yaml(contract.safe_path(root, ".versat/project.yaml"))
    if manifest["project"]["visibility"] != "private":
        raise ValueError("Private candidate verification requires a private manifest")
    try:
        provider = verify_provider(root)
    except ValidationError as exc:
        raise ValueError(
            "Project identity or Standards lock violates the provider schema"
        ) from exc
    check = {"inputs": config["inputs"], "outputs": [OUTPUT]}
    ignored = git(
        root,
        "ls-files",
        "--others",
        "--ignored",
        "--exclude-standard",
        "-z",
        "--",
        *config["inputs"]["include"],
    )
    for filename in filter(None, ignored.split("\0")):
        path = contract.safe_path(root, filename)
        if not path.is_relative_to(root / OUTPUT) and contract.covered(
            root, path, config["inputs"]
        ):
            raise ValueError("An ignored input is absent from the committed candidate")
    snapshot = sdd.input_digest(root, root / ".versat/__execution_snapshot__", check)
    return dict(
        repository=repo,
        target_ref=branch,
        head=head,
        target_tip=tip,
        merge_base=bases[0],
        provider_commit=provider["commit"],
        provider_version=provider["version"],
        **binding,
        config_digest=digest_file(root / ".versat/validation.yaml"),
        input_before=snapshot,
        reference_environment=environment(root, config),
        required_suites=config["required_suites"],
    )


def report_schema(expected):
    return "candidate-report" if "change" in expected else "release-candidate-report"


def verify(root, report, expected):
    contract.schema_check(report, report_schema(expected))
    if any(report[k] != v for k, v in expected.items()):
        raise ValueError(
            "Candidate report does not match current refs, inputs, environment or plan"
        )
    if report["input_before"] != report["input_after"]:
        raise ValueError("Execution inputs changed")
    if report["failure_codes"]:
        raise ValueError("Candidate has unresolved failure codes")
    if any(
        report[k] != "pass"
        for k in (
            "quality",
            "archive" if "change" in expected else "classification",
            "result",
        )
    ):
        raise ValueError("Candidate quality, archive and execution must all pass")
    config = contract.load_config(root)
    verify_dependencies(
        root, expected["target_tip"], config, report.get("dependencies")
    )
    suites = {s["id"]: s for s in config["suites"]}
    if [s["suite"] for s in report["suites"]] != config["required_suites"]:
        raise ValueError("Candidate does not contain the full required suite list")
    for row in report["suites"]:
        if row["result"] != "pass":
            raise ValueError("Required suite did not pass")
        if suites[row["suite"]]["kind"] == "tests":
            counts = contract.validate_counts(row.get("counts", {}))
            if counts["failed"] or counts["errors"]:
                raise ValueError("Required test assertions failed")
        elif "counts" in row:
            raise ValueError("Exit-status checks cannot declare test counts")


def verify_dependencies(root, tip, config, summary):
    info = dependencies.discover(root, tip)
    if not info[1] and not info[2]:
        if summary is not None:
            raise ValueError("Unexpected dependency result")
        return
    if not summary or summary["result"] != "pass":
        raise ValueError("Missing passing dependency evidence")
    for filename in info[2]:
        if not contract.covered(root, root / filename, config["inputs"]):
            raise ValueError("Include package inputs in the validation scope")
    trusted = dependencies.settings(root)
    if "equivalent" in trusted:
        from native import verified_file

        verified_file(root, trusted["equivalent"])
    else:
        # Detect revoked or replaced external authority even when policy is unchanged.
        dependencies.decisions(root, trusted)
    if (
        summary["inputs"] != dependencies.binding(root, info, trusted)
        or summary["source"]
        != ("reviewed-native" if "equivalent" in trusted else dependencies.policy.FEED)
        or summary["target"] != dependencies.TARGET
        or summary["policy"] != dependencies.policy_digest(trusted)
        or summary["coverage"] < 1
        or not summary["observed"]
        <= time.time()
        < summary["expires"]
        <= summary["observed"] + dependencies.policy.TTL
    ):
        raise ValueError("Stale dependency evidence. Rerun local validation")


def read_report(path, *, with_digest=False):
    if not path or path.is_symlink() or not path.is_file():
        raise ValueError("Supply the regular, sanitized candidate report file")
    with path.open("rb") as stream:
        blob = stream.read(1024 * 1024 + 1)
    if len(blob) > 1024 * 1024:
        raise ValueError("Candidate report exceeds 1 MiB")

    def unique(pairs):
        result = dict(pairs)
        if len(pairs) != len(result):
            raise ValueError("Duplicate candidate report key")
        return result

    report = json.loads(blob, object_pairs_hook=unique)
    return (report, hashlib.sha256(blob).hexdigest()) if with_digest else report
