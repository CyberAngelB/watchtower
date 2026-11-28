"""Pipeline stage 1: fetch from every adapter. One dead source never kills the run."""
from __future__ import annotations

from collections.abc import Callable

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
