"""Source adapter contract shared by mock and live adapters."""
from __future__ import annotations

from typing import Protocol

from watchtower.models import FetchedItem


class SourceError(Exception):
    pass


class SourceAdapter(Protocol):
    name: str

    def fetch(self, query: str, timeout_s: float) -> list[FetchedItem]:
        ...
