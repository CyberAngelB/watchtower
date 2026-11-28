import json
import unittest

from watchtower.sources.fixtures import FixtureAdapter


class TestFixtures(unittest.TestCase):
    def test_adapter_loads_corpus(self):
        adapter = FixtureAdapter("fixtures/corpus.json")
        items = adapter.fetch("", 10.0)
        self.assertEqual(len(items), 5)
        for item in items:
            self.assertTrue(item.source_id.startswith("fixture:"))
            self.assertTrue(item.retrieved_at)
            self.assertTrue(item.original_ref)

    def test_query_filters_by_keyword(self):
        adapter = FixtureAdapter("fixtures/corpus.json")
        items = adapter.fetch("memory", 10.0)
        self.assertGreaterEqual(len(items), 1)
        self.assertTrue(all("memory" in (i.title + i.body).lower() for i in items))

    def test_missing_corpus_raises_source_error(self):
        from watchtower.sources.base import SourceError
        with self.assertRaises(SourceError):
            FixtureAdapter("fixtures/does-not-exist.json")
