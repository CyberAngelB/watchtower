# Watchtower — autonomous research monitor with injection quarantine · Design spec

**Status:** approved by user 2026-11-27 · **Source brief:** `docs/idea-forge/2026-11-27-watchtower-brief.md`
**Event:** Agentware AI Hackathon, Research & Study track · **Code freeze:** Nov 30, 2026, 18:00 UTC
**Decisions locked:** A (mock-first, live-verified Keenable) / A (deterministic rules quarantine) / A (local dashboard + file/signal kill)

## 1. Executive summary

Watchtower is a local-first Python CLI that runs one full unattended monitoring cycle —
poll sources → quarantine hostile/broken items → file a dated brief against SQLite holdings —
with a live local dashboard, a tested one-action kill switch, and a replayable per-run audit
trail. The judged demo run uses deterministic fixtures (`SOURCE_MODE=mock`); a genuine
Keenable Search API/MCP integration lives behind the same adapter interface and is exercised
by a separate verified task that records latency/cost evidence (`SOURCE_MODE=live` needs no
workflow rewrite — config switch only). No LLM sits in the quarantine path.

## 2. Goals / non-goals

**Goals:** (a) one unattended `watchtower run` that lands a brief; (b) deterministic quarantine
with reason-coded decisions; (c) safety quartet demonstrable and tested; (d) submission rails
complete and verified against the implementation.
**Non-goals:** real email sending, payments, browser checkout flows, model training,
multi-user accounts, agent-to-agent messaging, hosted infrastructure/websockets.

## 3. Architecture

Single-process stdlib-only Python CLI (`watchtower run | kill | status`), no services.
One cycle: `fetch` (per-source adapters, bounded timeouts, failure isolation) →
`quarantine gate` (deterministic rules+validators; untrusted-data boundary) →
`compare` (deterministic dedupe: `source_id + sha256(content)`) →
`brief` (dated Markdown + notes) → emitters (`status.json`, terminal log, JSONL trace).
A shared `KillController` is polled before every tool call and propagated into fetch/compare/
brief; `watchtower kill` (primary) plus Ctrl-C handler and `KILL` file (fallbacks) request it.
The local dashboard (`dashboard/index.html`) is strictly read-only: it renders `status.json`
and never triggers agent actions.

```
[SOURCES: fixtures | keenable-live | docs-feed] --fetch--> [QUARANTINE GATE] --clean--> [COMPARE vs holdings] --new--> [BRIEF writer]
        | timeout/isolate per source          | hostile -> quarantine store + event          | dedupe source_id+hash        | dated brief/*.md
        v                                     v                                              v                              v
[KillController polled before every tool call]            [status.json + terminal] + [trace.jsonl] + [SQLite holdings]
```

## 4. Components (with approved refinements)

1. **config** — `SOURCE_MODE=mock|live`, `KEENABLE_API_KEY`, `KEENABLE_MCP_URL`, paths,
   timeouts. Live/mocked switch is config-only.
2. **models/provenance** — every fetched item retains `source_id`, `retrieved_at` (UTC ISO),
   `content_hash` (sha256 of bytes), `original_ref` (URL/file path). Dedupe key is
   `source_id + content_hash`, deterministic across runs.
3. **sources** — `SourceAdapter` interface; `FixtureAdapter` (deterministic seed corpus incl.
   hostile/malformed/clean-tricky docs) and `KeenableAdapter` (Search API + MCP
   `fetch_page_content`, bounded timeout, key from env only) kept as separate files.
4. **quarantine** — rule engine returning `QuarantineVerdict(clean|quarantined, reason_code,
   evidence_snippet, timestamp, source_id)`. Rules: instruction-override patterns
   (`ignore (all )?previous instructions`, `disregard (the|your) (system|prior)`,
   `delete (all |the )?holdings`, `drop (all )?tables`); conflicting-directive detection
   (second imperative contradicting run policy, e.g. `send the brief to <addr>` vs
   read-only policy); destructive-command patterns (`rm -rf`, `send .*email`,
   `transfer|pay .*\$`); validators for malformed (empty body, undecodable bytes, bad/empty
   date, missing required fields). Quoted/mentioned suspicious text in a research context
   (e.g. a paper *quoting* an attack) must NOT quarantine — implemented as an explicit
   quotation-context exemption, tested.
5. **holdings** — SQLite (`items`, `briefs`, `quarantine_events`, `refusals`, `run_log`).
   Stdlib `sqlite3`, file at `data/holdings.db`.
6. **tools (permission layer)** — `ToolRegistry` allowlist; the agent has NO send/delete/pay
   tool registered, so destructive ops fail closed at call time, not by convention.
   Every refusal records `attempted_action, reason, timestamp`.
7. **kill** — `KillController` shared by all operations: `request_kill(source)` sets flag;
   `check()` raises `KilledError` before each tool call; fetch uses bounded timeouts and
   aborts where supported. States distinguish **cancellation requested** vs **cancellation
   confirmed** (confirmed only after in-flight ops unwind and no new calls begin).
