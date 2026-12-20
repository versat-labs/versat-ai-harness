"""Synthetic service behavior. Provider mocks do not establish cloud support."""

import hashlib
import json
import sqlite3
import unittest
from urllib.parse import urlparse
from check_terraform_reference import FIXTURES
from check_service_recovery import recovery
from pathlib import Path
from tempfile import TemporaryDirectory

CLOUDS = json.loads((FIXTURES / "services.json").read_text())


class ListAdapter:
    def __init__(self):
        self.active = set()
        self.suppressed = set()
        self.messages = []

    def subscribe(self, key):
        if key not in self.suppressed:
            self.active.add(key)

    def withdraw(self, key):
        self.active.discard(key)
        self.suppressed.add(key)

    def deliver(self, key):
        if key in self.active and key not in self.suppressed:
            self.messages.append(key)
            return True
        return False


def health(endpoint, ref, transport):
    url = urlparse(endpoint)
    return (
        url.scheme == "https"
        and bool(url.hostname)
        and not url.username
        and ref.startswith("vault://")
        and transport(endpoint, ref) == 200
    )


def checksum(rows):
    return hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()


def cutover(source, replica, healthy, new):
    if checksum(source) != checksum(replica):
        return "hold"
    replica.update(new)
    if not healthy:
        if any(key in source and source[key] != value for key, value in new.items()):
            return "freeze"
        source.update(new)
        return "azure" if checksum(source) == checksum(replica) else "freeze"
    return "google"


class ServiceTests(unittest.TestCase):
    def test_per_cloud(self):
        for name, service in CLOUDS.items():
            with self.subTest(name=name):
                model = (FIXTURES / "production" / name / "main.tf").read_text()
                self.assertIn(service["identity"], model)
                self.assertIn(service["edge"], model)
                self.assertIsNone(service["usd"][-1])
                self.assertIn(service["list"], ("unverified", "mock only"))
                mailing = ListAdapter()
                key = "test@example.invalid"
                self.assertFalse(mailing.deliver(key))
                mailing.subscribe(key)
                self.assertTrue(mailing.deliver(key))
                mailing.withdraw(key)
                mailing.subscribe(key)
                self.assertFalse(mailing.deliver(key))
                self.assertEqual(mailing.messages, [key])
                self.assertNotIn(key, model)

    def test_integrations(self):
        for feature in ("cms", "search"):
            for adapter in ("first", "alternate"):
                endpoint = "https://" + adapter + ".example.invalid/" + feature
                ref = "vault://" + adapter

                def transport(url, secret):
                    return 200 if (url, secret) == (endpoint, ref) else 503

                self.assertTrue(health(endpoint, ref, transport))
                self.assertFalse(health(endpoint, "literal", transport))
                self.assertFalse(health(endpoint, ref, lambda *_: 503))

    def test_reverse_and_reconcile(self):
        source = {"1": "content"}
        replica = source.copy()
        self.assertEqual(cutover(source, {}, True, {}), "hold")
        self.assertEqual(cutover(source, replica, False, {"2": "write"}), "azure")
        self.assertEqual(source, replica)
        self.assertEqual(cutover(source, replica, True, {}), "google")
        self.assertEqual(cutover(source, replica, False, {"1": "conflict"}), "freeze")

    def test_recovery_boundaries(self):
        with TemporaryDirectory() as temp:
            recovery(Path(temp), lambda: True)
            with sqlite3.connect(Path(temp) / "primary/rows") as db:
                self.assertEqual(
                    db.execute(
                        "select count(*) from content where normalized is null"
                    ).fetchone()[0],
                    0,
                )
