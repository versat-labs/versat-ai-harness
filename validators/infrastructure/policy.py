"""Pure decisions. No client, credential, deployment or state access."""

from pathlib import PurePosixPath
import re

BASE = {"security", "testing", "ownership", "backup_review"}
LIVE = {"availability", "rollout", "recovery", "monitoring"}


def readiness(stage, decision):
    required = set(BASE)
    failed = []
    unknown = []
    deferred = {}
    use = decision.get("use")
    target = decision.get("target")
    intended = decision.get("intended")
    if (
        stage not in ("development", "production", "deprecated")
        or decision.get("stage") != stage
    ):
        unknown.append("confirm lifecycle_stage")
    if (
        use not in ("none", "internal", "customer")
        or intended not in ("none", "internal", "customer")
        or target not in ("development", "staging", "production")
    ):
        unknown.append("verify use and destination")
    if (
        not decision.get("review")
        or not decision.get("owner")
        or not decision.get("rationale")
    ):
        unknown.append("record owner review and rationale")
    live = use != "none" or intended != "none" or target == "production"
    retired = (
        stage == "deprecated"
        and decision.get("retired") is True
        and not live
        and all(decision.get(k) is True for k in ("shutdown", "retention", "disposal"))
    )
    if live and (stage == "development" or decision.get("retired")):
        failed.append("reassess first use or reactivation")
    if decision.get("retired") and not retired:
        unknown.append("verify retirement")
    promises = decision.get("commitments")
    if not isinstance(promises, list) or not all(x in LIVE for x in promises):
        unknown.append("review commitments")
    else:
        required.update(promises)
    if live or unknown or (stage != "development" and not retired):
        required.update(LIVE)
    for control in sorted(LIVE - required):
        reason = decision.get("defer", {}).get(control, {})
        if not reason.get("reason") or not reason.get("trigger"):
            unknown.append(control + " needs justification and trigger")
        else:
            deferred[control] = reason
    for control in sorted(required):
        result = decision.get("observations", {}).get(control)
        if result == "failed":
            failed.append(control)
        elif result != "pass":
            unknown.append(control)
    return dict(
        applicable=sorted(required),
        deferred=deferred,
        failed=failed,
        unverified=unknown,
    )


def inventory(data, files, prior):
    roots = data["roots"]
    paths = set()
    scopes = set()
    for item in roots + data["modules"] + data["fixtures"]:
        path = PurePosixPath(item["path"])
        if (
            not path.parts
            or path.is_absolute()
            or ".." in path.parts
            or str(path) != item["path"]
            or any(path.is_relative_to(p) or p.is_relative_to(path) for p in paths)
        ):
            raise ValueError("Separate ownership and use canonical relative paths")
        paths.add(path)
        if not any(
            PurePosixPath(f).parent == path and f.endswith(".tf") for f in files
        ):
            raise ValueError("Missing tracked Terraform source")
    for item in roots:
        if (
            item["scope"] in scopes
            or item["path"] + "/.terraform.lock.hcl" not in files
        ):
            raise ValueError("Separate state scopes and commit provider locks")
        scopes.add(item["scope"])
        if item["target"] != data["decision"]["target"]:
            raise ValueError("Review target mismatch")
    if any(PurePosixPath(f).parent not in paths for f in files):
        raise ValueError("Classify all Terraform sources, tests and locks")
    current = {(r["path"], r["scope"], r["owner"]) for r in roots}
    for row in prior:
        key = tuple(row[k] for k in ("path", "scope", "owner"))
        if key not in current and not any(
            tuple(r[k] for k in ("path", "scope", "owner")) == key and r["review"]
            for r in data["retirements"]
        ):
            raise ValueError("Review removal or transfer against prior ownership")


BINDINGS = (
    "digest",
    "repository",
    "revision",
    "inputs",
    "providers",
    "modules",
    "account",
    "workspace",
    "lineage",
    "serial",
    "reviewer",
)


def plan_findings(approved, observed, now):
    """Compare sanitized snapshots under exclusion. Never execute a plan."""
    findings = [
        k
        for k in BINDINGS
        if k not in approved
        or approved[k] != observed.get(k)
        or type(approved[k]) is not type(observed.get(k))
        or (
            k != "serial" and not (isinstance(approved[k], str) and approved[k].strip())
        )
    ]
    if type(approved.get("serial")) is not int or approved["serial"] < 0:
        findings.append("serial")
    if not re.fullmatch("[0-9a-f]{64}", str(approved.get("digest"))):
        findings.append("digest")
    if type(approved.get("expires")) is not int or approved["expires"] <= now:
        findings.append("expired")
    for key in (
        "exclusive",
        "encrypted",
        "restricted",
        "remote",
        "versioned",
        "identities_match",
        "scheduled_drift",
        "pre_change_drift",
        "reconciled",
        "authorized",
    ):
        if observed.get(key) is not True:
            findings.append(key)
    changes = observed.get("changes")
    if not isinstance(changes, list) or changes != approved.get("changes"):
        findings.append("review changes")
    else:
        for change in changes:
            if (
                not isinstance(change, dict)
                or not isinstance(change.get("address"), str)
                or not change["address"].strip()
                or change.get("action")
                not in ("create", "update", "delete", "replace", "no-op")
            ):
                findings.append("unknown action")
                continue
            if change["action"] in ("delete", "replace") and (
                not isinstance(approved.get("destructive"), list)
                or change["address"] not in approved["destructive"]
            ):
                findings.append("destructive")
            if (
                change.get("private_data_public") is not False
                or change.get("access_reviewed") is not True
                or change.get("egress_restricted") is not True
            ):
                findings.append("network or access")
    return findings


def visibility(declared, observed, jobs, protections):
    if observed is None or jobs is None or protections is None:
        return "unverified"
    if (
        declared != observed
        or not protections
        or (declared == "private" and any(j["harness"] for j in jobs))
    ):
        return "blocked"
    return "preserve" if declared == "internal" else "pass"