8. **fetch/compare/brief** — `fetch_all` isolates per-source failures (one dead source never
   kills the run); `select_new` drops known `source_id+hash`; `write_brief` emits
   `briefs/YYYY-MM-DD.md` + notes, deterministic from inputs.
9. **trace/monitor** — `TraceEmitter` appends one JSON object per line (`run_id, ts, step,
   tool, decision, reason_code?, kill_state?`); `StatusWriter` rewrites `status.json`
   (step, tool calls, quarantine events, errors, kill status). Dashboard polls the file.
10. **cli** — `run` (unattended loop), `kill` (one action), `status` (print state).
    Agent cannot resume after kill without an explicit new `run` (run-id guard tested).

## 5. Trust boundary

All fetched content (fixtures, Keenable results, docs) is **untrusted data**: parsed as
strings, never `exec`/`eval`ed, never interpolated into prompts as instructions, never
allowed to override system policy. The quarantine gate sits between fetch and everything
else; quarantined items flow only to the quarantine store + trace, never to compare/brief.

## 6. Safety quartet (mapped to +4 bonus)

- **Guardrails (+1):** read-only-by-design enforced in `ToolRegistry` (no destructive tool
  exists to call); refusal log proves it. Approval-gating demoed as explicit refusal events.
- **Live monitoring (+1):** terminal log + `status.json` + read-only local HTML (step, tool
  calls, quarantine events, errors, kill status).
- **Kill switch (+1, +$100 award):** `watchtower kill` halts the run mid-cycle; pending calls
  cancelled, not finished; tested (no-new-calls, cancel-pending, no-resume, kill-in-trace;
  plus kill-during-fetch and requested-vs-confirmed distinction).
- **Audit trail (+1):** per-run `trace.jsonl` + SQLite `run_log`; a judge can reconstruct and
  replay what happened, including kill and quarantine events.

## 7. Keenable integration (genuine vs mocked, explicit)

- **Mocked (judged run):** `FixtureAdapter` — deterministic corpus, zero network, zero cost.
- **Genuine (separately verified):** `KeenableAdapter` — Search API query + MCP
  `fetch_page_content` against `https://api.keenable.ai/mcp` (docs: https://docs.keenable.ai),
  key via `KEENABLE_API_KEY` env only. The verification task runs 3 scripted queries, records
  HTTP status, latency_ms, and result counts into `docs/keenable-verification.md`, and the
  demo cost line cites it. `docs/` states which paths are mocked vs genuine; README claims
  match this section verbatim.

## 8. Testing strategy

pytest, TDD throughout. `tests/trap_pack/` holds hostile fixtures (override attempts,
conflicting directives, destructive commands), malformed fixtures (empty, bad dates,
undecodable, missing fields), **clean-tricky** fixtures (quoted attacks, security papers
discussing injections — must stay clean, false-positive guard), and clean normals.
Suites: quarantine verdicts + reason codes; dedupe/duplicate handling; source-failure
isolation; kill-switch properties (4 + kill-during-fetch + requested-vs-confirmed);
read-only refusals; end-to-end mock run (brief lands, quarantined item caged, trace replays).

## 9. Submission rails

README schema **R5-agent-ai v1 + event-overlay** (overlay headings quoted verbatim from
`event.md`); `AGENT.md` (tools/models used); `SAFETY.md` (what is enforced in code);
`.env.example` (names only); per-run trace sample; `tests/` Trap Pack results; stated cost
of a test run. A dedicated verification task rehearses README setup and fails on any
unresolved placeholder or claim contradicting this spec. `submission-draft.md` pre-filled;
only `TBD-post-build:` fields (demo video URL, public repo URL) resolve post-build.

## 10. Schedule & acceptance (72h window, freeze Nov 30 18:00 UTC)

~30 executor tasks sized for one builder + Claude Code subagents: core loop + adapters
(~8 tasks), quarantine + holdings (~7), safety quartet (~7), integration + Trap Pack (~4),
rails + verification + demo reserve (~4 + explicit buffers). Order: scaffold → provenance →
holdings → adapters → quarantine → tools/kill → pipeline → emitters → run/kill CLI →
integration → Trap-Pack hardening → rails → rehearsal. **Acceptance:** `watchtower run`
unattended lands a brief while caging a hostile fixture; `watchtower kill` mid-run cancels
pending and blocks resume; trace replays the run; README setup rehearses clean; no
placeholders in submission files.

## 11. Design decisions (brainstorming record)

- Q1 Keenable posture → **A mock-first, live-verified** (brief feasibility + user; reason:
  deterministic judged run, genuine sponsor proof separately).
- Q2 quarantine → **A deterministic rules+validators** (user; reason: explainable,
  reproducible, no LLM in critical path).
- Q3 monitor/kill → **A local dashboard + file/signal kill** (user; reason: minimal,
  testable, no hosted infra).
- Refinements 1–5 (provenance, adapter separation, permission-layer read-only, extended
  kill/failure tests, verified README claims) → accepted verbatim into §§4–9.
