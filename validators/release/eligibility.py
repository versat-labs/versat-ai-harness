"""Evaluate a possible routine release using the reviewed provider."""

from pathlib import Path
import subprocess
import sys
import tempfile

PACKAGE = Path(__file__).resolve().parents[2]


def eligible(root, base):
    if base is None:
        return False
    try:
        if root.resolve() == PACKAGE:
            source = subprocess.check_output(
                ["git", "-C", root, "show", f"{base}:validators/release/product.py"],
                stderr=subprocess.DEVNULL,
            )
            with tempfile.TemporaryDirectory() as temporary:
                script = Path(temporary) / "product.py"
                script.write_bytes(source)
                return (
                    subprocess.run(
                        [sys.executable, "-I", "-B", script, root, base],
                        capture_output=True,
                        timeout=90,
                    ).returncode
                    == 0
                )
        if not (root / ".versat/release.yaml").is_file():
            return False
        provider = PACKAGE / "scripts/testing/provider.py"
        if subprocess.run(
            [sys.executable, "-B", provider, "--root", root],
            capture_output=True,
            timeout=60,
        ).returncode:
            return False
        return (
            subprocess.run(
                [
                    sys.executable,
                    "-I",
                    "-B",
                    PACKAGE / "validators/release/product.py",
                    root,
                    base,
                ],
                capture_output=True,
                timeout=90,
            ).returncode
            == 0
        )
    except (OSError, subprocess.SubprocessError):
        return False
