"""Bridge for an independently reviewed whole-project equivalent check."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

from dependencies import policy


def verified_file(root, ref):
    path = Path(ref["path"])
    if (
        not path.is_absolute()
        or path.is_symlink()
        or not path.is_file()
        or path.resolve().is_relative_to(root.resolve())
        or path.stat().st_uid not in (0, os.getuid())
        or path.stat().st_mode & 0o022
        or hashlib.sha256(path.read_bytes()).hexdigest() != ref["sha256"]
    ):
        raise ValueError("Restore the externally pinned dependency control")
    return path


def decisions(root, config):
    authority = config.get("authority")
    if not authority:
        return []
    rows = json.loads(verified_file(root, authority).read_bytes())
    return [
        row
        for row in rows
        if row.get("authorized") is True and row["issuer"] in authority["issuers"]
    ]


def equivalent(root, info, target, spec):
    # The pinned adapter owns all ecosystem-specific checks, including private feeds.
    executable = verified_file(root, spec)
    request = dict(base=info[0], previous=info[1], candidate=info[2], target=target)
    with tempfile.TemporaryDirectory() as scratch:
        run = subprocess.run(
            [executable],
            input=json.dumps(request).encode(),
            env={"HOME": scratch, "PATH": os.defpath},
            cwd=scratch,
            capture_output=True,
            timeout=300,
        )
    if run.returncode == 1:
        raise policy.Violation(
            "Equivalent dependency check failed. Review native diagnostics"
        )
    if run.returncode or len(run.stdout) > 65536:
        raise ValueError("Restore the reviewed native integration")
    result = json.loads(run.stdout)
    if (
        result["inputs"] != policy.digest(request)
        or sorted(result["paths"]) != sorted(set(info[1]) | set(info[2]))
        or result["result"] != "pass"
        or type(result["observed"]) is not int
        or type(result["expires"]) is not int
        or not result["observed"]
        <= time.time()
        < result["expires"]
        <= result["observed"] + policy.TTL
        or type(result["coverage"]) is not int
        or result["coverage"] < 1
        or type(result["findings"]) is not int
        or result["findings"] < 0
    ):
        raise ValueError("Incomplete native dependency evidence")
    return result
