"""Audit + live view: JSONL trace (replayable) and status.json (dashboard reads it)."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


class TraceEmitter:
    def __init__(self, path: str, run_id: str) -> None:
        self.path = path
        self.run_id = run_id

    def emit(self, event: dict) -> None:
        record = {"run_id": self.run_id, "ts": _now(), **event}
        with open(self.path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record) + "\n")


def replay_trace(path: str) -> list[dict]:
    events: list[dict] = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                events.append(json.loads(line))
    return events


class StatusWriter:
    def __init__(self, path: str) -> None:
        self.path = path
        self._state: dict = {"step": "idle", "tool_calls": [], "quarantine_events": [],
                             "errors": [], "kill_status": "idle"}

    def update(self, **fields) -> None:
        self._state.update(fields)
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as fh:
            json.dump(self._state, fh, indent=2)

    @property
    def state(self) -> dict:
        return dict(self._state)
