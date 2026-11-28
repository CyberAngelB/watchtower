import json
import tempfile
import unittest
from pathlib import Path

from watchtower.trace import StatusWriter, TraceEmitter, replay_trace


class TestTrace(unittest.TestCase):
    def test_emit_and_replay(self):
        with tempfile.TemporaryDirectory() as tmp:
            tp = str(Path(tmp) / "t.jsonl")
            em = TraceEmitter(tp, run_id="run-9")
            em.emit({"step": "fetch", "tool": "fetch:fixtures"})
            em.emit({"step": "kill", "kill_state": "requested"})
            events = replay_trace(tp)
            self.assertEqual(len(events), 2)
            self.assertEqual(events[0]["run_id"], "run-9")
            self.assertIn("ts", events[0])

    def test_status_update_merges(self):
        with tempfile.TemporaryDirectory() as tmp:
            sp = str(Path(tmp) / "status.json")
            sw = StatusWriter(sp)
            sw.update(step="fetch", kill_status="idle")
            sw.update(tool_calls=["fetch:fixtures"])
            data = json.loads(Path(sp).read_text(encoding="utf-8"))
            self.assertEqual(data["step"], "fetch")
            self.assertEqual(data["tool_calls"], ["fetch:fixtures"])
