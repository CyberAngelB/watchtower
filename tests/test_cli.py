import json
import tempfile
import unittest
from pathlib import Path

from watchtower.cli import main


class TestCli(unittest.TestCase):
    def test_run_produces_brief_status_and_trace(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = main(["run", "--query", "", "--data-dir", tmp,
                          "--briefs-dir", tmp, "--corpus", "fixtures/corpus.json"])
            self.assertEqual(code, 0)
            self.assertTrue(list(Path(tmp).glob("*.md")))
            status = json.loads((Path(tmp) / "status.json").read_text(encoding="utf-8"))
            self.assertEqual(status["step"], "done")
            self.assertTrue(list(Path(tmp).glob("trace_*.jsonl")))

    def test_kill_then_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["kill", "--data-dir", tmp]), 0)
            self.assertTrue((Path(tmp) / "KILL").exists())
            self.assertEqual(main(["status", "--data-dir", tmp]), 0)

    def test_unknown_command_returns_error(self):
        self.assertEqual(main(["frobnicate"]), 2)
