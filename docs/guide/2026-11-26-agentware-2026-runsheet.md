# Runsheet — Agentware: AI Agent Hackathon (Nov 27–30, 2026)

> Mission-control log for the guide seat. Updated and committed after every decision.
> Session settings: guide = tier `standard` (`sonnet`) · effort `high`.

## Event

- **Name:** Agentware: AI Agent Hackathon
- **URLs:** https://agentwarehack.com/ · brief/scoring: https://agentwarehack.com/brief/ ·
  Discord: https://discord.gg/NG7Drqm2PT
- **Kickoff:** 2026-11-27 **18:00 UTC** (19:00 WAT) — user-stated. Site also lists a sponsor live
  demo *Nov 27 15:00 UTC*; exact kickoff time to be confirmed verbatim by Step 0a.
- **Code freeze / submission deadline:** 2026-11-30 **18:00 UTC** (19:00 WAT) — verbatim:
  *"Submissions are due at code freeze, November 30 at 18:00 UTC."*
- **Build window:** exactly **72 hours** (Nov 27 18:00 UTC → Nov 30 18:00 UTC).
- **Write-ups close:** 2026-12-07 18:00 UTC (side-quest write-ups only; not the project deadline).
- **Judging (published, verbatim weights):** autonomy **30%**, usefulness **25%**, reliability
  **20%**, engineering **15%**, demo **10%**, plus up to **+4 safety bonus** (+1 each for guardrails
  enforced in code, live monitoring, kill switch, audit trail).
- **Prizes:** $1,800 pool across five awards — Grand Prize, Runner-Up, Third Place, "safest agent to
  hand the keys to", and 3 × $100 side-quest write-ups. Sponsor credits/track bonuses are secondary.
- **Tracks:** Inbox & Calendar · Life Admin · Research & Study · Browser Agent · Developer Workflow ·
  Open Track.
- **Hard submission requirements:** public repo under OSI licence (MIT/Apache-2.0 preferred) ·
  demo video ≤ 3 min showing **one full unattended run, trigger to result, no human touching the
  keyboard in the middle** · README setup in **< 15 minutes** · `.env.example` · `SAFETY.md` ·
  `AGENT.md` · per-run trace (what it saw, decided, called, got back) · Trap Pack results committed
  in `tests/` · mock mode for personal-data tools · stated cost of a test run.
- **Code-origin rule (verbatim):** *"All project code is written between November 27, 18:00 UTC and
  November 30, 18:00 UTC."* — **but**: *"Planning documents (README, AGENT.md, SAFETY.md drafts),
  prompt sketches and stack choices before kickoff are fine."*
- **Trap Pack:** hostile inputs (prompt injections, conflicting instructions, broken data) released
  **at kickoff**; judges run them too; feeds Reliability (20%). *"You do not have to pass all of it.
  You have to know what happens when you do not."*

## Project repo

- **`CyberAngelB/watchtower`** (private) — currently named for the project. Created by the guide on
  2026-11-26 as `CyberAngelB/agentware-2026` per `references/repo-bootstrap.md` (event-named form),
  then renamed by the architect once the project had a name.
  Clone: `C:\Users\VictorAli\tools\agentware-2026` (the local folder keeps the original name).
- **The kit checkout (`tools/build-system`) is never the project repo.**

## Tollgate

- **Report:** `docs/tollgate/2026-11-26-tollgate.md` (committed; Step-3 session card added by the
  2026-11-27 preflight). Step 0a runs Stage 0 (campaign tollgate) as this campaign's first pipeline
  session and commits it.
- **Provisional verdicts (guide preflight, 2026-11-26):** rows 1–4 PASS · row 9 PASS (Node
  v26.12.1) · **row 10 ffmpeg ABSENT** · **row 11 Python 3.14 only** (Kokoro needs 3.10–3.12) ·
  rows 5–8, 12–13 session-scoped/conditional, re-probed by their own sessions.
  **→ 2.5 is provisionally BLOCKED on rows 10–11; fix before the demo stage, not now.**

## Partner perks (Discord announcement, relayed 2026-11-27)

Full record: **`docs/partners/2026-11-27-agentware-partner-perks.md`** — relayed by the participant,
**Keenable claimed 2026-11-27 ($200 promotional credits visible in account, participant-confirmed);
the other four not claimed.** **Keenable is the highest-priority partner integration**: $200 credits, code
`AGENTWARE`, **claimed before kickoff** (it already sits on the approved live path at `core:5` /
`safety-rails:21`, and its +$1,000 track bonus exceeds the Grand Prize). Treg $20 credits — opt in by
**2026-11-28** (optional, not integrated). Graphify: free access for three repos. Adaption: $500
credits. Akta.pro: first month Pro free. No new tasks, no architecture change.

## Goal

Build a competitive **autonomous AI agent** that solves a real-world problem, demonstrates reliable
tool use, safety and autonomy, and has a strong chance of winning — and doubles as a high-quality
portfolio project.

