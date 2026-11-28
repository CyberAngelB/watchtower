
import tempfile
import unittest
from pathlib import Path

from watchtower.holdings import Holdings
from watchtower.kill import KillController
from watchtower.models import FetchedItem, sha256_text
from watchtower.pipeline import select_new, write_brief


def _item(sid="fixture:a", body="hello"):
    return FetchedItem(sid, "T", body, "2026-11-28T00:00:00Z",
                       sha256_text(body), "fixture://a", "2026-11-25")


class TestSelectAndBrief(unittest.TestCase):
    def test_select_new_skips_known(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Holdings(str(Path(tmp) / "h.db"))
            db.add_item(_item())
            fresh = select_new([_item(), _item("fixture:b", "world")], db, KillController())
            self.assertEqual([i.source_id for i in fresh], ["fixture:b"])
            db.close()

    def test_write_brief_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            p1 = write_brief([_item()], tmp, "run-1", "2026-11-28T00:00:00Z")
            p2 = write_brief([_item()], tmp, "run-1", "2026-11-28T00:00:00Z")
            self.assertEqual(Path(p1).read_text(encoding="utf-8"),
                             Path(p2).read_text(encoding="utf-8"))
            self.assertIn("run-1", Path(p1).read_text(encoding="utf-8"))
