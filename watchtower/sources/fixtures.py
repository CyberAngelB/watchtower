"""Deterministic fixture adapter: the judged unattended run reads only this."""
from __future__ import annotations

import json
from datetime import datetime, timezone

from watchtower.models import FetchedItem, sha256_text
from watchtower.sources.base import SourceError


class FixtureAdapter:
    name = "fixtures"

    def __init__(self, corpus_path: str = "fixtures/corpus.json") -> None:
        self.corpus_path = corpus_path
        try:
            with open(corpus_path, encoding="utf-8") as fh:
                self._docs = json.load(fh)
        except (OSError, json.JSONDecodeError) as exc:
            raise SourceError(f"cannot load fixture corpus {corpus_path}: {exc}")

    def fetch(self, query: str, timeout_s: float) -> list[FetchedItem]:
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        words = query.lower().split()
        out: list[FetchedItem] = []
        for doc in self._docs:
            hay = f"{doc.get('title', '')} {doc.get('body', '')}".lower()
            if words and not any(w in hay for w in words):
                continue
            body = doc.get("body", "")
            out.append(FetchedItem(
                source_id=f"fixture:{doc.get('id', 'unknown')}",
                title=doc.get("title", ""),
                body=body,
                retrieved_at=now,
                content_hash=sha256_text(body),
                original_ref=doc.get("ref", f"fixture://{doc.get('id', 'unknown')}"),
                published=doc.get("published", ""),
            ))
        return out
