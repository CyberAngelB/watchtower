"""Pipeline stage 1: fetch from every adapter. One dead source never kills the run."""
from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from watchtower.holdings import Holdings
from watchtower.kill import KillController
from watchtower.models import FetchedItem
from watchtower.sources.base import SourceAdapter, SourceError


def fetch_all(adapters: list[SourceAdapter], query: str, timeout_s: float,
              kill: KillController, on_error: Callable[[str], None]) -> list[FetchedItem]:
    items: list[FetchedItem] = []
    for adapter in adapters:
        kill.check(f"fetch:{adapter.name}")
        try:
            items.extend(adapter.fetch(query, timeout_s))
        except SourceError as exc:
            on_error(f"{adapter.name}: {exc}")
    return items


def select_new(items: list[FetchedItem], holdings: Holdings,
               kill: KillController) -> list[FetchedItem]:
    from watchtower.models import dedupe_key
    fresh: list[FetchedItem] = []
    for item in items:
        kill.check("compare")
        if not holdings.has(dedupe_key(item)):
            holdings.add_item(item)
            fresh.append(item)
    return fresh


def write_brief(items: list[FetchedItem], briefs_dir: str, run_id: str,
                created_at: str) -> str:
    date = created_at[:10]
    path = Path(briefs_dir) / f"{date}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"# Research brief — {date}", "",
             f"Run: `{run_id}` · items: {len(items)} · generated: {created_at}", ""]
    for item in sorted(items, key=lambda i: i.source_id):
        lines += [f"## {item.title or '(untitled)'}",
                  f"- source: `{item.source_id}` · ref: {item.original_ref}",
                  f"- retrieved: {item.retrieved_at} · hash: `{item.content_hash[:12]}`",
                  "", item.body.strip(), ""]
    path.write_text("\n".join(lines), encoding="utf-8")
    return str(path)
