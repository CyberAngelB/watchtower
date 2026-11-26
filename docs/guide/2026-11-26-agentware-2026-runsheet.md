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

- **`CyberAngelB/agentware-2026`** (private) — created by the guide on 2026-11-26 per
  `references/repo-bootstrap.md` (event-named form). Clone: `C:\Users\VictorAli\tools\agentware-2026`.
- Renamed by idea-forge (Step 4) or the architect (Stage 1) once the project has a name.
- **The kit checkout (`tools/build-system`) is never the project repo.**

## Tollgate

- **Report:** `docs/tollgate/<date>-tollgate.md` — **not yet created.** Step 0a runs Stage 0
  (campaign tollgate) as this campaign's first pipeline session and commits it.
- **Provisional verdicts (guide preflight, 2026-11-26):** rows 1–4 PASS · row 9 PASS (Node
  v26.12.1) · **row 10 ffmpeg ABSENT** · **row 11 Python 3.14 only** (Kokoro needs 3.10–3.12) ·
  rows 5–8, 12–13 session-scoped/conditional, re-probed by their own sessions.
  **→ 2.5 is provisionally BLOCKED on rows 10–11; fix before the demo stage, not now.**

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
| Track shortlist | **1. Inbox & Calendar · 2. Life Admin · 3. (Browser Agent as a *capability*, not a track)** | See below. |
| Risk appetite | **`safe-feasible`, with one deliberate novelty spike** | 72 h solo; criteria weight working unattended run (reliability + demo = 30%) over novelty. |
| Sponsor depth (0a) | **Deep: brief/scoring, Trap Pack, submission + safety rubric. Shallow: all 12 sponsors** | The money is in the five main awards; sponsor credits are a tiebreaker, not the target. |

**Track reasoning** (from the brief's track descriptions):

1. **Inbox & Calendar** — the Trap Pack's canonical delivery channel is *email*, so the 20%
   reliability criterion is literally scored on this track's natural input surface; a mock inbox gives
   a cheap, safe, fully unattended run; the user's API-integration/n8n skills map directly. Crowded —
   differentiate on safety depth and on *doing* (reply, book, follow up), not on triage.
2. **Life Admin** — strongest usefulness narrative (25%) and the best guardrail story (approval gate
   before payment), but outside services are the most fragile unattended in 72 h.
3. **Browser Agent** — biggest autonomy optics (30%), highest flake risk for a single-take demo.
   Better as a tool *inside* the winning agent than as the track itself.

**Demo math:** the video must show one unattended run; a kill-switch demonstration is explicitly
asked for and worth +1. Whatever wins must make *reliability under injection* and *a visible kill
switch* the two headline moments.

## Step status

| Step | Seat settings | Status | Artifact | Verified |
|---|---|---|---|---|
| 0a resource-extractor | `opus` · high | **done 2026-11-26** (commit `6194ff5`) | `docs/resources/2026-11-27-agentware/` + `docs/tollgate/2026-11-26-tollgate.md` | pushed to `CyberAngelB/agentware-2026` |
| 0 idea-forge | `opus` · max | pending | `docs/idea-forge/*-brief.md` | — |
| 1 architect | `opus` · xhigh | pending | spec + plans + `manifest.json` + `submission-draft.md` | — |
| 2 orchestrator | `opus` · high | pending (window-gated) | built tasks | — |
| 2.5 demo-studio | `sonnet` · high | pending | demo script + `demo/` + uploaded URL | — |
| 3 gate-concierge | preflight `sonnet`·high / closing `opus`·high | pending | `docs/gates/*-gate-ledger.md` | — |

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

## Next action

**User:** set the 0a session (model `opus`, effort `high`), connect the Chrome extension if available,
paste the extractor kickoff.

**Parallel, pre-kickoff fixes (user, PowerShell):**
```powershell
winget install --id Gyan.FFmpeg -e          # tollgate row 10 — ffmpeg absent
winget install --id astral-sh.uv -e         # then: uv python install 3.12   (row 11 — Kokoro)
```

## Open blockers

- None blocking Step 0a.
- **Watching:** row 5 (Chrome MCP) is unproven in this VS Code extension session — if absent, 0a falls
  back to WebFetch (the portal renders statically; verified 2026-11-26).
- **Watching:** rows 10–11 will BLOCK Step 2.5 unless ffmpeg + Python 3.12 are installed before the
  demo stage.
- **Watching:** repo is private; flipping to public is a consent-gated Step-3 gate at submission.
