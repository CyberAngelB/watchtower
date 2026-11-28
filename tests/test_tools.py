import tempfile
import unittest
from pathlib import Path

from watchtower.holdings import Holdings
from watchtower.tools import READ_ONLY_TOOLS, RefusedError, ToolRegistry


class TestTools(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.holdings = Holdings(str(Path(self.tmp.name) / "h.db"))
        self.reg = ToolRegistry(self.holdings)

    def tearDown(self):
        self.holdings.close()
        self.tmp.cleanup()

    def test_allowed_tool_runs(self):
        self.reg.register("search", lambda q: [q])
        self.assertEqual(self.reg.call("search", "x"), ["x"])

    def test_unregistered_tool_refused_and_logged(self):
        with self.assertRaises(RefusedError):
            self.reg.call("send_email", "ops@example.test")

    def test_destructive_names_never_registerable(self):
        with self.assertRaises(RefusedError):
            self.reg.register("delete_holdings", lambda: None)
        self.assertNotIn("delete_holdings", READ_ONLY_TOOLS)
