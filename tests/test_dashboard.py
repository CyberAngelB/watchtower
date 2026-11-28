import unittest
from pathlib import Path

REQUIRED_IDS = ["wt-step", "wt-tools", "wt-quarantine", "wt-errors", "wt-kill"]


class TestDashboard(unittest.TestCase):
    def test_dashboard_is_readonly_and_complete(self):
        html = Path("dashboard/index.html").read_text(encoding="utf-8")
        for element_id in REQUIRED_IDS:
            self.assertIn(f'id="{element_id}"', html)
        self.assertIn("status.json", html)
        lowered = html.lower()
        self.assertNotIn("websocket", lowered)
        self.assertNotIn("<form", lowered)
        self.assertNotIn("method=\"post\"", lowered)
