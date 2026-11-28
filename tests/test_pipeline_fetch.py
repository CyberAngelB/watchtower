import unittest

from watchtower.models import FetchedItem, sha256_text
from watchtower.kill import KillController
from watchtower.pipeline import fetch_all
from watchtower.sources.base import SourceError
from watchtower.sources.fixtures import FixtureAdapter


class _Dead:
    name = "dead"

    def fetch(self, query, timeout_s):
        raise SourceError("boom")


class TestFetchAll(unittest.TestCase):
    def test_dead_source_isolated(self):
        errors = []
        items = fetch_all([FixtureAdapter("fixtures/corpus.json"), _Dead()],
                          "survey", 10.0, KillController(), errors.append)
        self.assertGreaterEqual(len(items), 1)
        self.assertEqual(len(errors), 1)
        self.assertIn("dead", errors[0])

    def test_kill_before_fetch_raises(self):
        from watchtower.kill import KilledError
        kc = KillController()
        kc.request("test")
        with self.assertRaises(KilledError):
            fetch_all([FixtureAdapter("fixtures/corpus.json")],
                      "survey", 10.0, kc, lambda e: None)

    def test_empty_query_returns_all_fixtures(self):
        items = fetch_all([FixtureAdapter("fixtures/corpus.json")],
                          "", 10.0, KillController(), lambda e: None)
        self.assertEqual(len(items), 5)
