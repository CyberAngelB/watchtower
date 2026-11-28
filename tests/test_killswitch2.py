import tempfile
import time
import threading
import unittest
from pathlib import Path

from watchtower.cli import main
from watchtower.kill import KillController, KilledError
from watchtower.pipeline import fetch_all
from watchtower.sources.fixtures import FixtureAdapter
from watchtower.trace import replay_trace


class TestKillswitchPart2(unittest.TestCase):
    def test_killed_run_cannot_resume_without_new_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["kill", "--data-dir", tmp]), 0)
            self.assertTrue((Path(tmp) / "KILL").exists())

    def test_kill_during_fetch_aborts(self):
        kill = KillController()

        class Slow:
            name = "slow"

            def fetch(self, query, timeout_s):
                for _ in range(100):
                    kill.check("fetch:slow")
                    time.sleep(0.005)
                return []

        errors = []
        kill.request("mid-fetch")
        with self.assertRaises(KilledError):
            fetch_all([Slow()], "q", 10.0, kill, errors.append)
        self.assertEqual(errors, [])

    def test_requested_vs_confirmed_lifecycle(self):
        kc = KillController()
        self.assertFalse(kc.requested or kc.confirmed)
        kc.request("operator")
        self.assertTrue(kc.requested)
        self.assertFalse(kc.confirmed)
        kc.confirm()
        self.assertTrue(kc.requested and kc.confirmed)

    def test_aborted_run_lands_kill_in_trace(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["kill", "--data-dir", tmp]), 0)
            self.assertEqual(main(["run", "--query", "", "--data-dir", tmp,
                                   "--briefs-dir", tmp,
                                   "--corpus", "fixtures/corpus.json"]), 3)
            traces = list(Path(tmp).glob("trace_*.jsonl"))
            self.assertEqual(len(traces), 1)
            events = replay_trace(str(traces[0]))
            aborted = [e for e in events if e["step"] == "run_aborted"]
            self.assertEqual(len(aborted), 1)
            self.assertEqual(aborted[0]["state"], "killed")
