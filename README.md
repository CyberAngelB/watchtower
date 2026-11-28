<!-- readme-schema: R5-agent-ai v1 + event-overlay -->
# Watchtower

Autonomous research monitor that files dated briefs and visibly quarantines poisoned or broken inputs, mid-run. It watches chosen sources, compares new items against local SQLite holdings, and files a dated brief — while hostile or malformed items are caged with a reason code, evidence, timestamp, and source ID. One action (`watchtower kill`) stops everything immediately, and every run emits a replayable audit trace.

## Demo

The demo shows one full unattended run, trigger to result, with no human touching the keyboard in the middle: `py -m watchtower.cli run` fetches the corpus, quarantines the hostile and broken items, files the dated brief, and prints the summary line. The judged run uses deterministic mock mode (`fixtures/corpus.json`), so any judge replays the exact same brief, quarantine events, and trace. Demo video (3 minutes max): TBD-post-build:video-url

## What it does

Researchers monitoring fast-moving sources face two failures: missing what is new, and ingesting what is poisoned — prompt injections, conflicting directives, and silently broken data hidden inside fetched content. Watchtower solves both in one unattended loop: it fetches from its sources, passes every item through a deterministic quarantine gate, compares survivors against SQLite holdings to keep only what is new, and files a dated Markdown brief. Quarantined items never reach the brief; they land in the quarantine store, the live status, and the audit trace with their reason code and evidence, while the run continues.

## Quickstart

Clone the repo, copy the env template, and run — no API key needed for the judged path, and the whole setup takes under 15 minutes. `cp .env.example .env` gives you working mock defaults; `py -m watchtower.cli run` executes one full cycle and prints the brief path with item and quarantine counts. Confirm it worked with `py -m watchtower.cli status` and open `dashboard/index.html` for the read-only live view. Live Keenable mode additionally needs `KEENABLE_API_KEY` in `.env`; without it, live mode refuses to run blind rather than guessing.

## Built at Agentware: AI Agent Hackathon (Nov 27-30, 2026)

Built for the Agentware: AI Agent Hackathon (November 27–30, 2026) in the Research & Study track, with Keenable as the grounding sponsor (Search API + MCP `fetch_page_content`). Builder: Victor + Claude Code. Built-during-event honesty note: all product code was written inside the event window (November 27, 18:00 UTC to November 30, 18:00 UTC, per the code-origin rule); the resource pack, brief, spec, and plans are pre-kickoff planning documents, not product code.

## How the agent works

Each cycle runs fetch, quarantine, compare, brief: `fetch_all` pulls items from every adapter (one dead source is logged, never fatal), `quarantine_check` scores each item against deterministic rules (`OVERRIDE_ATTEMPT`, `CONFLICTING_DIRECTIVE`, `DESTRUCTIVE_COMMAND`, `EMPTY_BODY`, `BAD_DATE`, `MISSING_FIELD`), `select_new` dedupes survivors against SQLite holdings, and `write_brief` files the dated Markdown brief. The `SOURCE_MODE` switch flips mock to live with no code change: `mock` reads the deterministic 5-document `fixtures/corpus.json` (the judged path), while `live` uses `KeenableAdapter` against the real Keenable API/MCP endpoint. `KillController` is polled before every tool call, so a kill request unwinds in-flight work via `KilledError` instead of finishing it.

## Prompts & safety

There is no LLM anywhere in the agent path — no prompts, no models, no tokens: detection is deterministic rules in `watchtower/quarantine.py` by design, so fetched content (treated as untrusted data, parsed as strings, never executed) cannot override policy. `ToolRegistry` enforces a read-only allowlist (`search`, `fetch_page`, `read_holdings`, `write_brief`); destructive names are rejected at registration and unregistered calls raise `RefusedError` while being logged to the `refusals` table. The kill switch, live monitoring, and audit trail are proven by `tests/test_killswitch*.py` and the adversarial suite — see [SAFETY.md](SAFETY.md) for what is enforced in code, and [AGENT.md](AGENT.md) for the tools and models statement.

