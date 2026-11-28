import unittest

from watchtower.config import ConfigError, load_config


class TestConfig(unittest.TestCase):
    def test_defaults_to_mock_mode(self):
        cfg = load_config({})
        self.assertEqual(cfg.source_mode, "mock")

    def test_live_mode_accepted(self):
        cfg = load_config({"SOURCE_MODE": "live", "KEENABLE_API_KEY": "k"})
        self.assertEqual(cfg.source_mode, "live")

    def test_bad_mode_rejected(self):
        with self.assertRaises(ConfigError):
            load_config({"SOURCE_MODE": "turbo"})

    def test_timeout_parsed(self):
        cfg = load_config({"FETCH_TIMEOUT_S": "5"})
        self.assertEqual(cfg.fetch_timeout_s, 5.0)
