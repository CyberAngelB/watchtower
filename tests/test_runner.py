import tempfile
import unittest
from pathlib import Path

from watchtower.config import load_config
from watchtower.holdings import Holdings
from watchtower.kill import KillController
from watchtower.runner import run_cycle
from watchtower.sources.fixtures import FixtureAdapter
from watchtower.trace import StatusWriter, TraceEmitter


class TestRunner(unittest.TestCase):
    def test_mock_run_lands_brief_and_cages_hostile(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = load_config({"SOURCE_MODE": "mock", "DATA_DIR": tmp, "BRIEFS_DIR": tmp})
            db = Holdings(str(Path(tmp) / "h.db"))
            try:
                trace = TraceEmitter(str(Path(tmp) / "t.jsonl"), "run-e2e")
                status = StatusWriter(str(Path(tmp) / "status.json"))
                summary = run_cycle("", cfg, db, KillController(), trace, status,
                                    [FixtureAdapter("fixtures/corpus.json")])
                self.assertGreater(summary["brief_items"], 0)
                self.assertGreaterEqual(summary["quarantined"], 1)
                self.assertTrue(Path(summary["brief_path"]).exists())
                self.assertEqual(db.count("quarantine_events"), summary["quarantined"])
            finally:
                db.close()
