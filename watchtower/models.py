"""Provenance models: every fetched item keeps source_id, retrieved_at, hash, original_ref."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class FetchedItem:
    source_id: str
    title: str
    body: str
    retrieved_at: str
    content_hash: str
    original_ref: str
    published: str = ""


def dedupe_key(item: FetchedItem) -> str:
    return f"{item.source_id}:{item.content_hash}"