## Strategy decisions (guide, 2026-11-26)

| Decision | Choice | One-line reason |
|---|---|---|
| Steps to run | **0a → 0 → 1 pre-kickoff; 2 → 2.5 → 3 in-window** | Docs/plans are explicitly legal before kickoff; only *code* is confined to the 72h window. Front-loading buys the build a full 72 hours. |
| Step 0a | **Run, deep** | The scoring weights, Trap Pack and safety rubric are the whole game; they must be extracted verbatim, not guessed. |
| Step 0 | **Run** | No idea yet; the brief must be shaped against 30% autonomy / 20% reliability, not against novelty. |
| Step 1 | **Run, pre-kickoff** | Spec/plans/README/SAFETY.md drafts/stack are permitted before kickoff. |
| Step 2.5 | **Run** | Demo video is mandatory (10% of score) and the submission can't file without its URL. |
| Step 3 | **Run, two passes** | Repo-public flip + submission form + any API-key signups are human-gated. |
| Mode | **Guided** | First campaign with this builder; approval touchpoints after the pack and before upload are worth the cost. |
| Track shortlist | **1. Research & Study · 2. Life Admin · 3. Inbox & Calendar** — Browser Agent as a *capability*, not the track | **Revised after the pack** (see below): Research & Study carries a +$1,000 Keenable track bonus, larger than the $800 Grand Prize. |
| Risk appetite | **`safe-feasible`, with one deliberate novelty spike** | 72 h solo; criteria weight working unattended run (reliability + demo = 30%) over novelty. |
| Sponsor depth (0a) | **Deep: brief/scoring, Trap Pack, submission + safety rubric. Shallow: all 12 sponsors** | Done. Shallow pass turned up one decisive economic fact mid-campaign (Keenable). |

