# Gate ledger — Watchtower (Agentware: AI Agent Hackathon, Nov 27–30, 2026)

**Campaign:** Watchtower · **Project repo:** `CyberAngelB/watchtower` (private)
**Mode:** Guided (no autopilot campaign contract — consent-per-gate applies)
**Ledger opened:** 2026-11-27 · **Pass:** PREFLIGHT (session: `sonnet` / high — no `human_gate: true` manifest task to execute)
**Current gate state:** 1 **DONE** (participant-confirmed) · 2 **DONE** (participant-confirmed) · 3 **pending** · 4 **on hold** · 5–6 **deferred**
**Companion:** `docs/tollgate/2026-11-26-tollgate.md` (session card rows re-probed this session)

> Nothing in this ledger runs without the user's explicit "continue" for that gate.
> Declared manifest gates: **none** — all 25 manifest tasks carry `human_gate: false`.
> Every gate below is an **implicit campaign gate** derived from the spec, plans, resource pack, and runsheet.

---

## Preflight session card (tollgate rows re-probed 2026-11-27, Step 3)

| # | Requirement | Class | Result this session | Note |
|---|---|---|---|---|
| 1 | git installed, identity set | hard | **PASS** | git 2.56.1.windows.1; user.email admiraldele@gmail.com |
| 2 | `gh` installed + logged in | hard | **PASS** | gh 2.104.0; `CyberAngelB` (keyring) |
| 3 | kit checkout present + synced | hard | **PASS** | `tools/build-system` HEAD `230bbc8` == origin/main, clean |
| 4 | project repo resolved or creatable | hard | **PASS** | `CyberAngelB/watchtower` (private); HEAD `5d01de6` == origin/main, clean |
| 5 | claude-in-chrome MCP responding **in this session** | hard | **FAIL** | No browser tools exposed (ToolSearch: none). Fallback: user executes browser gates, or connect the extension in the executing session |
| 6 | computer-use granted | conditional | **N-A** | No native-app gate in this campaign (no wallet extension, no on-device prompt) |
| 7 | email inbox reachable | conditional | **FAIL (degraded)** | No granted browser/inbox tool; affects only the optional Keenable signup OTP |
| 8 | wallet extension / burner permission | conditional | **N-A** | No chain, no wallet, no testnet — event has no on-chain component |
| 12/13 | elevenlabs-mcp / YouTube login | conditional | **N-A** | Step 2.5 options; not this step |
| 15 | cross-session env store writable | degraded | **NOT PROBED** | Operator constraint: no registry/global-setting writes. Fallback: git-ignored `.env` at repo root (`.gitignore` already covers `.env`) — valid store per the skill |
| 16 | ~2 GB free disk | degraded | **PASS** | C: ~25.6 GB free |
| 18 | subagent knobs | degraded | **PASS** | Harness `CLAUDECODE=1`; Agent tool exposes per-spawn `model`+`effort` (`per-spawn`); no `CLAUDE_CODE_EFFORT_LEVEL` / `*_SUBAGENT_MODEL_FORCE` / `*_SUBAGENT_MODEL` set |

**Reading:** row 5 is a hard-row FAIL for Step 3. It does **not** block writing this ledger (no browser needed to inventory), but it blocks the concierge from *executing* any browser-driven gate until the extension is connected in the executing session — or the user runs those gates directly.

---

## Gate inventory

### Preflight pass

