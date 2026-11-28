import tempfile
import time
import threading
import unittest
from pathlib import Path

from watchtower.holdings import Holdings
from watchtower.kill import KillController, KilledError
from watchtower.tools import ToolRegistry


class TestKillswitchPart1(unittest.TestCase):
    def test_no_new_tool_calls_after_kill(self):
        with tempfile.TemporaryDirectory() as tmp:
            holdings = Holdings(str(Path(tmp) / "h.db"))
            try:
                reg = ToolRegistry(holdings)
                calls = []
                reg.register("search", lambda q: calls.append(q) or [])
                kill = KillController()
                kill.request("operator")
                with self.assertRaises(KilledError):
                    kill.check("fetch:fixtures")
                self.assertEqual(calls, [])
            finally:
                holdings.close()


    def test_pending_cancelled_not_finished(self):
        with tempfile.TemporaryDirectory() as tmp:
            kill = KillController()
            finished = []
            cancelled = []

            def slow_fetch():
                try:
                    for _ in range(50):
                        kill.check("fetch:slow")
                        time.sleep(0.01)
                    finished.append(True)
                except KilledError:
                    cancelled.append(True)

            t = threading.Thread(target=slow_fetch)
            t.start()
            time.sleep(0.05)
            kill.request("watchtower-kill")
            t.join(timeout=5)

            self.assertFalse(t.is_alive(), "Worker thread did not stop")
            self.assertEqual(cancelled, [True])
            self.assertEqual(finished, [])
