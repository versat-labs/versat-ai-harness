"""Read a restricted, sanitized review and fresh observation on stdin. Never apply."""

from pathlib import Path
import sys
import json
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "validators"))
from infrastructure.policy import plan_findings  # noqa: E402


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate keys")
    return dict(pairs)


def main():
    try:
        raw = sys.stdin.buffer.read(1048577)
        if len(raw) > 1048576:
            raise ValueError("too large")
        data = json.loads(raw, object_pairs_hook=unique)
        findings = plan_findings(data["approved"], data["observed"], int(time.time()))
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
        print("Unverified observation. Supply sanitized plan bindings.")
        return 2
    if findings:
        print("Stop and reconcile", ", ".join(sorted(set(findings))))
        return 1
    print("Reviewed observations match. Execution requires separate authority.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
