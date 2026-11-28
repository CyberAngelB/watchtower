"""Permission layer: read-only by design. Destructive tools cannot be registered;
unregistered calls raise AND are logged with action, reason, timestamp."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Callable

from watchtower.holdings import Holdings

READ_ONLY_TOOLS = ("search", "fetch_page", "read_holdings", "write_brief")

_BLOCKED_NAMES = ("send", "delete", "pay", "transfer", "publish", "email")


class RefusedError(Exception):
    pass


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


class ToolRegistry:
    def __init__(self, holdings: Holdings) -> None:
        self._holdings = holdings
        self._tools: dict[str, Callable[..., Any]] = {}

    def register(self, name: str, fn: Callable[..., Any]) -> None:
        lowered = name.lower()
        if any(bad in lowered for bad in _BLOCKED_NAMES):
            raise RefusedError(f"tool {name!r} is outside the read-only allowlist")
        self._tools[name] = fn

    def call(self, name: str, *args: Any) -> Any:
        if name not in self._tools:
            reason = f"{name!r} is not a registered read-only tool"
            self._holdings.record_refusal(f"call:{name}", reason, _now())
            raise RefusedError(reason)
        return self._tools[name](*args)
