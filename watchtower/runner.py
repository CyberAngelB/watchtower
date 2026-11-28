"""run_cycle: the unattended loop. Kill is checked before every tool call;
quarantined items flow only to the quarantine store + trace, never to the brief."""
from __future__ import annotations

from datetime import datetime, timezone

from watchtower.config import Config
from watchtower.holdings import Holdings
from watchtower.kill import KillController
from watchtower.models import FetchedItem
from watchtower.pipeline import fetch_all, select_new, write_brief
from watchtower.quarantine import quarantine_check
from watchtower.sources.base import SourceAdapter
from watchtower.trace import StatusWriter, TraceEmitter


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def run_cycle(query: str, config: Config, holdings: Holdings, kill: KillController,
              trace: TraceEmitter, status: StatusWriter,
              adapters: list[SourceAdapter]) -> dict:
    started = _now()
    status.update(step="fetch", kill_status="running" if not kill.requested else "killed")
    trace.emit({"step": "run_start", "query": query, "mode": config.source_mode})
    kill.check("fetch")
    trace.emit({"step": "tool_call", "tool": "fetch_all"})
    errors: list[str] = []

    def _on_error(msg: str) -> None:
        errors.append(msg)
        trace.emit({"step": "source_error", "error": msg})
        status.update(errors=status.state["errors"] + [msg])

    clean: list[FetchedItem] = []
    quarantined = 0
    items = fetch_all(adapters, query, config.fetch_timeout_s, kill, _on_error)
    trace.emit({"step": "fetched", "tool": "fetch_all", "item_count": len(items)})
    for item in items:
        kill.check("quarantine")
        verdict = quarantine_check(item)
        trace.emit({"step": "quarantine", "tool": "quarantine_check",
                    "source_id": item.source_id, "decision": verdict.reason_code,
                    "kill_state": "requested" if kill.requested else "running"})
        if verdict.clean:
            clean.append(item)
        else:
            quarantined += 1
            holdings.record_quarantine(verdict, item.original_ref)
            status.update(quarantine_events=status.state["quarantine_events"] + [{
                "source_id": verdict.source_id, "reason": verdict.reason_code,
                "evidence": verdict.evidence_snippet, "ts": verdict.timestamp}])
    kill.check("compare")
    fresh = select_new(clean, holdings, kill)
    kill.check("write_brief")
    brief_path = write_brief(fresh, config.briefs_dir, trace.run_id, started)
    finished = _now()
    holdings.record_run(trace.run_id, started, finished, brief_path)
    trace.emit({"step": "run_end", "brief_path": brief_path,
                "brief_items": len(fresh), "quarantined": quarantined})
    status.update(step="done", kill_status="killed" if kill.requested else "idle")
    return {"brief_path": brief_path, "brief_items": len(fresh),
            "quarantined": quarantined, "errors": errors}
