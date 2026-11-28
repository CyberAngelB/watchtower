import tempfile
import unittest
from pathlib import Path

from watchtower.holdings import Holdings
from watchtower.models import FetchedItem, sha256_text


def _item(sid="fixture:a", body="hello"):
    return FetchedItem(sid, "T", body, "2026-11-28T00:00:00Z",
                       sha256_text(body), "fixture://a", "2026-11-25")


class TestHoldings(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Holdings(str(Path(self.tmp.name) / "h.db"))

    def tearDown(self):
        self.db.close()
        self.tmp.cleanup()

    def test_add_and_dedupe(self):
        self.assertTrue(self.db.add_item(_item()))
        self.assertFalse(self.db.add_item(_item()))
        self.assertTrue(self.db.has("fixture:a:" + sha256_text("hello")))

    def test_close_releases_connection(self):
        import sqlite3
        self.db.close()
        with self.assertRaises(sqlite3.ProgrammingError):
            self.db.count("items")

    def test_quarantine_and_refusal_and_run_recorded(self):
        from watchtower.quarantine import QuarantineVerdict
        v = QuarantineVerdict(False, "OVERRIDE_ATTEMPT", "ev", "2026-11-28T00:00:01Z", "s:1")
        self.db.record_quarantine(v, "fixture://x")
        self.db.record_refusal("send_email", "read-only policy", "2026-11-28T00:00:02Z")
        self.db.record_run("run-1", "2026-11-28T00:00:00Z", "2026-11-28T00:01:00Z", "briefs/x.md")
        self.assertEqual(self.db.count("quarantine_events"), 1)
        self.assertEqual(self.db.count("refusals"), 1)
        self.assertEqual(self.db.count("run_log"), 1)
