# Gate ledger — Watchtower (Agentware: AI Agent Hackathon, Nov 27–30, 2026)

**Campaign:** Watchtower · **Project repo:** `CyberAngelB/watchtower` (private)
**Mode:** Guided (no autopilot campaign contract — consent-per-gate applies)
**Ledger opened:** 2026-11-27 · **Pass:** PREFLIGHT (session: `sonnet` / high — no `human_gate: true` manifest task to execute)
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
| 1 | **Event registration** — confirm the builder is registered via `https://tally.so/r/zEjvlg` (Agentware site names this as the registration form; no main submission portal is named anywhere in the pack) | A | preflight | `claude-in-chrome` (unavailable this session → user-run), else `WebFetch` to confirm status | None if browser granted; else user submits the form | Low — public registration form; no payment | **BLOCKED — user-run required (2026-11-27).** Form re-verified live via `WebFetch`: title "Registration \| Agentware", free entry, teams 1–4 (solo allowed). Fields: Name\*, Entity (affiliation), Country\*, Age\*, Email\*, Discord username, Telegram, referral source\*. Confirmation email carries the Discord link. **No submission and no confirmation of prior registration is possible from this session — the concierge cannot see the inbox or drive a browser.** |
| 2 | **Discord / Trap Pack watch** — join `discord.gg/NG7Drqm2PT`; read pinned Trap Pack release at kickoff | B | preflight | Granted browser session (unavailable); otherwise user reads pins | User pastes Trap Pack contents/pins (a code/channel the concierge cannot read) | Low — public info; affects fixture synthesis only | **BLOCKED — user-run required (2026-11-27).** `WebFetch` of `discord.gg/NG7Drqm2PT` → 301 → `discord.com/invite/NG7Drqm2PT`, which returns server name **"Hackathon Raptors"** — the invite resolves and is not obviously expired. Membership, channels and pins are unreadable without an authenticated session. Trap Pack releases at kickoff. |
| 3 | **Keenable API key + $200 credits** (implicit provider signup) — env var `KEENABLE_API_KEY` (consumed by `core:2` config, `core:5` adapter, `safety-rails:21` verification) | A | preflight | `claude-in-chrome` (signup, CAPTCHA, OTP) + granted email inbox — **both unavailable this session**; fallback user-run | None if browser + inbox granted (CAPTCHA/OTP handled inline); otherwise user completes signup and pastes the key | Low — sponsor-scoped credits; key stored as env var / `.env`, never committed | **pending** — optional (build + judged demo need no key; `safety-rails:21` SKIPs cleanly). Without it the Keenable "genuine integration" evidence is a SKIP, weakening the track-bonus story |

### Closing pass

| # | Gate | Tier | Pass | Tool plan | Human moment | Risk note | Status |
|---|---|---|---|---|---|---|---|
| 4 | **Repo-public flip** — `gh repo edit CyberAngelB/watchtower --visibility public` | A | closing | `Bash` / `gh` (identity re-read via `gh auth status` first) | None (gate-level consent is the moment) | Medium — irreversible exposure; must follow a final secret scan (`.env`, no keys in tree) | **held by operator directive 2026-11-27: repository stays private.** **Precondition still FAILING: no OSI licence file** (repo `licenseInfo: null`, no `LICENSE` file, no manifest task creates one) — add MIT `LICENSE` before the flip is ever run |
| 5 | **Submission form fill** — paste the completed `docs/gates/submission-draft.md` into the event form; resolve `TBD-post-build:` fields (cost line, repo URL) | A | closing | Platform unknown → `claude-in-chrome` when identified (unavailable this session → user-run); `Bash`/`Edit` to resolve draft TBDs | None for filling; platform must be identified (portal gap — confirm at kickoff via site/Discord) | Low — draft is pre-filled; no secrets | **blocked on dependencies** — (a) demo video URL from demo-studio (Step 2.5), (b) submission platform identification, (c) repo flipped public |
| 6 | **Final Submit** — press submit on the event form | A (own consent; C if the user prefers to press it) | closing | `claude-in-chrome` (or user) | Explicit separate go; user may press it themselves | Medium — irreversible submission record | **pending** — never bundled with Gate 5 |

**Recommended order:** Gate 1 → Gate 2 (now, pre-kickoff) → Gate 3 (now, optional) → *[build]* → Gate 4 (after final secret scan) → Gate 5 → Gate 6.

---

## Preflight findings

### Hard blockers

1. **Tollgate row 5 FAIL — no browser MCP in this session.** Any Tier-A browser gate (1, 3, 5) cannot be executed by the concierge here. Remediation: connect the Chrome extension / `claude-in-chrome` in the session that will execute gates, or accept user-run gates (Tier B/C form). The ledger itself is unaffected. **Confirmed again 2026-11-27 on gates 1–2:** both targets were reached with `WebFetch` (form fields and server name verified), but neither gate can be *completed* — no browser to submit the Tally form, no authenticated session to read Discord channels. Both are recorded BLOCKED with user-run steps, not as passes.
2. ~~**Core plan Task 15 Python syntax error**~~ — **RESOLVED 2026-11-27.** The duplicated `if cfg.source_mode == "live":` (Task 15, Step 3 block) was removed from `docs/superpowers/plans/2026-11-27-watchtower-core.md`; `compile()` on every ```python block in both plans now passes with no defects, and plan↔manifest parity still holds byte-for-byte for all 25 tasks with every `depends_on` resolving. No dependency was affected: `core:15`'s dependents (`core:16`, `core:17`, `safety-rails:19`, `safety-rails:25`) are unchanged because only the body of `cmd_run` was corrected — no task id, file list, commit marker, effort, or gate moved. Documentation-only change, no product code.
3. **No OSI licence file.** Event hard requirement: public repo under an OSI-approved licence (MIT/Apache-2.0 preferred). Repo reports `licenseInfo: null`; no `LICENSE` file exists and no manifest task creates one (`safety-rails:24` only adds a "## License" README heading). Remediation: add `LICENSE` (MIT) pre-kickoff — it is a legal/document artifact, not product code.

### Degraded conditions (documented fallbacks)

4. **Cross-session env store not probed** (operator constraint per this run's instructions). Fallback in force: repo-root `.env` (already git-ignored) as the secret store; ledger records the env-var name only.
5. **Email inbox unreachable** (row 7) — only affects Gate 3's OTP; user-run fallback.
6. **Submission platform unidentified** — the pack and event page name a registration form (Tally) and a Discord, but no main-submission portal. Gate 5's tool plan is provisional until confirmed at kickoff.
7. **Keenable key absent** (`KEENABLE_API_KEY` unset) — optional; Task 21 degrades to `SKIP` with no live evidence.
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
