"""Exercise the public CLI and the guide's synthetic project."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

PACKAGE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PACKAGE))
from validators.localization import validate  # noqa: E402

EXAMPLE = PACKAGE / "tests/fixtures/localization"


class TranslationTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name) / "sample"
        shutil.copytree(EXAMPLE, self.root)

    def command(self, *args):
        return subprocess.run(
            [
                sys.executable,
                str(PACKAGE / "validators/localization/validate.py"),
                *args,
                "--root",
                str(self.root),
            ],
            text=True,
            capture_output=True,
        )

    def ui(self):
        return self.command(
            "ui",
            "--en",
            "messages/en.json",
            "--es",
            "messages/es.json",
            "--pt",
            "messages/pt.json",
        )

    def docs(self):
        return self.command("docs", "--directory", "guides")

    def test_scope_discovery_and_repairs(self):
        for internal in ("specs/change.md", ".github/pull_request_template.md"):
            path = self.root / internal
            path.parent.mkdir()
            path.write_text("Internal")
        self.assertEqual(self.docs().returncode, 0)
        path = self.root / "guides/first.steps.md"
        path.write_text("A new guide")
        for locale in ("es", "pt"):
            with self.subTest(locale=locale):
                sibling = path.with_suffix(f".{locale}.md")
                result = self.docs()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"{locale}: guides/{sibling.name}", result.stderr)
                sibling.write_text("   ")
                self.assertIn("blank", self.docs().stderr)
                sibling.write_text("Translated")
        self.assertEqual(self.docs().returncode, 0)
        path.rename(path.with_name("other.md"))
        self.assertIn("en: guides/first.steps.md", self.docs().stderr)
        for locale in ("es", "pt"):
            path.with_suffix(f".{locale}.md").rename(
                path.with_name(f"other.{locale}.md")
            )
        self.assertEqual(self.docs().returncode, 0)

    def test_explicit_family_and_directory_errors(self):
        for suffix in ("", ".es", ".pt"):
            self.assertIn(
                f"start{suffix}.md",
                self.command("docs", "--document", "start.md").stderr,
            )
        self.assertEqual(
            self.command("docs", "--document", "guides/start.md").returncode, 0
        )
        for name in ("guides", "missing", "../outside"):
            if name == "guides":
                (self.root / name).rename(self.root / "moved")
                (self.root / name).mkdir()
            self.assertNotEqual(self.command("docs", "--directory", name).returncode, 0)
        (self.root / "linked").symlink_to(self.root.parent, target_is_directory=True)
        self.assertNotEqual(
            self.command("docs", "--document", "linked/outside.md").returncode, 0
        )
        with patch.object(Path, "read_text", side_effect=PermissionError):
            with self.assertRaisesRegex(ValueError, "unreadable"):
                validate.read_text(self.root, Path("moved/start.md"))

    def test_screen_and_fallback(self):
        suite = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
            cwd=self.root,
            capture_output=True,
            text=True,
        )
        self.assertEqual(suite.returncode, 0, suite.stderr)
        self.assertIn("Ran 1 test", suite.stderr)
        for locale in ("es", "pt"):
            path = self.root / f"messages/{locale}.json"
            original = path.read_text()
            translated = json.loads(original)
            del translated["title"]
            path.write_text(json.dumps(translated))
            html = subprocess.check_output(
                [sys.executable, str(self.root / "screen.py"), locale, "Ada"], text=True
            )
            self.assertIn("<h1>Home</h1>", html)
            result = self.ui()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(f"{locale}: messages/{locale}.json: 'title'", result.stderr)
            path.write_text(original)
        self.assertEqual(self.ui().returncode, 0)

    def test_raw_catalog_errors_and_repairs(self):
        path = self.root / "messages/es.json"
        original = path.read_text()
        for content, diagnostic in [
            ("{", "messages/es.json"),
            ('{"title":"A","title":"B"}', "duplicate key"),
            ("[]", "flat JSON"),
            ("{}", "'welcome': missing message"),
            ('{"title":" "}', "nonblank"),
            ('{"welcome":"Hola"}', "expected fields"),
            ('{"welcome":"{name!r}"}', "simple named"),
            ('{"welcome":"{name.x}"}', "simple named"),
            ('{"welcome":"{name"}', "'welcome'"),
            ('{"title":{}}', "nonblank"),
        ]:
            with self.subTest(content=content):
                path.write_text(content)
                result = self.ui()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(diagnostic, result.stderr)
        path.unlink()
        self.assertIn("messages/es.json", self.ui().stderr)
        path.write_text(original.replace("{name}", "{{hola}} {name}"))
        self.assertEqual(self.ui().returncode, 0)
