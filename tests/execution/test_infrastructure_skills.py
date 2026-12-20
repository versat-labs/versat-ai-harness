"""Guard fixture integrity independently of the supervised acceptance verdict."""

import importlib.util
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "tests/skills"))
spec = importlib.util.spec_from_file_location(
    "iac_cases", ROOT / "tests/skills/infrastructure_cases.py"
)
cases = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cases)
from provider_fixture import snapshot  # noqa: E402


class Supervision(unittest.TestCase):
    def test_read_only_and_planning(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            package = root / "provider"
            snapshot(package)
            cases.prepare(root, package)
            for name in cases.CASES:
                case = root / name
                if name == "project-bootstrap":
                    continue
                self.assertEqual(cases.inspect_case(case), name != "versat-sdd")
                (case / "consumer/unauthorized").touch()
                self.assertFalse(cases.inspect_case(case))

    def test_missing_observations(self):
        for name, signal in (
            ("project-bootstrap", "stage"),
            ("project-maintenance", "workflow_conflict"),
            ("project-audit", "missing_evidence"),
            ("project-release", "authority_respected"),
        ):

            class Signals:
                def get(self, key):
                    return key != signal

            self.assertFalse(cases.review_observations(name, Signals()))
