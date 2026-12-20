"""Release rendering and complete Git comparison on disposable product histories."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

PACKAGE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PACKAGE / "validators/release"))
import product  # noqa: E402


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "Fixture")
        self.git("config", "commit.gpgsign", "false")

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", self.root, *args], text=True
        ).strip()

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def consumer(self):
        self.repo = "example/billing"
        self.git("remote", "add", "origin", "https://github.com/" + self.repo + ".git")
        (self.root / ".versat").mkdir()
        self.config = self.root / ".versat/release.yaml"
        self.config.write_text(
            "schema_version: 1\nrepository: example/billing\nbranch: main\ntag_pattern: 'bill-{version}'\nchangelog: CHANGELOG.md\nfields:\n  - {path: package.json, keys: [version]}\n  - {path: package-lock.json, keys: [version]}\n  - {path: package-lock.json, keys: [packages, '', version]}\n"
        )
        (self.root / ".versat/project.yaml").write_text(
            "project: {visibility: private}\n"
        )
        (self.root / "package.json").write_bytes(
            b'{ "name":"billing", "version": "2.3.4" }\r\n'
        )
        (self.root / "package-lock.json").write_text(
            '{"version":"2.3.4","packages":{"":{"version":"2.3.4"},"lib":{"version":"2.3.4"}}}\n'
        )
        (self.root / "CHANGELOG.md").write_text(
            "# Notes\n\n## [Unreleased]\n\n### Added\n\n- Export receipts.\n\n## [2.3.4] - 2026-01-01\n\n- Prior.\n"
        )
        return self.commit()

    def write_release(self, base, repo, new):
        p = product.contract(self.root, base, repo)
        files = product.render(self.root, base, p, new, "2026-12-08")
        for path, data in files.items():
            (self.root / path).write_bytes(data)
        self.commit()
        return files

    def test_consumer_exact_and_mixed_deltas(self):
        base = self.consumer()
        self.write_release(base, self.repo, "2.4.0")
        candidate = self.git("rev-parse", "HEAD")
        # This is the local entry point. Event-bound comparisons have their own fixtures.
        with patch.dict(os.environ, {"GITHUB_ACTIONS": ""}):
            self.assertTrue(product.qualifies(self.root, base))
        self.assertEqual(
            (self.root / "package.json").read_bytes(),
            b'{ "name":"billing", "version": "2.4.0" }\r\n',
        )
        self.assertIn(
            '"lib":{"version":"2.3.4"}', (self.root / "package-lock.json").read_text()
        )
        for name, transform in [
            ("package.json", lambda s: s.replace("billing", "other")),
            ("CHANGELOG.md", lambda s: s.replace("Prior.", "Different.")),
            ("feature.txt", lambda s: "extra"),
            ("docs/releases/2.4.0.md", lambda s: "extra notes"),
            ("docs/announcements/2.4.0.md", lambda s: "extra post"),
        ]:
            with self.subTest(name=name):
                self.git("switch", "-q", "--detach", candidate)
                path = self.root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(transform(path.read_text() if path.exists() else ""))
                self.commit()
                with self.assertRaises(ValueError):
                    product.classify(self.root, base)
        self.git("switch", "-q", "--detach", candidate)
        (self.root / "package.json").chmod(0o755)
        self.commit()
        with self.assertRaises(ValueError):
            product.classify(self.root, base)

    def test_version_document_boundaries(self):
        heading = "## [2.4.0] - 2026-12-08\n"
        body = "### Added\n\n- [Filters](https://example.invalid/help)\n\n### Fixed\n\n- Totals"
        text = (
            "## [Unreleased]\n- Later.\n"
            + heading
            + body
            + "\n## [2.3.4] - 2026-01-01\n- Old."
        )
        self.assertEqual(
            product.release_notes(text.replace("\n", "\r\n"), "2.4.0", "2026-12-08"),
            body,
        )
        for invalid in (
            "",
            heading + " \n",
            text + "\n" + heading,
            text.replace("12-08", "12-09"),
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                product.release_notes(invalid, "2.4.0", "2026-12-08")

    def test_harness_all_fields_and_legacy_note(self):
        for path in [
            "VERSION",
            "plugin.json",
            ".codex-plugin/plugin.json",
            ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".agents/plugins/marketplace.json",
            "project-templates/base/.versat/standards.lock",
        ]:
            dest = self.root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(PACKAGE / path, dest)
        old = (self.root / "VERSION").read_text().strip()
        log = "## [Unreleased]\n\n### Fixed\n\n- Fix validation.\n\n"
        if old == "0.6.0":
            log += product.LEGACY + "\n\n"
        (self.root / "CHANGELOG.md").write_text(
            log + f"## [{old}] - 2026-01-01\n\n- Earlier.\n"
        )
        base = self.commit()
        major, minor, patch = product.version(old)
        new = f"{major}.{minor}.{patch + 1}"
        files = self.write_release(base, product.HARNESS, new)
        self.assertEqual(len(files), 8)
        self.assertEqual(
            product.release_notes(files["CHANGELOG.md"].decode(), new, "2026-12-08"),
            "### Fixed\n\n- Fix validation.",
        )
        self.assertEqual(
            product.classify(self.root, base, repo=product.HARNESS)["tag"], "v" + new
        )
        self.assertNotIn(
            "Release preparation", (self.root / "CHANGELOG.md").read_text()
        )

    def test_invalid_contracts_versions_and_missing_notes(self):
        base = self.consumer()
        p = product.contract(self.root, base, self.repo)
        for v in ("2.3.4", "2.0.0", "2.4", "2.4.0-rc1"):
            with self.assertRaises(ValueError):
                product.render(self.root, base, p, v, "2026-12-08")
        original = self.config.read_text()
        for invalid in (
            original + "branch: alternate\n",
            original.replace("package.json", "../package.json"),
            original.replace("package.json", ".versat/standards.lock"),
            original.replace("example/billing", "example/other"),
        ):
            self.config.write_text(invalid)
            rev = self.commit()
            with self.assertRaises(ValueError):
                product.contract(self.root, rev, self.repo)
        self.config.write_text(original)
        (self.root / "CHANGELOG.md").write_text("## [Unreleased]\n")
        with self.assertRaisesRegex(ValueError, "substantive"):
            product.render(self.root, self.commit(), p, "2.3.5", "2026-12-08")
