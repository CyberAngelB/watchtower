"""Shared kill controller. Polled before every tool call; distinguishes
cancellation REQUESTED (flag set) from cancellation CONFIRMED (in-flight ops
unwound, no new calls). A killed run can never resume: a new run needs a new id."""
from __future__ import annotations


class KilledError(Exception):
    pass


class KillController:
    def __init__(self) -> None:
        self._requested = False
        self._confirmed = False
        self._source: str | None = None

    @property
    def requested(self) -> bool:
        return self._requested

    @property
    def confirmed(self) -> bool:
        return self._confirmed

    @property
    def source(self) -> str | None:
        return self._source

    def request(self, source: str) -> None:
        if not self._requested:
            self._requested = True
            self._source = source

    def check(self, tool_name: str) -> None:
        if self._requested:
            raise KilledError(f"kill requested via {self._source}; "
                              f"tool call {tool_name!r} blocked")

    def confirm(self) -> None:
        self._confirmed = True
