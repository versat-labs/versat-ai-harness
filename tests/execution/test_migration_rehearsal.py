"""Disposable consumer examples. No deployment logic is shipped in the validator."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import dbm
import json
from pathlib import Path
import sqlite3
import tempfile
from threading import Barrier, Lock
import time
import unittest


class Tables:
    def __init__(self, root):
        self.path = root / "orders.db"

    def execute(self, statement, values=()):
        with closing(sqlite3.connect(self.path)) as db, db:
            return db.execute(statement, values).fetchall()

    def initialize(self):
        self.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, address TEXT)")
        self.execute("INSERT INTO orders VALUES (1, 'A'), (2, 'B')")

    def expand(self):
        self.execute("ALTER TABLE orders ADD COLUMN delivery TEXT")

    def contract(self):
        self.execute("ALTER TABLE orders DROP COLUMN address")

    def read(self, field):
        return dict(self.execute(f"SELECT id, {field} FROM orders"))

    def write(self, key, **changes):
        assignments = ", ".join(f"{name} = ?" for name in changes)
        self.execute(
            f"UPDATE orders SET {assignments} WHERE id = ?", (*changes.values(), key)
        )

    def copy_if_current(self, key, observed):
        self.execute(
            "UPDATE orders SET delivery = address WHERE id = ? AND address = ?",
            (key, observed),
        )


class Documents:
    def __init__(self, root):
        self.path = str(root / "documents")

    def initialize(self):
        with dbm.open(self.path, "n") as db:
            for key, value in enumerate(("A", "B"), 1):
                db[str(key)] = json.dumps({"address": value})

    def expand(self):
        for key in self.read("address"):
            self.write(key, delivery=None)

    def contract(self):
        with dbm.open(self.path, "w") as db:
            for key in db.keys():
                doc = json.loads(db[key])
                del doc["address"]
                db[key] = json.dumps(doc)

    def read(self, field):
        with dbm.open(self.path, "r") as db:
            values = {int(k): json.loads(db[k])[field] for k in db.keys()}
            return (
                {k: v["address"] for k, v in values.items()}
                if field == "delivery"
                else values
            )

    def write(self, key, **changes):
        if "delivery" in changes:
            changes["delivery"] = {"address": changes["delivery"]}
        with dbm.open(self.path, "w") as db:
            db[str(key)] = json.dumps(json.loads(db[str(key)]) | changes)

    def copy_if_current(self, key, observed):
        # The fixture serializes document writers during the compare and write.
        with dbm.open(self.path, "w") as db:
            doc = json.loads(db[str(key)])
            if doc["address"] == observed:
                doc["delivery"] = {"address": observed}
                db[str(key)] = json.dumps(doc)


class RolloutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def stores(self):
        for model in (Tables, Documents):
            store = model(self.root)
            store.initialize()
            yield store

    def test_coexistence_and_reconciliation(self):
        for store in self.stores():
            original = store.read("address")
            store.expand()
            self.assertEqual(store.read("address"), original)
            store.write(1, address="C", delivery="C")
            self.assertEqual(store.read("address")[1], "C")  # old reader after rollback
            observed = store.read("address")[2]
            store.write(2, address="D")  # old writer after worker read
            store.copy_if_current(2, observed)
            self.assertIsNone(store.read("delivery")[2])
            self.assertEqual(store.read("address")[2], "D")
            # Reopen and replay after interruption, including completed keys.
            reopened = type(store)(self.root)
            for _ in range(2):
                for key, address in reopened.read("address").items():
                    reopened.copy_if_current(key, address)
            self.assertEqual(reopened.read("address"), {1: "C", 2: "D"})
            self.assertEqual(reopened.read("delivery"), reopened.read("address"))

    def test_exclusion_failure_and_reconciliation(self):
        for store in self.stores():
            gate = Lock()
            state = self.root / (type(store).__name__ + ".json")
            state.write_text("[]")
            events = []
            writes = []
            release = dict(
                service="orders",
                environment="test",
                target="local",
                revision="r2",
                migration="address-v2",
                digest="fixture-v2",
                baseline="orders-v1",
            )

            def attempt(context, *, crash=False):
                with gate:
                    applied = json.loads(state.read_text())
                    event = {
                        **release,
                        "attempt": len(events) + 1,
                        "checkpoint": applied,
                        "outcome": "blocked",
                        "time": time.monotonic(),
                    }
                    events.append(event)
                    if (
                        any(context.get(k) != v for k, v in release.items())
                        or not context.get("verified")
                        or not context.get("authority")
                    ):
                        return False
                    if applied == [release["digest"]]:
                        verified = store.read("delivery") == store.read("address")
                        if verified:
                            event["outcome"] = "already-applied"
                        return verified
                    if applied:
                        return False
                    state.write_text('["pending"]')
                    writes.append(event["attempt"])
                    store.expand()
                    if context.get("lose_authority"):
                        event["outcome"] = "interrupted"
                        return False
                    for key, address in store.read("address").items():
                        store.copy_if_current(key, address)
                    if crash:
                        event["outcome"] = "unknown"
                        return False
                    if store.read("delivery") != store.read("address"):
                        return False
                    state.write_text(json.dumps([release["digest"]]))
                    event["outcome"] = "confirmed"
                    return True

            ready = dict(
                release, authority=True, verified=True, payload="SECRET_MARKER"
            )
            for key in release:
                self.assertFalse(attempt(ready | {key: "wrong"}))
            for key in ("authority", "verified"):
                self.assertFalse(attempt(ready | {key: False}))
            state.write_text('["unexpected"]')
            self.assertFalse(attempt(ready))
            self.assertFalse(writes)
            state.write_text("[]")
            rendezvous = Barrier(2, timeout=5)

            def competing():
                rendezvous.wait()
                return attempt(ready)

            with ThreadPoolExecutor(max_workers=2) as pool:
                results = [pool.submit(competing) for _ in range(2)]
                self.assertTrue(all(f.result() for f in results))
            self.assertTrue(attempt(ready))
            self.assertEqual(len(writes), 1)
            self.assertEqual([e["outcome"] for e in events].count("confirmed"), 1)
            # A second independent target crashes after a durable write.
            other = self.root / type(store).__name__
            other.mkdir()
            store = type(store)(other)
            store.initialize()
            state = other / "history.json"
            state.write_text("[]")
            self.assertFalse(attempt(ready, crash=True))
            self.assertFalse(attempt(ready))
            self.assertEqual(json.loads(state.read_text()), ["pending"])
            with gate:
                store = type(store)(other)
                self.assertEqual(store.read("delivery"), {1: "A", 2: "B"})
                self.assertEqual(store.read("delivery"), store.read("address"))
                state.write_text(json.dumps([release["digest"]]))
            self.assertTrue(attempt(ready))
            self.assertEqual(len(writes), 2)
            # Stop between expansion and backfill if the lease is lost.
            interrupted = self.root / ("interrupted-" + type(store).__name__)
            interrupted.mkdir()
            store = type(store)(interrupted)
            store.initialize()
            state = interrupted / "history.json"
            state.write_text("[]")
            self.assertFalse(attempt(ready | {"lose_authority": True}))
            self.assertFalse(attempt(ready))
            self.assertEqual(store.read("delivery"), {1: None, 2: None})
            with gate:
                for key, address in store.read("address").items():
                    if store.read("delivery")[key] is None:
                        store.copy_if_current(key, address)
                self.assertEqual(store.read("delivery"), store.read("address"))
                state.write_text(json.dumps([release["digest"]]))
            self.assertTrue(attempt(ready))
            self.assertEqual(len(writes), 3)
            self.assertNotIn("SECRET_MARKER", json.dumps(events))
            self.assertIn("unknown", [e["outcome"] for e in events])
            for event in events:
                self.assertTrue(
                    set(release) | {"attempt", "time", "checkpoint", "outcome"}
                    <= event.keys()
                )

    def test_later_removal_and_forward_recovery(self):
        for store in self.stores():
            store.expand()
            controls = {
                "later_release",
                "clients_retired",
                "rollback_retired",
                "recovery_tested",
                "authorized",
            }

            def remove(observed):
                if not controls <= observed or store.read("address") != store.read(
                    "delivery"
                ):
                    return False
                store.contract()
                return True

            self.assertFalse(remove(controls))
            for key, address in store.read("address").items():
                store.copy_if_current(key, address)
            for missing in controls:
                self.assertFalse(remove(controls - {missing}))
                self.assertEqual(store.read("address"), {1: "A", 2: "B"})
            self.assertTrue(remove(controls))
            store.write(2, delivery="NEW")
            # Rebuild a damaged value from the fixture's trusted change log.
            expected = {1: "A", 2: "NEW"}
            store.write(1, delivery=None)
            started = time.monotonic()
            reopened = type(store)(self.root)
            reopened.write(1, delivery=expected[1])
            self.assertEqual(reopened.read("delivery"), expected)
            self.assertLess(time.monotonic() - started, 30)  # fixture RTO 30s, RPO zero
