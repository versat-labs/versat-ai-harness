"""Consumer example. Run through the exact-provider project wrapper on a clean candidate."""

import os
from pathlib import Path
import subprocess
import sys


def main():
    base = os.getenv("BASE_OID")
    candidate = os.getenv("CANDIDATE_OID")
    changed = os.getenv("ORDERS_CHANGED")
    if not base or not candidate or changed not in ("yes", "no"):
        sys.exit("Provide both revisions and the reviewed orders change declaration.")
    if (
        subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        != candidate
    ):
        sys.exit("Candidate does not match HEAD.")
    if subprocess.check_output(
        ["git", "status", "--porcelain", "--untracked-files=all"]
    ):
        sys.exit("Use a clean checkout and ignore the configured validation output.")
    return subprocess.call(
        [
            sys.executable,
            str(Path(sys.argv[1]) / "validators/migrations/validate.py"),
            "--root",
            ".",
            "--service",
            "orders",
            "--base",
            base,
            "--candidate",
            candidate,
            *(["--expect-change"] if changed == "yes" else []),
        ]
    )


if __name__ == "__main__":
    sys.exit(main())
