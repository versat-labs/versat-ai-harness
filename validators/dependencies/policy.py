"""Deterministic package and advisory checks. No project code or I/O."""

from collections import deque
from hashlib import sha256
import json
import re
from urllib.parse import urlsplit

from packaging.requirements import InvalidRequirement, Requirement
from packaging.utils import canonicalize_name
from packaging.version import Version

TTL = 86400
SOURCE = "https://pypi.org/simple"
FEED = "github-reviewed-pip"


class Violation(ValueError):
    """A confirmed violation, distinct from missing evidence."""


def digest(value):
    return sha256(
        json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def active(req, extras=()):
    return not req.marker or any(
        req.marker.evaluate({"extra": e}) for e in ("", *extras)
    )


def parse(text, locked=False):
    """Parse the bounded subset and reconstruct pip input from validated fields."""
    rows = {}
    for line in text.replace("\\\n", " ").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith(("-r ", "-c ")):
            raise ValueError("Use a reviewed adapter for nested inputs")
        if line.startswith("-") or "@" in line or "://" in line:
            raise Violation("Remove source directives, paths and URLs")
        spec, *hashes = re.split(r"\s+--hash=", line)
        try:
            req = Requirement(spec)
        except InvalidRequirement:
            raise ValueError(
                "Unsupported requirement syntax. Review native coverage"
            ) from None
        if any(not re.fullmatch("sha256:[0-9a-f]{64}", h.strip()) for h in hashes):
            raise Violation("Regenerate the SHA-256 hashes")
        if locked:
            pins = list(req.specifier)
            if (
                len(pins) != 1
                or pins[0].operator != "=="
                or "*" in pins[0].version
                or not hashes
                or req.extras
            ):
                raise Violation("Regenerate the complete hash lock")
        elif hashes:
            raise Violation("Keep hashes in the lock")
        if not active(req):
            continue
        key = canonicalize_name(req.name)
        if key in rows:
            raise Violation("Resolve duplicate active constraints")
        rows[key] = (req, sorted({h.strip()[7:] for h in hashes}))
    if not rows:
        raise ValueError("No active packages. Verify target coverage")
    return rows


def graph(manifest, lock, report, offline=False):
    if report.get("version") != "1" or not isinstance(report.get("install"), list):
        raise ValueError("Restore pip report version 1")
    nodes = {}
    for item in report["install"]:
        meta = item["metadata"]
        name = canonicalize_name(meta["name"])
        if name not in lock or name in nodes:
            raise Violation("Unexpected resolved package. Regenerate lock")
        info = item["download_info"]
        url = urlsplit(info["url"])
        if not url.path.endswith(".whl") or (url.scheme, url.netloc) != (
            ("file", "") if offline else ("https", "files.pythonhosted.org")
        ):
            raise Violation("Use approved wheels only")
        artifact = info["archive_info"]["hashes"]["sha256"]
        pin, hashes = lock[name]
        if artifact not in hashes or Version(meta["version"]) not in pin.specifier:
            raise Violation("Resolved version or hash differs from lock")
        nodes[name] = (meta, artifact)
    if nodes.keys() != lock.keys():
        raise Violation("Incomplete lock resolution")
    queue = deque((req, []) for req, _ in manifest.values())
    seen = set()
    result = {}
    while queue:
        req, path = queue.popleft()
        key = canonicalize_name(req.name)
        if req.url or key not in nodes:
            raise Violation("Missing or unapproved dependency. Refresh lock")
        meta, artifact = nodes[key]
        version = meta["version"]
        if not req.specifier.contains(version, prereleases=True):
            raise Violation("Version conflict. Reconcile the manifest and lock")
        if (key, frozenset(req.extras)) in seen:
            continue
        seen.add((key, frozenset(req.extras)))
        if not set(map(canonicalize_name, req.extras)) <= set(
            map(canonicalize_name, meta.get("provides_extra", []))
        ):
            raise ValueError("Check unsupported package extras")
        path = [*path, key]
        node = result.setdefault(
            key,
            dict(
                distribution=meta["name"],
                version=version,
                source=SOURCE,
                sha256=artifact,
                path=path,
                requires=[],
            ),
        )
        for edge in sorted(meta.get("requires_dist", [])):
            child = Requirement(edge)
            if active(child, req.extras):
                node["requires"] = sorted(set(node["requires"]) | {str(child)})
                queue.append((child, path))
    if nodes.keys() != result.keys():
        raise Violation("Remove unreachable pins from the lock")
    return result


def coordinates(graphs):
    return sorted(
        {
            f"{name}@{node['version']}"
            for graph in graphs
            for name, node in graph.items()
        }
    )


def evaluate(base, candidate, observation, now, target, decisions=(), stricter=()):
    """Decisions come only from a trusted authority adapter. Default to no waivers."""
    keys = coordinates([*base.values(), *candidate.values()])
    rows = observation["rows"]
    observed = observation["observed"]
    expires = observed + TTL
    if (
        observation["source"] != FEED
        or sorted(rows) != keys
        or not 0 <= now - observed < TTL
        or observation["target"] != target
    ):
        raise ValueError("Refresh the complete advisory observation")
    levels = {
        "low": "low",
        "medium": "moderate",
        "moderate": "moderate",
        "high": "high",
        "critical": "critical",
    }
    issues = []
    blocked = False
    unknown = False
    known = {}
    for key in keys:
        if not isinstance(rows[key], list):
            raise ValueError("Incomplete advisory response")
        for entry in rows[key]:
            ident = entry["id"]
            severity = levels.get(entry["severity"])
            if not severity or known.setdefault(ident, severity) != severity:
                unknown = True
    for scope, nodes in candidate.items():
        for name, node in nodes.items():
            version = node["version"]
            old = base.get(scope, {}).get(name, {})
            inherited = (
                old.get("version") == version and old.get("source") == node["source"]
            )
            for row in rows[f"{name}@{version}"]:
                severity = levels.get(row["severity"])
                key = [row["id"], "pip", name, version, node["source"], scope, target]
                action = "inherited" if inherited else "introduced"
                if row["id"] in stricter:
                    blocked = True
                    action = "blocked"
                elif not inherited and severity in {"high", "critical"}:
                    action = "blocked"
                    for decision in decisions:
                        if (
                            decision.get("scope") == key
                            and decision.get("authorized") is True
                            and all(
                                isinstance(decision.get(k), str) and decision[k].strip()
                                for k in ("issuer", "reason", "mitigation")
                            )
                            and type(decision.get("expires")) is int
                            and decision["expires"] > now
                        ):
                            expires = min(expires, decision["expires"])
                            action = "exception"
                            break
                    blocked |= action == "blocked"
                issues.append(
                    dict(
                        scope=scope,
                        package=name,
                        version=version,
                        path=node["path"],
                        advisory=row["id"],
                        severity=severity,
                        action=action,
                        fix=row.get("fix") or "Review mitigation",
                    )
                )
    return (1 if blocked else 2 if unknown else 0), issues, expires