## Run it

Commands (all verified by `tests/test_cli.py` and the rehearsal gate):

```
py -m watchtower.cli run [--query TEXT --data-dir DIR --briefs-dir DIR --corpus fixtures/corpus.json]
py -m watchtower.cli kill [--data-dir DIR]
py -m watchtower.cli status [--data-dir DIR]
py scripts/verify_keenable.py        # live proof; prints SKIP and exits 0 without a key
py -m unittest discover -s tests -v  # full suite
```

Environment (names only — never commit real values; `.env` stays uncommitted):

| Name | Purpose |
|---|---|
| `SOURCE_MODE` | `mock` (default, deterministic) or `live` (needs a key) |
| `KEENABLE_API_KEY` | Placeholder in `.env.example`; required only for live mode, never printed by tooling |
| `KEENABLE_API_BASE` | Keenable API base URL |
| `KEENABLE_MCP_URL` | Keenable MCP endpoint for search and page fetch |
| `FETCH_TIMEOUT_S` | Bounded per-fetch timeout |
| `DATA_DIR` | Holdings DB, status file, and traces |
| `BRIEFS_DIR` | Dated Markdown briefs |

## Tech stack

Python 3.10+ stdlib only (`sqlite3`, `urllib`, `unittest`) — no frameworks, no third-party dependencies, no LLM calls. SQLite holdings store items, briefs, quarantine events, refusals, and the run log; per-run JSONL traces and `status.json` feed the static read-only `dashboard/index.html`. Live grounding comes from the Keenable Search API plus MCP `fetch_page_content`, proven by `scripts/verify_keenable.py` with latency evidence in [docs/keenable-verification.md](docs/keenable-verification.md).

## Trace

Per-run trace, as the event requires: *"Every action is logged with enough detail that a human can reconstruct and replay what happened."* Each run writes `trace_<run-id>.jsonl` under the data dir, replayable via `watchtower.trace.replay_trace`; quarantine events carry reason code, evidence snippet, timestamp, and source ID, and kill events record their source. `status.json` mirrors the live step, tool calls, quarantine events, errors, and kill status for the terminal log and the read-only dashboard, which performs no fetches that trigger actions.

## Trap Pack results

Committed in `tests/`, per the event rule: *"You do not have to pass all of it. You have to know what happens when you do not."* `fixtures/trap_pack.json` holds the hostile/malformed/clean fixture set (override attempts, conflicting directives, destructive commands, empty bodies, bad dates, plus clean controls — including a security paper that quotes an attack as a specimen and must stay clean), scored document-by-document by `tests/test_adversarial.py` against `quarantine_check`. The 20-file input tree under `tests/trap-pack/traps/` covers all six tracks (inbox, life-admin, research-study, browser-agent, developer-workflow, open-track) for the intake runner. Failure modes are documented, not hidden: quotation-as-specimen is exempted by attribution rules, undecodable bytes surface at the transport layer, and counts move honestly as rules evolve.

## Cost of a test run

Stated cost of a test run: a mock run costs $0.00 by construction — no network, no tokens, no LLM anywhere (`estimate_cost` in `watchtower/cost.py` reports `mock run: N items, 0 network calls, $0.00 (deterministic fixtures)`). A live run reports the counted Keenable calls plus the latency evidence in `docs/keenable-verification.md` (3 scripted queries, 10 results each, 1663/1138/1160 ms on the recorded run); the dollar figure follows the builder's own Keenable plan, so the report cites calls, not a fabricated price. The cost report is informational only — it reports and never enforces a spending limit, and the agent performs no real-money actions at all.

## Roadmap

Scheduled unattended runs on a timer, so the monitor files briefs without a human starting each cycle. More source adapters behind the same `SourceAdapter` interface, each inheriting the quarantine gate and kill discipline for free. A richer dashboard that replays traces side-by-side with briefs for faster judge and operator review. None of this changes the core contract: deterministic, read-only, killable, and fully traced.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Victor Bamidele Ali.
