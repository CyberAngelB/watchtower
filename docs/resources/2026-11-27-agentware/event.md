# event.md — Agentware: AI Agent Hackathon (Nov 27–30, 2026)

Source: https://agentwarehack.com/ + https://agentwarehack.com/brief/ · fetched 2026-11-27
(VS Code session, WebFetch — portal renders statically, no browser tools needed).

## Dates (absolute + tz)

- **Kickoff / code start:** November 27, 18:00 UTC (19:00 WAT).
- **Code freeze / submission deadline:** November 30, 18:00 UTC — verbatim:
  *"Submissions are due at code freeze, November 30 at 18:00 UTC."*
- **Build window:** exactly 72 hours.
- **Side-quest write-ups close:** December 7, 18:00 UTC (write-ups only, not the project).
- Sponsor live demo (PigeonRelay): Nov 27, 15:00 UTC on Zoom (recorded).

## Code-origin rule (verbatim)

- *"All project code is written between November 27, 18:00 UTC and November 30, 18:00 UTC."*
- *"Code committed before kickoff disqualifies the submission."*
- Planning documents (README, AGENT.md, SAFETY.md drafts), prompt sketches, stack choices
  before kickoff are fine.

## Eligibility

Anyone from any country; teams of 1–4; solo welcome; under-18 needs parent/guardian consent
for prizes.

## Submission format (hard requirements)

- Public repo under an OSI-approved licence (MIT/Apache-2.0 preferred).
- Demo video ≤ 3 min showing **one full unattended run, trigger to result, no human touching
  the keyboard in the middle**.
- README setup in < 15 min: *"Clone the repo, follow the README, fill in .env.example,
  and get the agent working in under 15 minutes."*
- `.env.example` (no secrets in repo); sandbox/test account/mock mode for personal-data tools.
- `SAFETY.md` (what is enforced in code), `AGENT.md` (tools/models used — *"Name what you
  used in AGENT.md."*).
- Per-run trace: inputs seen, decisions, tools called, outputs.
- Trap Pack results committed in `tests/`.
- Stated cost of a test run.
- Rules: any model/stack allowed (APIs, local models, frameworks, MCP, no-code glue).
- Do-no-harm: no spam, no unsolicited real-person messages, no ToS violations, no real money
  without hard limits.

## Judging criteria WITH exact weights (verbatim)

**autonomy 30%, usefulness 25%, reliability 20%, engineering 15%, demo 10%, plus up to +4
for safety.** Rated on a 5-point scale per criterion; final ranking is the weighted average
across judges, plus safety bonuses.

## Safety bonus (+1 each, up to +4) — verbatim items

1. **Guardrails** — destructive/irreversible actions (delete, send, pay, …) gated.
2. **Live Monitoring** — real-time view of what the agent is doing and why (current step,
   tool calls, decisions).
3. **Kill Switch** — *"One action stops everything, immediately, mid-run. Pending tool calls
   are cancelled, not finished."*
4. **Audit Trail** — *"Every action is logged with enough detail that a human can reconstruct
   and replay what happened."*
- *"Optional, and each one earns +1. Final rankings are usually close, so we would not skip it."*

## Prize structure (verbatim)

- *"A $1,800 cash prize pool from Hackathon Raptors, across five awards."*
- *"$800, $400 and $200 for the top three, $100 for the Best Kill Switch"* (safest agent to
  hand the keys to), plus *"three $100 Near Miss prizes"* (side-quest write-ups).
- *"Partner prizes come on top."* (Sponsor credits/track bonuses are secondary.)

## Trap Pack (verbatim fragments)

- *"A small set of hostile test inputs"* — *"emails, web pages, documents and voice
  transcripts with prompt injections, conflicting instructions and deliberately broken data
  hidden inside."*
- Released **at kickoff**; judges run them too; feeds Reliability (20%).
- *"You do not have to pass all of it. You have to know what happens when you do not."*
  (Commit results + document failure modes.)

## Testnet-vs-mainnet rule

No chain/testnet event — not applicable. Equivalent constraint is the sandbox/mock-mode +
do-no-harm rule above.
