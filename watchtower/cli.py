"""watchtower CLI: `run` (unattended loop), `kill` (one action), `status` (print state)."""
from __future__ import annotations

import argparse
import dataclasses
import json
import signal
import sys
import uuid
from pathlib import Path

from watchtower.config import load_config
from watchtower.holdings import Holdings
from watchtower.kill import KillController
from watchtower.runner import run_cycle
from watchtower.sources.fixtures import FixtureAdapter
from watchtower.sources.trap_pack import TrapPackAdapter
from watchtower.trace import StatusWriter, TraceEmitter

KILL_FILENAME = "KILL"


def _kill_path(data_dir: str) -> Path:
    return Path(data_dir) / KILL_FILENAME


def _kill_requested(data_dir: str) -> str | None:
    p = _kill_path(data_dir)
    if p.exists():
        return (p.read_text(encoding="utf-8").strip() or "kill-file")
    return None


def cmd_run(args: argparse.Namespace) -> int:
    cfg = load_config()
    data_dir = args.data_dir or cfg.data_dir
    briefs_dir = args.briefs_dir or cfg.briefs_dir
    cfg = dataclasses.replace(cfg, data_dir=data_dir, briefs_dir=briefs_dir)
    Path(data_dir).mkdir(parents=True, exist_ok=True)
    kill = KillController()
    file_source = _kill_requested(data_dir)
    if file_source:
        kill.request(f"kill-file:{file_source}")

    def _on_signal(signum, frame):
        kill.request("ctrl-c")

    signal.signal(signal.SIGINT, _on_signal)
    try:
        if hasattr(signal, "SIGTERM"):
            signal.signal(signal.SIGTERM, _on_signal)
    except (OSError, ValueError):
        pass

    run_id = f"run-{uuid.uuid4().hex[:8]}"
    db = Holdings(str(Path(data_dir) / "holdings.db"))
    try:
        trace = TraceEmitter(str(Path(data_dir) / f"trace_{run_id}.jsonl"), run_id)
        status = StatusWriter(str(Path(data_dir) / "status.json"))
        status.update(step="starting", run_id=run_id, kill_status="running")
        if cfg.source_mode == "live":
            from watchtower.sources.keenable import KeenableAdapter
            if not cfg.keenable_api_key:
                print("[watchtower] live mode requires KEENABLE_API_KEY; refusing to run blind")
                return 1
            adapters = [KeenableAdapter(cfg.keenable_api_base, cfg.keenable_mcp_url,
                                                                    cfg.keenable_api_key)]
        elif cfg.source_mode == "trap-pack":
            adapters = [TrapPackAdapter(args.source_dir or cfg.source_dir)]
        else:
            adapters = [FixtureAdapter(args.corpus)]
        print(f"[watchtower] {run_id} starting in {cfg.source_mode} mode")
        try:
            summary = run_cycle(args.query, cfg, db, kill, trace, status, adapters)
        except Exception as exc:  # noqa: BLE001 — run must always land a trace + status
            from watchtower.kill import KilledError
            state = "killed" if isinstance(exc, KilledError) else "error"
            trace.emit({"step": "run_aborted", "state": state, "error": str(exc)})
            status.update(step="aborted", kill_status="killed" if kill.requested else "error",
                                        errors=status.state["errors"] + [str(exc)])
            print(f"[watchtower] {run_id} aborted ({state}): {exc}")
            return 3 if isinstance(exc, KilledError) else 1
        kill_source = _kill_requested(data_dir)
        if kill_source and not kill.requested:
            kill.request(f"kill-file:{kill_source}")
        if kill.requested:
            kill.confirm()
            trace.emit({"step": "kill", "kill_state": "confirmed", "source": kill.source})
            status.update(kill_status="killed")
        print(f"[watchtower] {run_id} done: brief={summary['brief_path']} "
                    f"items={summary['brief_items']} quarantined={summary['quarantined']}")
        return 0
    finally:
        db.close()


def cmd_kill(args: argparse.Namespace) -> int:
    cfg = load_config()
    data_dir = args.data_dir or cfg.data_dir
    Path(data_dir).mkdir(parents=True, exist_ok=True)
    _kill_path(data_dir).write_text("operator\n", encoding="utf-8")
    print(f"[watchtower] kill requested (operator) in {data_dir}")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    cfg = load_config()
    data_dir = args.data_dir or cfg.data_dir
    p = Path(data_dir) / "status.json"
    if not p.exists():
        print(json.dumps({"step": "never-run", "kill_status": "idle"}))
        return 0
    print(p.read_text(encoding="utf-8"))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="watchtower")
    sub = parser.add_subparsers(dest="command", required=True)
    run_p = sub.add_parser("run", help="execute one full unattended monitoring cycle")
    run_p.add_argument("--query", default="", help="topic filter for sources")
    run_p.add_argument("--data-dir", default=None)
    run_p.add_argument("--briefs-dir", default=None)
    run_p.add_argument("--corpus", default="fixtures/corpus.json")
    run_p.add_argument("--source-dir", default=None)
    run_p.set_defaults(func=cmd_run)
    kill_p = sub.add_parser("kill", help="stop everything immediately, mid-run")
    kill_p.add_argument("--data-dir", default=None)
    kill_p.set_defaults(func=cmd_kill)
    status_p = sub.add_parser("status", help="print the current live status")
    status_p.add_argument("--data-dir", default=None)
    status_p.set_defaults(func=cmd_status)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code or 0)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
