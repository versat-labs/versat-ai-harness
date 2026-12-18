"""Offline dependency graph, comparison and freshness regression cases."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "validators"))
from dependencies import policy as p  # noqa: E402

H = "a" * 64
DIRECT = "app==1"
LOCK = f"app==1 --hash=sha256:{H}\nchild==2 --hash=sha256:{H}"


def wheel(name, version, requires=()):
    return {
        "metadata": {"name": name, "version": version, "requires_dist": requires},
        "download_info": {
            "url": f"https://files.pythonhosted.org/{name}.whl",
            "archive_info": {"hashes": {"sha256": H}},
        },
    }


class GraphTests(unittest.TestCase):
    def graph(self, children=("child>=2",), direct=DIRECT, lock=LOCK):
        report = {
            "version": "1",
            "install": [wheel("app", "1", children), wheel("child", "2", ["app==1"])],
        }
        return p.graph(p.parse(direct), p.parse(lock, True), report)

    def test_reachable_cycle_supported_ranges_and_markers(self):
        graph = self.graph(("child>=2", "ignored; python_version<'2'"), "app>=1,<2")
        self.assertEqual(graph["child"]["path"], ["app", "child"])

    def test_constraints_unreachable_hash_and_source(self):
        for kwargs in [
            dict(direct="app==2"),
            dict(children=()),
            dict(children=["child<2"]),
            dict(lock=LOCK.replace(H, "b" * 64)),
            dict(direct="app @ https://example.invalid/app.whl"),
            dict(lock=DIRECT),
            dict(children=["unknown"]),
        ]:
            with self.subTest(kwargs=kwargs), self.assertRaises(p.Violation):
                self.graph(**kwargs)

    def test_report_origin_and_extras(self):
        root = wheel("app", "1", ["child; extra=='dev'"])
        root["metadata"]["provides_extra"] = ["dev"]
        report = dict(version="1", install=[root, wheel("child", "2")])
        self.assertIn(
            "child", p.graph(p.parse("app[dev]"), p.parse(LOCK, True), report)
        )
        root["download_info"]["url"] = "https://unapproved.invalid/a.whl"
        with self.assertRaises(p.Violation):
            p.graph(p.parse("app[dev]"), p.parse(LOCK, True), report)


class FindingTests(unittest.TestCase):
    def setUp(self):
        self.graph = {
            "lib": {"source": p.SOURCE, "version": "1", "path": ["parent", "lib"]}
        }
        self.new = {"app": self.graph}
        self.row = dict(id="GHSA-demo", severity="high")
        self.obs = dict(
            target="linux", observed=100, source=p.FEED, rows={"lib@1": [self.row]}
        )

    def evaluate(self, old=None, now=120, **kwargs):
        return p.evaluate(old or {}, self.new, self.obs, now, "linux", **kwargs)

    def test_default_block_inherited_stricter_and_new_scope(self):
        code, issues, _ = self.evaluate()
        self.assertEqual((code, issues[0]["fix"]), (1, "Review mitigation"))
        self.assertEqual(self.evaluate(self.new)[0], 0)
        self.assertEqual(self.evaluate(self.new, stricter=["GHSA-demo"])[0], 1)
        self.assertEqual(self.evaluate({"other": self.graph})[0], 1)
        self.obs["rows"]["lib@0"] = []
        self.assertEqual(
            self.evaluate({"app": {"lib": dict(self.graph["lib"], version="0")}})[0], 1
        )

    def test_levels(self):
        for severity, expected in [
            ("critical", 1),
            ("medium", 0),
            ("low", 0),
            ("unknown", 2),
        ]:
            self.row["severity"] = severity
            self.assertEqual(self.evaluate()[0], expected)

    def test_authority_expiry_and_mitigation(self):
        waiver = dict(
            scope=["GHSA-demo", "pip", "lib", "1", p.SOURCE, "app", "linux"],
            authorized=True,
            reason="synthetic",
            issuer="owner",
            mitigation="isolated",
            expires=121,
        )
        self.assertEqual(self.evaluate(decisions=[waiver])[0::2], (0, 121))
        for change in (
            dict(authorized=False),
            dict(scope=[]),
            dict(expires=120),
            dict(mitigation=""),
        ):
            self.assertEqual(self.evaluate(decisions=[waiver | change])[0], 1)

    def test_freshness_and_missing_response(self):
        for now in (99, 100 + p.TTL, 101 + p.TTL):
            with self.assertRaises(ValueError):
                self.evaluate(now=now)
        self.obs["rows"] = {}
        with self.assertRaises(ValueError):
            self.evaluate()
