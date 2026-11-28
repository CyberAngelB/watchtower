# SAFETY.md — Watchtower (enforced in code, not just documented)

- Guardrails: read-only by design. `ToolRegistry` registers only
  `search/fetch_page/read_holdings/write_brief`; destructive names are rejected at
  registration and unregistered calls raise `RefusedError` AND append to the
  `refusals` table with action, reason, timestamp (`tests/test_tools.py`).
- Live monitoring: terminal log + `status.json` + read-only `dashboard/index.html`
  (step, tool calls, quarantine events, errors, kill status). The dashboard performs
  no fetches that trigger actions — it only renders the status file.
- Kill switch: `watchtower kill` (plus Ctrl-C and `KILL` file) sets the shared
  `KillController` flag polled before every tool call; in-flight fetches use bounded
  timeouts and unwind via `KilledError`. Proven by `tests/test_killswitch*.py`:
  no new calls after kill, pending cancelled, no resume without a new run, kill in
  the trace, kill-during-fetch, requested-vs-confirmed.
- Audit trail: per-run `trace_<run-id>.jsonl` replayable via
  `watchtower.trace.replay_trace` (the trace file is the audit record); quarantine events carry reason code, evidence,
  timestamp, source id; kill events recorded with source.
- Trust boundary: all fetched content is untrusted data — parsed as strings, never
  executed, never allowed to override policy; quarantined items never reach the brief.
