import unittest

from watchtower.config import load_config
from watchtower.cost import CostReport, estimate_cost


class TestCost(unittest.TestCase):
    def test_mock_run_costs_zero(self):
        cfg = load_config({"SOURCE_MODE": "mock"})
        report = estimate_cost(cfg, items=5, live_calls=0)
        self.assertIsInstance(report, CostReport)
        self.assertEqual(report.total_usd, 0.0)
        self.assertIn("mock", report.line.lower())

    def test_live_run_reports_calls(self):
        cfg = load_config({"SOURCE_MODE": "live", "KEENABLE_API_KEY": "k"})
        report = estimate_cost(cfg, items=5, live_calls=3)
        self.assertGreaterEqual(report.live_calls, 3)
        self.assertIn("keenable", report.line.lower())

    def test_mock_ignores_live_calls(self):
        cfg = load_config({"SOURCE_MODE": "mock"})
        report = estimate_cost(cfg, items=100, live_calls=7)
        self.assertEqual(report.total_usd, 0.0)
        self.assertEqual(report.live_calls, 0)
        self.assertIn("$0.00", report.line)

    def test_live_zero_calls(self):
        cfg = load_config({"SOURCE_MODE": "live", "KEENABLE_API_KEY": "k"})
        report = estimate_cost(cfg, items=0, live_calls=0)
        self.assertEqual(report.live_calls, 0)
        self.assertIn("keenable-verification", report.line)

    def test_report_is_frozen(self):
        cfg = load_config({"SOURCE_MODE": "mock"})
        report = estimate_cost(cfg, items=1)
        with self.assertRaises(AttributeError):
            report.total_usd = 1.0


if __name__ == "__main__":
    unittest.main()