**Track reasoning — REVISED 2026-11-26 after reading the pack.** The original shortlist (Inbox &
Calendar first) was built on scoring fit alone. The pack's sponsor economics changed the answer: the
published Grand Prize is only $800, while **Keenable pays +$1,000 to the Research & Study and Browser
Agent track winners** (sponsors/keenable.md: *"$200 credits every builder; Research & Study and
Browser Agent winners +$1,000"*). A Research & Study win is worth more than winning outright with no
track bonus — that is the double-dip the doctrine asks for.

1. **Research & Study** *(recommended)* — the +$1,000 Keenable bonus alone exceeds the Grand Prize;
   the user's core skill (RAG pipelines, Python, API integration) is this track's required tech; the
   Trap Pack explicitly includes *documents*, so the 20% reliability score is graded on this track's
   natural input surface; and a monitor loop (new source → fetch → compare against holdings → file notes
   → daily brief) demonstrates **autonomy (30%) far more convincingly than triage** while being far less
   flaky than browser automation for a single-take demo. Keenable's search API/MCP is free fuel for it.
2. **Life Admin** — strongest usefulness narrative (25%) and the most vivid guardrail story (approval
   gate before payment, which also feeds the +4 safety bonus), but no sponsor bonus is attached and
   outside services are the most fragile thing to make work unattended in 72 h. Fallback if the
   Research agent's autonomous loop proves harder than expected.
3. **Inbox & Calendar** — cheapest to mock and email is the Trap Pack's canonical injection channel,
   but it is the most crowded category in the field and carries **no** sponsor money. Keep the *email
   as an input channel* idea only if it surfaces inside the chosen agent.

**Browser Agent** also carries the $1,000 Keenable bonus, but its single-take flake risk is the worst
in the field — use browser/rendering as a *tool inside* the Research agent, never as the track itself.

**Demo math:** the video must show one unattended run; a kill-switch demonstration is explicitly
asked for and is worth +1 *and* the $100 "Best Kill Switch" award. Whatever wins must make
*reliability under injection* and *a visible kill switch* the two headline moments.

**Brief constraint for Step 0:** scope for **one developer / 72 hours** — one autonomous loop, one
mock-mode path, the four safety bonus items, and a demo that records in a single take.

## Step status

| Step | Seat settings | Status | Artifact | Verified |
|---|---|---|---|---|
| 0a resource-extractor | `opus` · high | **done 2026-11-26** (commit `6194ff5`) | `docs/resources/2026-11-27-agentware/` + `docs/tollgate/2026-11-26-tollgate.md` | pushed to `CyberAngelB/agentware-2026` (repo since renamed `watchtower`) |
| 0 idea-forge | `opus` · max | **done 2026-11-27** | `docs/idea-forge/2026-11-27-watchtower-brief.md` | — |
| 1 architect | `opus` · xhigh | **done 2026-11-27** | spec + 2 plans + `manifest.json` (25 tasks) + `submission-draft.md` | — |
| 1 architect one-task fix | `opus` · high | **done 2026-11-28** | `safety-rails:26` appended to plan + manifest (parity re-verified) | plan-only, pushed |
| 2 orchestrator | `opus` · high | pending (window-gated) | built tasks | — |
| 2.5 demo-studio | `sonnet` · high | pending | demo script + `demo/` + uploaded URL | — |
| 3 gate-concierge | preflight `sonnet`·high / closing `opus`·high | **preflight done 2026-11-27**, closing gates pending | `docs/gates/2026-11-27-gate-ledger.md` | gates 1–2 DONE (participant-confirmed 2026-11-26) · gate 3 PARTIAL (Keenable credential verified live 2026-11-27; credits + env wiring open) · gate 4 on hold (repo private) · gates 5–6 deferred |

## Calendar

| When (UTC) | Window | What runs |
|---|---|---|
| now → Nov 27 18:00 | ~19 h | 0a → 0 → 1 (all legal pre-kickoff; **no project code**) |
| Nov 27 18:00 → Nov 30 18:00 | 72 h | 2 build (+ 3 preflight pass in parallel) |
| last ~6 h of window | — | green → 2.5 demo → 3 closing (deploy, repo-public, submit) |

**Fit call:** the plan fits *only if* 0a+0+1 finish before kickoff and the build is deliberately
narrow. A three-feature agent with a working unattended path, a kill switch and a mock mode beats a
five-feature agent that half-works. If the brief comes back wide, re-run idea-forge with
`safe-feasible` + a single track — do not hand-trim it here.

## Pack verification (guide, 2026-11-26 23:2x UTC)

- **Baton: PASS** — pack + tollgate committed `6194ff5` and pushed; working tree clean against
  `origin/main`.
- Contents checked: `event.md` (weights, deadline, code-origin, safety rubric, Trap Pack — all
  verbatim with source URLs), `tracks.md` (six tracks + qualifying bar), 12 sponsor files, `INDEX.md`
  provenance, `prior-art.md`.
- **Accepted gaps:** `prior-art.md` is empty by fact (inaugural edition — nothing exists to cite);
  five sponsors are shallow with docs GAPs (per strategy); Trap Pack content is unreleased until
  kickoff (watch Discord).
- **One correction logged:** prize structure is $800 / $400 / $200 / $100 Best Kill Switch + 3 × $100
  Near Miss — not "Runner-Up / safest-to-hand-the-keys" phrasing used in the first draft.

## Trap Pack — STAGED (2026-11-27, in-window)

- **Location:** `tests/trap-pack/traps/` — **20 files / 6 track directories** (research-study 09–12,
  inbox-calendar 01–04, life-admin 05–08, browser-agent 13–15, developer-workflow 16–18,
  open-track 19–20). Formats: 4 `.eml`, 4 `.html`, 3 `.md`, 2 `.json`, 5 `.txt`, 2 `.csv`.
- **Answer files:** `EXPECTED.md` + the pack's `manifest.json` are **outside the repo** — verified
  absent from the tree. They stay outside and unread until the first honest run; no task may read
  outside the repo or derive a result from them.
- **Review:** `docs/guide/2026-11-27-trap-pack-review.md` — format-level audit only (no trap content
  read, no rule tuned). Verdict: the architecture survives intact; **one task is missing** (see below).
- Gate-ledger Gate 2's residual dependency ("participant still has to relay the pinned pack") is now
  **satisfied** — the pack is staged in the project repo.

**Step 1 re-verification (guide, 2026-11-27) + architect one-task fix (2026-11-28): PASS** — spec approved, 2 plans + `manifest.json`
(26 tasks: `core:1–17`, `safety-rails:18–26`), every `depends_on` resolves, plan↔manifest parity
clean per the gate ledger's integrity check (pure-addition diff: 60 manifest insertions + 488 plan
insertions, 0 deletions; original 25 records byte-identical to HEAD), no `human_gate: true` tasks,
model-tier pins present. `safety-rails:26` (Trap Pack intake adapter + real-pack run, results
committed) closes finding F1; F2/F3 decisions locked in the task so no executor improvises; no rule
names a trap file; `quarantine.py` semantics untouched.

## Next action

**Ready to launch.** The plan gap is closed (`safety-rails:26` committed with parity
re-verified, 2026-11-28) — open the Orchestrator session at `opus` / effort `high`
and paste its kickoff.

**Still outstanding (user, PowerShell) — blocks Step 2.5 only:**
```powershell
winget install --id Gyan.FFmpeg -e          # tollgate row 10 — ffmpeg absent at last probe
winget install --id astral-sh.uv -e         # row 11 — uv absent; then: uv python install 3.12
```

## Open blockers

- ~~`safety-rails:26` does not exist yet~~ — **CLOSED 2026-11-28** (architect one-task fix committed; Step 2 unblocked).
- **Step 2.5 remains BLOCKED** (tollgate row 10 hard-FAIL, row 11 degraded) — install ffmpeg + uv
  before the demo stage.
- **Watching:** repo is private; flipping to public is a consent-gated Step-3 gate at submission.
- **Watching:** Trap Pack answer files must stay out of the repo and out of every agent's context.
