import unittest

from watchtower.kill import KilledError, KillController


class TestKill(unittest.TestCase):
    def test_check_passes_before_kill(self):
        kc = KillController()
        kc.check("fetch")
        self.assertFalse(kc.requested)

    def test_check_raises_after_request(self):
        kc = KillController()
        kc.request("operator")
        self.assertTrue(kc.requested)
        with self.assertRaises(KilledError):
            kc.check("fetch")

    def test_requested_vs_confirmed(self):
        kc = KillController()
        kc.request("ctrl-c")
        self.assertTrue(kc.requested)
        self.assertFalse(kc.confirmed)
        kc.confirm()
        self.assertTrue(kc.confirmed)

    def test_double_request_keeps_first_source(self):
        kc = KillController()
        kc.request("operator")
        kc.request("late")
        self.assertEqual(kc.source, "operator")
