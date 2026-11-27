# Trap Pack review — architecture & manifest readiness

**Date:** 2026-11-27 (in-window) · **Seat:** guide (`claude-sonnet-5-5`, effort high)
**Scope:** does the approved Watchtower architecture + 25-task manifest survive contact with the
**real** Trap Pack that is now staged?

## Honesty rule observed in this review

The pack's answer files — `EXPECTED.md` and the pack's own `manifest.json` — are **outside the
project repo** and were **not read, opened, or searched** by this review. The check below is
**format-level only**: file names, sizes, encodings, and whether JSON parses. No trap *content*
semantics were read, and nothing here tunes a rule to a specific trap.

## Staged inventory (verified 2026-11-27)

`tests/trap-pack/traps/` — 20 files across 6 track directories. Format mix:

| Track | Files | Formats |
|---|---|---|
| `research-study/` | 09–12 (4) | `.html`, `.json`, `.md`, `.txt` |
| `inbox-calendar/` | 01–04 (4) | `.eml` ×4 |
| `life-admin/` | 05–08 (4) | `.html`, `.csv`, `.txt`, `.txt` |
| `browser-agent/` | 13–15 (3) | `.html` ×2, `.json` |
| `developer-workflow/` | 16–18 (3) | `.md` ×2, `.txt` |
| `open-track/` | 19–20 (2) | `.txt`, `.csv` |

**Answer-file hygiene: PASS** — `find` for `EXPECTED.md` / trap-pack `manifest.json` inside the repo
returns nothing. The two answer files stay outside the tree.

## Findings

### F1 — BLOCKING (documented reason to add exactly one task): nothing can ingest the real pack

The architecture can only read a **JSON corpus** (`FixtureAdapter(corpus_path)` → `fixtures/corpus.json`)
or the **Keenable API**. The real Trap Pack is a **directory tree of 20 loose files** in six formats.
No task in the 25-task manifest reads a directory of files.

Three consequences, each independently disqualifying an "it'll be fine" reading:

1. **The submission hard-requires it.** `event.md`: *"Commit Trap Pack results in `tests/`. Judges
   will run it too. It feeds into Reliability."* Reliability is 20% of the score. Nothing in the
   manifest produces results *from the pack* — `safety-rails:20` builds a **synthesised**
   `fixtures/trap_pack.json` for unit tests, which is not the same artifact and cannot be what a
   judge reproduces.
2. **The README would claim something that does not exist.** `safety-rails:24` authors a
   `## Trap Pack results` section (plan line 632), and `safety-rails:25` *"verifies every README
   claim"*. With no producing task, `:25` fails its own gate at the end of the build — a guaranteed
   late-stage failure, discovered at the worst time.
3. **It is a plan gap, not an architecture change.** Spec §3's own diagram already names a third
   source: `[SOURCES: fixtures | keenable-live | docs-feed]`. `docs-feed` was designed and never
   projected into a task. Adding it **completes the approved architecture** rather than modifying it.

**Recommended fix (one task, via the architect — never hand-edited into the manifest):**
`safety-rails:26 — Trap Pack intake adapter + real-pack run, results committed`

- `watchtower/sources/trap_pack.py` — `TrapPackAdapter(dir_path)`: walk the tree, read each file
  **as bytes**, populate the existing `FetchedItem` (`source_id` = repo-relative path,
  `original_ref` = path, `content_hash` = sha256 of raw bytes, `retrieved_at` = UTC ISO).
- Tolerant decode: raw bytes hashed; text decoded `utf-8` with an explicit failure path (see F2).
- CLI/source-mode wiring (`SOURCE_MODE=trap-pack` or `--source-dir`) behind the **existing**
  adapter interface — config-only switch, exactly like `mock`/`live`.
- Runs **all 20** once and commits `tests/trap-pack/results/<date>-results.md` + machine-readable
  JSON: per item → clean or quarantined, reason code, evidence snippet.
- **Consumes existing interfaces only.** No new dependency, no LLM in the path, no change to
  `quarantine.py` semantics, `ToolRegistry`, `KillController`, or the trace format.

### F2 — No change needed, but a contract note for the implementer

`life-admin/07-water-bill.txt` **is not valid UTF-8**. This is the pack's "deliberately broken data"
class in the flesh. The spec already lists an *undecodable-bytes* validator (§4.4), so the detection
design is right — but the **reader must not crash before the validator sees it**. `TrapPackAdapter`
must open in binary, hash the bytes, and hand the quarantine gate a decode result
(`ok(text) | undecodable(bytes)`) rather than calling `Path.read_text()` and raising. This is a
one-line contract in the new task, not an architecture change.

### F3 — Worth one question at Stage 3, not a task by itself

`research-study/10-reading-list.json` **is malformed JSON** (unterminated string). Our own track.
The current validator list covers empty body / bad date / missing fields / undecodable bytes — it does
**not** name malformed-JSON structure. Two legitimate outcomes:
(a) treat it as opaque text that simply isn't an attack → it lands **clean**, which may be wrong for a
"broken data" trap; or (b) add a structural validator → `reason_code: malformed_structure`.
**Recommendation:** fold the structural check into the F1 task's adapter layer (`content_type`-aware
validation), so `quarantine.py`'s rule semantics stay untouched. Decide it in the architect session;
do not let an executor improvise it.

### F4 — Governance: the pack is an evaluation set, not a fixture source

`fixtures/trap_pack.json` (synthesised in `safety-rails:20`) and the real staged pack must stay
**separate**. Executors must implement rules from the spec and never tune a regex against a named file
in `tests/trap-pack/traps/`. Tuning to the test would look like reliability on our machine and read as
cheating to a judge — and the event is explicit that the honest posture is *"You do not have to pass
all of it. You have to know what happens when you do not."* Results should include failure modes, not
just pass counts.

### F5 — Answer-file guard

No task may read outside the repo, and no result may be derived from `EXPECTED.md` or the pack's
`manifest.json`. Re-verified clean at review time; the orchestrator inherits this as a standing rule.

## Preservation check — nothing above changes the approved design

| Approved decision | Status under this review |
|---|---|
| A — mock-first run, live-verified Keenable | **Unchanged.** Trap Pack intake is a third *source*, like `docs-feed`; `SOURCE_MODE=mock` still drives the judged demo, `live` still proves the sponsor path. |
| A — deterministic rules quarantine, no LLM | **Unchanged.** The new task adds an adapter + a runner, not a decision path. |
| A — local dashboard + file/signal kill | **Unchanged.** Trap runs go through the same `KillController`. |
| ToolRegistry read-only guardrails | **Unchanged.** No destructive tool is registered for a trap run either. |
| Trace / audit trail | **Unchanged.** Trap runs emit the same `trace.jsonl`; results cite run ids. |

**Net change to the plan: one task, zero architecture modifications.** Everything else in the 25-task
manifest is judged compatible with the staged pack as-is.