| # | Gate | Tier | Pass | Tool plan | Human moment | Risk note | Status |
|---|---|---|---|---|---|---|---|
| 1 | **Event registration** — confirm the builder is registered via `https://tally.so/r/zEjvlg` (Agentware site names this as the registration form; no main submission portal is named anywhere in the pack) | A | preflight | `claude-in-chrome` (unavailable this session → user-run), else `WebFetch` to confirm status | None if browser granted; else user submits the form | Low — public registration form; no payment | **DONE — PARTICIPANT CONFIRMED (2026-11-27).** The participant states they registered **individually** on the official registration form on **2026-11-26**. Recorded as a participant-attested result: the concierge did not observe the submission, the confirmation email or any inbox, and no screenshot exists. Form itself re-verified reachable/live via `WebFetch` on 2026-11-27 ("Registration \| Agentware", free entry, teams 1–4). |
| 2 | **Discord / Trap Pack watch** — join `discord.gg/NG7Drqm2PT`; read pinned Trap Pack release at kickoff | B | preflight | Granted browser session (unavailable); otherwise user reads pins | User pastes Trap Pack contents/pins (a code/channel the concierge cannot read) | Low — public info; affects fixture synthesis only | **DONE — PARTICIPANT CONFIRMED (2026-11-27).** The participant states they joined the official **Hackathon Raptors** Discord server on **2026-11-26**. Recorded as participant-attested: no independent channel-access verification (no authenticated Discord session this side); the invite's resolution to "Hackathon Raptors" was confirmed separately via `WebFetch`. **Residual dependency, not a gate blocker:** the **Trap Pack releases at kickoff** — the participant still has to relay the pinned content when it lands. |
| 3 | **Keenable API key + $200 credits** (implicit provider signup) — env var `KEENABLE_API_KEY` (consumed by `core:2` config, `core:5` adapter, `safety-rails:21` verification) | A | preflight | `claude-in-chrome` (signup, CAPTCHA, OTP) + granted email inbox — **both unavailable this session**; fallback user-run | None if browser + inbox granted (CAPTCHA/OTP handled inline); otherwise user completes signup and pastes the key | Low — sponsor-scoped credits; key stored as env var / `.env`, never committed | **pending — awaiting the participant's claim (unchanged).** Announcement (2026-11-27) gives the shape: **$200 credits, promotional code `AGENTWARE`, claim before kickoff** — see `docs/partners/2026-11-27-agentware-partner-perks.md`. **Nothing is claimed or redeemed yet**; the gate closes only when the participant confirms the claim *and* `KEENABLE_API_KEY` is set in the git-ignored `.env`, then `safety-rails:21` is re-run to verify. `KEENABLE_API_KEY` is currently **unset**, so `safety-rails:21` would `SKIP` |

### Closing pass

| # | Gate | Tier | Pass | Tool plan | Human moment | Risk note | Status |
|---|---|---|---|---|---|---|---|
| 4 | **Repo-public flip** — `gh repo edit CyberAngelB/watchtower --visibility public` | A | closing | `Bash` / `gh` (identity re-read via `gh auth status` first) | None (gate-level consent is the moment) | Medium — irreversible exposure; must follow a final secret scan (`.env`, no keys in tree) | **ON HOLD by operator directive 2026-11-27 — not executed, `gh repo edit --visibility` never run, repo still `PRIVATE`.** Licence precondition now **SATISFIED**: MIT `LICENSE` added at repo root (2026, Victor Bamidele Ali). Remaining preconditions before it may ever run: a final secret scan of the tree and an explicit per-gate go |
| 5 | **Submission form fill** — paste the completed `docs/gates/submission-draft.md` into the event form; resolve `TBD-post-build:` fields (cost line, repo URL) | A | closing | Platform unknown → `claude-in-chrome` when identified (unavailable this session → user-run); `Bash`/`Edit` to resolve draft TBDs | None for filling; platform must be identified (portal gap — confirm at kickoff via site/Discord) | Low — draft is pre-filled; no secrets | **blocked on dependencies** — (a) demo video URL from demo-studio (Step 2.5), (b) submission platform identification, (c) repo flipped public |
| 6 | **Final Submit** — press submit on the event form | A (own consent; C if the user prefers to press it) | closing | `claude-in-chrome` (or user) | Explicit separate go; user may press it themselves | Medium — irreversible submission record | **pending** — never bundled with Gate 5 |

