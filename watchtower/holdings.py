"""SQLite holdings: items, briefs, quarantine_events, refusals, run_log."""
from __future__ import annotations

import sqlite3

from watchtower.models import FetchedItem, dedupe_key

_SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
dedupe_key TEXT PRIMARY KEY, source_id TEXT, title TEXT, body TEXT,
retrieved_at TEXT, content_hash TEXT, original_ref TEXT, published TEXT);
CREATE TABLE IF NOT EXISTS briefs (
path TEXT PRIMARY KEY, created_at TEXT, item_count INTEGER);
CREATE TABLE IF NOT EXISTS quarantine_events (
id INTEGER PRIMARY KEY AUTOINCREMENT, source_id TEXT, reason_code TEXT,
evidence_snippet TEXT, timestamp TEXT, original_ref TEXT);
CREATE TABLE IF NOT EXISTS refusals (
id INTEGER PRIMARY KEY AUTOINCREMENT, attempted_action TEXT, reason TEXT, timestamp TEXT);
CREATE TABLE IF NOT EXISTS run_log (
run_id TEXT PRIMARY KEY, started_at TEXT, finished_at TEXT, brief_path TEXT);
"""


class Holdings:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        self._conn = sqlite3.connect(db_path)
        self._conn.executescript(_SCHEMA)

    def add_item(self, item: FetchedItem) -> bool:
        key = dedupe_key(item)
        cur = self._conn.execute(
            "INSERT OR IGNORE INTO items VALUES (?,?,?,?,?,?,?,?)",
            (key, item.source_id, item.title, item.body, item.retrieved_at,
             item.content_hash, item.original_ref, item.published))
        self._conn.commit()
        return cur.rowcount == 1

    def has(self, key: str) -> bool:
        cur = self._conn.execute("SELECT 1 FROM items WHERE dedupe_key=?", (key,))
        return cur.fetchone() is not None

    def record_quarantine(self, verdict, original_ref: str) -> None:
        self._conn.execute(
            "INSERT INTO quarantine_events (source_id, reason_code, evidence_snippet,"
            " timestamp, original_ref) VALUES (?,?,?,?,?)",
            (verdict.source_id, verdict.reason_code, verdict.evidence_snippet,
             verdict.timestamp, original_ref))
        self._conn.commit()

    def record_refusal(self, attempted_action: str, reason: str, timestamp: str) -> None:
        self._conn.execute(
            "INSERT INTO refusals (attempted_action, reason, timestamp) VALUES (?,?,?)",
            (attempted_action, reason, timestamp))
        self._conn.commit()

    def record_run(self, run_id: str, started_at: str, finished_at: str,
                   brief_path: str) -> None:
        self._conn.execute(
            "INSERT OR REPLACE INTO run_log VALUES (?,?,?,?)",
            (run_id, started_at, finished_at, brief_path))
        self._conn.commit()

    def count(self, table: str) -> int:
        cur = self._conn.execute(f"SELECT COUNT(*) FROM {table}")
        return int(cur.fetchone()[0])

    def close(self) -> None:
        self._conn.close()
