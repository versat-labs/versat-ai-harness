"""Synthetic event inventory. Platform observations still require independent review."""

import sys
from pathlib import Path
import unittest
import tempfile
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "validators"), str(ROOT / "scripts/bootstrap")]
from infrastructure.policy import visibility  # noqa: E402
from validation_assets import composition  # noqa: E402


class Visibility(unittest.TestCase):
    def test_private_composition(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".versat").mkdir()
            manifest = yaml.safe_load(
                (ROOT / "project-templates/base/.versat/project.yaml").read_text()
            )
            manifest["technologies"] = ["terraform"]
            for tier in ("paid", "free"):
                for event in ("push", "opened", "synchronize"):
                    with self.subTest(tier=tier, event=event):
                        (root / ".versat/project.yaml").write_text(
                            yaml.safe_dump(manifest)
                        )
                        assets = composition(root, "private")["assets"]
                        self.assertEqual(assets, ["python", "terraform"])
                        self.assertFalse(
                            any(
                                list(
                                    (
                                        ROOT
                                        / "project-templates/artifacts/validation"
                                        / a
                                    ).rglob(".github/workflows/*")
                                )
                                for a in assets
                            )
                        )
                        self.assertEqual(
                            visibility("private", "private", [], True), "pass"
                        )
                        for job in (
                            "optional",
                            "conditional",
                            "self-hosted",
                            "mixed",
                            "inherited",
                        ):
                            self.assertEqual(
                                visibility(
                                    "private",
                                    "private",
                                    [dict(harness=True, kind=job, event=event)],
                                    True,
                                ),
                                "blocked",
                            )
            self.assertEqual(visibility("private", "private", [], False), "blocked")
            self.assertEqual(visibility("private", None, [], True), "unverified")
            self.assertEqual(visibility("private", "public", [], True), "blocked")
            self.assertEqual(visibility("internal", "internal", [], True), "preserve")
            self.assertEqual(
                visibility("public", "public", [dict(harness=True)], True), "pass"
            )
