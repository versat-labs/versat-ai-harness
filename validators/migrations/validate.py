"""Compare committed service histories without executing migration content."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from threading import Timer

from jsonschema import Draft202012Validator
import yaml

SCHEMA = Path(__file__).resolve().parents[2] / "schemas/migration-history.schema.yaml"
HISTORY = Draft202012Validator(yaml.safe_load(SCHEMA.read_bytes()))
IDENTIFIER = re.compile(HISTORY.schema["$defs"]["id"]["pattern"])
OID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
MAX_HISTORY = 1024 * 1024
TIMEOUT = 30


class Invalid(ValueError):
    """A deterministic contract violation with a safe diagnostic code."""


class Unavailable(Exception):
    """Missing evidence must never look like an absent path at adoption."""


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise Invalid("duplicate-key")
    return obj


def check_path(path):
    if any(part in ("", ".", "..") for part in path.split("/")) or re.search(
        r"[\\\x00-\x1f\x7f-\x9f\ud800-\udfff]|^[A-Za-z]:", path
    ):
        raise Invalid("unsafe-path")


def parse_history(raw, service):
    try:
        history = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object)
    except Invalid:
        raise
    except (ValueError, RecursionError):
        raise Invalid("invalid-json") from None
    if not HISTORY.is_valid(history) or type(history["schema_version"]) is not int:
        raise Invalid("invalid-record")
    if history["service"] != service:
        raise Invalid("service-mismatch")
    if not IDENTIFIER.fullmatch(history["scope"]):
        raise Invalid("invalid-record")

    seen = set()
    active = set()
    for position, entry in enumerate(history["migrations"], 1):
        name = entry["id"]
        if not IDENTIFIER.fullmatch(name):
            raise Invalid("invalid-record")
        if name in seen:
            raise Invalid("duplicate-id")
        seen.add(name)
        if type(entry["sequence"]) is not int or entry["sequence"] != position:
            raise Invalid("invalid-order")
        if entry["phase"] == "expand":
            active.add(name)
        elif entry["expansion"] not in active:
            raise Invalid("invalid-expansion")
        elif entry["phase"] == "contract":
            active.remove(entry["expansion"])
        for path in [*entry["artifacts"], entry["recovery"]]:
            check_path(path)
    return history


class Repository:
    """Use literal paths and raw Git objects, independent of checkout filters."""

    def __init__(self, root):
        self.root = root
        self.env = {
            k: os.environ[k] for k in ("PATH", "LANG", "LC_ALL") if k in os.environ
        }
        self.env.update(
            GIT_NO_LAZY_FETCH="1",
            GIT_NO_REPLACE_OBJECTS="1",
            GIT_OPTIONAL_LOCKS="0",
            GIT_TERMINAL_PROMPT="0",
        )

    def git(self, *args):
        result = subprocess.run(
            ["git", "--literal-pathspecs", *args],
            cwd=self.root,
            env=self.env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            timeout=TIMEOUT,
            check=True,
        )
        return result.stdout

    def require_commit(self, revision, label):
        try:
            if (
                OID.fullmatch(revision)
                and self.git("rev-parse", "--verify", revision + "^{commit}").strip()
                == revision.encode()
            ):
                return
        except subprocess.CalledProcessError:
            pass
        raise Unavailable(label + "-unavailable")

    def blob(self, revision, path):
        record = self.git("ls-tree", "-z", "--full-tree", revision, "--", path)
        if not record:
            return None
        header, name = record.removesuffix(b"\0").split(b"\t", 1)
        mode, kind, oid = header.decode("ascii").split()
        if name != path.encode() or kind != "blob" or mode not in {"100644", "100755"}:
            raise Invalid("unsafe-file")
        return mode, oid

    def history(self, revision, service):
        item = self.blob(revision, f".versat/migrations/{service}.json")
        if item is None:
            return None
        oid = item[1]
        if int(self.git("cat-file", "-s", oid)) > MAX_HISTORY:
            raise Invalid("history-too-large")
        return parse_history(self.git("cat-file", "blob", oid), service)

    def digest(self, oid):
        # Hash incrementally and bound the lifetime of a stalled producer.
        with subprocess.Popen(
            ["git", "cat-file", "blob", oid],
            cwd=self.root,
            env=self.env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        ) as process:
            deadline = Timer(TIMEOUT, process.kill)
            deadline.start()
            try:
                digest = hashlib.file_digest(process.stdout, "sha256").hexdigest()
                if process.wait() != 0:
                    raise Unavailable("blob-unavailable")
                return digest
            finally:
                deadline.cancel()


def compare(repo, args):
    service = args.service
    repo.require_commit(args.base, "base")
    repo.require_commit(args.candidate, "candidate")
    old = repo.history(args.base, service)
    new = repo.history(args.candidate, service)
    if new is None:
        raise Invalid("missing-history")
    if old is None and not args.adopt:
        raise Unavailable("unregistered-service")
    if old is not None and args.adopt:
        raise Invalid("already-registered")
    entries = new["migrations"]
    prior = old["migrations"] if old else []
    if old and (
        any(old[k] != new[k] for k in ("scope", "baseline"))
        or entries[: len(prior)] != prior
    ):
        raise Invalid("history-rewritten")
    appended = entries[len(prior) :]
    if args.expect_change and not appended:
        raise Invalid("migration-required")
    expansions = {m["id"] for m in prior if m["phase"] == "expand"}
    if any(
        m["phase"] == "contract" and m["expansion"] not in expansions for m in appended
    ):
        raise Invalid("premature-contract")

    files = {}
    for index, entry in enumerate(entries):
        for path in [*entry["artifacts"], entry["recovery"]]:
            if path in files:
                continue
            item = repo.blob(args.candidate, path)
            if item is None:
                raise Invalid("missing-artifact")
            if index < len(prior) and item != repo.blob(args.base, path):
                raise Invalid("history-rewritten")
            mode, oid = item
            if int(repo.git("cat-file", "-s", oid)) == 0:
                raise Invalid("empty-artifact")
            files[path] = {"mode": mode, "sha256": repo.digest(oid)}
    return {
        "scope": new["scope"],
        "baseline": new["baseline"],
        "migrations": entries,
        "appended": [m["id"] for m in appended],
        "files": files,
    }


def evaluate(args):
    report = {"schema_version": 1}
    try:
        if not IDENTIFIER.fullmatch(args.service):
            raise Invalid("invalid-service")
        report["service"] = args.service
        report.update(compare(Repository(args.root), args))
    except Invalid as exc:
        return 1, report | {"status": "fail", "diagnostic": str(exc)}
    except Unavailable as exc:
        return 2, report | {"status": "unverified", "diagnostic": str(exc)}
    except (OSError, subprocess.SubprocessError, UnicodeError):
        return 2, report | {"status": "unverified", "diagnostic": "git-unavailable"}
    return 0, report | {
        "status": "pass",
        "base": args.base,
        "candidate": args.candidate,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--root", required=True, type=Path)
    for key in ("base", "candidate", "service"):
        parser.add_argument("--" + key, required=True)
    parser.add_argument("--expect-change", action="store_true")
    parser.add_argument("--adopt", action="store_true")
    code, report = evaluate(parser.parse_args())
    print(json.dumps(report, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
