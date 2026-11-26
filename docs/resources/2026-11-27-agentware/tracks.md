# tracks.md — all six tracks

Source: https://agentwarehack.com/ + https://agentwarehack.com/brief/ · fetched 2026-11-27.
Every track uses the same rubric (autonomy 30 / usefulness 25 / reliability 20 /
engineering 15 / demo 10 + safety). Minimum bar for all tracks: one full unattended run
(trigger → result) on video, runnable by a stranger in < 15 min, trace + SAFETY.md +
Trap Pack results.

## 1. Inbox & Calendar

Agent handles email and scheduling: sorting messages, drafting replies, following up,
booking meetings, daily summaries. Canonical example: read a meeting request → check
availability → reserve the time → reply → store the follow-up.
**Qualifying bar:** mock inbox is explicitly acceptable (sandbox/mock-mode rule); the Trap
Pack's canonical delivery channel is email, so reliability is literally scored on this
track's input surface. Differentiate on *doing* (reply, book, follow up), not triage.

## 2. Life Admin

Agent for recurring household tasks: bills, renewals, paperwork, trips, groceries.
Canonical example: renewal notice arrives → compare last year's terms → find a better plan
→ prepare the switch → **stop before any payment** (approval gate = guardrail story).
**Qualifying bar:** strongest usefulness narrative (25%); outside services are the most
fragile unattended — mock them.

## 3. Research & Study

Agent monitors chosen sources, manages a library of papers/notes, keeps deadlines
organized. Canonical example: detect a new paper → compare against holdings → file notes →
add to a reading brief.
**Qualifying bar:** Keenable sponsor overlap ($200 credits, +$1,000 for this track's winner).

## 4. Browser Agent

Agent uses websites like a person where no API exists: navigate pages, complete forms,
extract information, compare listings, pause for approval at critical points (e.g. checkout).
**Qualifying bar:** biggest autonomy optics (30%), highest flake risk for a single-take demo.
Campaign strategy: use as a *capability inside* the winning agent, not as the track.

## 5. Developer Workflow

Agent handles repetitive coding/shipping tasks: PR triage, diff review, test runs, failed
build diagnosis, risky-change comments, simple fixes.
**Qualifying bar:** onBuzz/Loxia overlap ($5,000 credits for this track's winners).

## 6. Open Track

Any domain not covered above; team defines its own trigger, task, and outcome — must still
complete the job autonomously and reliably under the same rubric and submission rules.
