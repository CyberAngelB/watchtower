import unittest

from watchtower.models import FetchedItem, dedupe_key, sha256_text


class TestModels(unittest.TestCase):
    def test_hash_stable(self):
        self.assertEqual(sha256_text("abc"), sha256_text("abc"))
        self.assertEqual(len(sha256_text("abc")), 64)

    def test_item_carries_provenance(self):
        item = FetchedItem(
            source_id="keenable:123",
            title="T",
            body="B",
            retrieved_at="2026-11-28T00:00:00Z",
            content_hash=sha256_text("B"),
            original_ref="https://example.test/p",
        )
        self.assertEqual(dedupe_key(item), "keenable:123:" + sha256_text("B"))

    def test_same_body_different_source_different_key(self):
        mk = lambda s: FetchedItem(s, "T", "same", "2026-11-28T00:00:00Z",
                                   sha256_text("same"), "ref")
        self.assertNotEqual(dedupe_key(mk("a:1")), dedupe_key(mk("b:1")))
