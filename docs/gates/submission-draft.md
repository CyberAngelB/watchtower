# Submission draft — Watchtower (Agentware AI Hackathon, Nov 27–30, 2026)

Pre-filled from the brief + spec. Only `TBD-post-build:` fields resolve post-build
(demo-studio fills the video URL; the gate-concierge closing pass resolves the rest).

- **Project name:** Watchtower
- **One-liner (≤ 140 chars):** Autonomous research monitor that files dated briefs and visibly quarantines poisoned or broken inputs, mid-run.
- **Description:** Watchtower watches chosen sources (Keenable search + docs feed), compares
  new items against local SQLite holdings, and files a dated brief. Every fetched item passes
  a deterministic quarantine gate (instruction-override, conflicting-directive, and
  destructive-command rules plus malformed-data validators); hostile or broken items are caged
  with a reason code, evidence, timestamp, and source ID while the run continues. A live local
  dashboard shows step, tool calls, quarantine events, and kill status; `watchtower kill`
  stops everything mid-run (pending calls cancelled, no resume without a new run); every run
  emits a replayable JSONL audit trace.
- **Target track:** Research & Study (primary; Keenable track bonus eligible).
- **Bounties pursued:** Keenable Research & Study / Browser Agent winner bonus; Best Kill
  Switch ($100, safest agent to hand the keys to).
- **Tech stack:** Python ≥ 3.10 stdlib only, SQLite holdings, Keenable Search API + MCP
  `fetch_page_content` (live path), deterministic fixture corpus (judged path).
- **Team:** Victor (builder) + Claude Code.
- **Repo:** https://github.com/CyberAngelB/watchtower (private until submission flip)
- **Demo video URL:** TBD-post-build:demo-video-url (demo-studio resolves at Step 2.5)
- **Live/deployed link:** n/a (local-first CLI; dashboard is a local file) — no placeholder kept.
- **What was built during the event:** all product code Nov 27 18:00 UTC → Nov 30 18:00 UTC
  (code-origin rule); resource pack, brief, spec, and plans are pre-kickoff planning docs.
- **Setup:** clone → `cp .env.example .env` → `py -m watchtower.cli run` (< 15 min, README verified by rehearsal test).
- **Cost of a test run:** TBD-post-build:cost-line (mock run $0.00; live run cites
  docs/keenable-verification.md — cost task output).
- **Trap Pack results:** `tests/` (Trap Pack suite + hostile/malformed/clean fixtures committed).