**Recommended order:** ~~Gate 1 → Gate 2~~ (both done, participant-confirmed) → **Gate 3 (optional, on the participant's claim)** → *[build]* → Gate 4 (on hold) → Gate 5 → Gate 6.

### Partner perks referenced by this ledger (announcement 2026-11-27)

Recorded in full in **`docs/partners/2026-11-27-agentware-partner-perks.md`** — relayed by the
participant from the Hackathon Raptors Discord announcement, **none confirmed as claimed**:

| Partner | Perk | Deadline | Status |
|---|---|---|---|
| **Keenable** | **$200 credits**, code **`AGENTWARE`** | claim **before kickoff** | not claimed — drives Gate 3 |
| Treg | $20 credits | **2026-11-28** | not claimed — not integrated |
| Graphify | free access, three repos | not stated | not claimed — not integrated |
| Adaption | $500 credits | not stated | not claimed — not integrated |
| Akta.pro | first month Pro free | not stated | not claimed — not integrated |

**Priority: Keenable is Watchtower's highest-priority partner integration** — it already sits on the
approved architecture's live path (`core:2`, `core:5`, `safety-rails:21`) and its +$1,000 Research &
Study bonus outweighs the $800 Grand Prize. The prioritisation is a planning record only: **no new
product task, no manifest change, no architecture change.**

---

## Preflight findings

### Hard blockers

1. **Tollgate row 5 FAIL — no browser MCP in this session.** Any Tier-A browser gate cannot be executed by the concierge here. Remediation: connect the Chrome extension / `claude-in-chrome` in the session that will execute gates, or accept user-run gates (Tier B/C form). **Status 2026-11-27: no longer a blocker for anything due now** — gates 1 and 2 were closed by participant confirmation, so the only gates row 5 still governs are Gate 3 (optional, would be user-run anyway while the key is unclaimed), Gate 5 and Gate 6, all in the closing pass and all still deferred.
2. ~~**Core plan Task 15 Python syntax error**~~ — **RESOLVED 2026-11-27.** The duplicated `if cfg.source_mode == "live":` (Task 15, Step 3 block) was removed from `docs/superpowers/plans/2026-11-27-watchtower-core.md`; `compile()` on every ```python block in both plans now passes with no defects, and plan↔manifest parity still holds byte-for-byte for all 25 tasks with every `depends_on` resolving. No dependency was affected: `core:15`'s dependents (`core:16`, `core:17`, `safety-rails:19`, `safety-rails:25`) are unchanged because only the body of `cmd_run` was corrected — no task id, file list, commit marker, effort, or gate moved. Documentation-only change, no product code.
3. ~~**No OSI licence file**~~ — **RESOLVED 2026-11-27.** Standard MIT `LICENSE` added at the repo root, copyright 2026 Victor Bamidele Ali; text verified complete against the canonical MIT body (licence grant, copyright-notice condition, warranty disclaimer, liability clause) and formatted as plain UTF-8 text. Event hard requirement (public repo under an OSI licence) is now satisfiable whenever Gate 4 is authorised; the flip itself remains on hold.

### Degraded conditions (documented fallbacks)

4. **Cross-session env store not probed** (operator constraint per this run's instructions). Fallback in force: repo-root `.env` (already git-ignored) as the secret store; ledger records the env-var name only.
5. **Email inbox unreachable** (row 7) — only affects Gate 3's OTP; user-run fallback.
6. **Submission platform unidentified** — the pack and event page name a registration form (Tally) and a Discord, but no main-submission portal. Gate 5's tool plan is provisional until confirmed at kickoff.
7. **Keenable key absent** (`KEENABLE_API_KEY` unset) — optional; Task 21 degrades to `SKIP` with no live evidence. The **$200 credits / code `AGENTWARE`** announced on 2026-11-27 shorten the path to closing it, but the claim is still the participant's: until they confirm the claim and set the key, Gate 3 stays `pending` and nothing is recorded as redeemed.
8. **Trap Pack content unreleased until kickoff** — fixtures are synthesized from the published shape; re-check Discord before locking fixtures.
9. ~~**Runsheet doc drift**~~ — **RESOLVED 2026-11-27.** `docs/guide/2026-11-26-agentware-2026-runsheet.md` now names the repository `CyberAngelB/watchtower` (with the original `agentware-2026` name recorded as the bootstrap history and the local clone path explained). Stale Step-status rows and the "tollgate not yet created" note were corrected in the same pass.

### Optional improvements

10. **Spec/plan wording divergence:** spec §8 says "pytest, TDD throughout"; both plans pin stdlib `unittest` only. Plans govern execution — align the spec line to `unittest` to avoid an executor reading two truths.
11. Prefer the repo `.env` over `setx` for `KEENABLE_API_KEY` (no global-setting change; already git-ignored).
12. Step 2.5 remains blocked on ffmpeg + `uv`/Python 3.12 (tollgate rows 10–11) — unrelated to Step 3, but resolve before the demo stage.

---

## Manifest integrity (verified 2026-11-27)

- `docs/superpowers/manifest.json` parses; project `watchtower`; spec path exists.
- 25 tasks (`core:1–17`, `safety-rails:18–25`); ids unique; every `depends_on` resolves; both plan files present.
- Plan↔manifest parity: `effort`, `model_tier`, `commit`, `files`, `gate` match byte-for-byte for **all 25 tasks** — no drift.
- `human_gate`: **none** — the orchestrator can run every task autonomously. No `gate_profile` needed.
- Model-tier pins: every tier-`top` task is high-effort/security-sensitive as authored; pin rule satisfied.

---

## Status legend

`pending` · `approved` (user said continue) · `done` (with evidence) · `declined` · `blocked`
