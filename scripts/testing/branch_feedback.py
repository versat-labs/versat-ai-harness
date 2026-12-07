"""Run the configured translation suite for a public topic push."""

import argparse
from pathlib import Path
from common import contract
from run import run_project


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    root = parser.parse_args().root.resolve()
    config = contract.load_config(root)
    if "translations" not in config["required_suites"]:
        return 0
    report, _ = run_project(root, selected=["translations"], context="ci")
    return 0 if report["result"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
