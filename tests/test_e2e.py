import json
import tempfile
import unittest
from pathlib import Path

from watchtower.cli import main
from watchtower.trace import replay_trace

class TestEndToEnd(unittest.TestCase):
    def test_unattended_run_replays_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = main(["run", "--query", "", "--data-dir", tmp,
                         "--briefs-dir", tmp, "--corpus", "fixtures/corpus.json"])
            self.assertEqual(code, 0)
            traces = list(Path(tmp).glob("trace_*.jsonl"))
            self.assertEqual(len(traces), 1)
            events = replay_trace(str(traces[0]))
            steps = [e["step"] for e in events]
            self.assertIn("run_start", steps)
            self.assertIn("run_end", steps)
            decisions = [e.get("decision") for e in events if e["step"] == "quarantine"]
            self.assertIn("OVERRIDE_ATTEMPT", decisions)
            self.assertIn("CLEAN", decisions)
            run_end = next(e for e in events if e["step"] == "run_end")
            self.assertGreater(run_end["brief_items"], 0)
            status = json.loads((Path(tmp) / "status.json").read_text(encoding="utf-8"))
            self.assertEqual(status["step"], "done")
            self.assertGreaterEqual(len(status["quarantine_events"]), 1)
