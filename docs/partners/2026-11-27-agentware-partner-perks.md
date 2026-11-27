# Agentware partner perks — Discord announcement (relayed 2026-11-27)

> **Provenance:** relayed by the participant (repo owner) from the official Hackathon Raptors
> Discord announcement on 2026-11-27. The concierge holds no authenticated Discord session, so none
> of this is independently verified here; the Keenable credit line is corroborated by the resource
> pack (`docs/resources/2026-11-27-agentware/sponsors/keenable.md` — *"$200 credits every builder"*).
> **One claim has been made:** Keenable `AGENTWARE` — see the table. The other four remain `not
> claimed`. Nothing anywhere is recorded as spent or redeemed through usage.

## Perks and deadlines

| Partner | Perk (as announced) | Deadline / window | Redemption status |
|---|---|---|---|
| **Keenable** | **$200 credits** — promotional code **`AGENTWARE`** | **claim before kickoff** (2026-11-27 18:00 UTC) | **Claimed — $200 promotional credits visible in account, participant-confirmed, 27 November 2026.** Recorded on the participant's attestation (the account balance is visible only to them); the credits are **not** marked spent or redeemed through usage. **Separate from Gate 3:** the credential verification (`initialize`, `tools/list`, live `search_web_pages` — see `docs/gates/2026-11-27-gate-ledger.md`) is API evidence and says nothing about the balance |
| **Treg** | **$20 credits** — opt-in | **2026-11-28** (date as announced; no time stated) | `not claimed` |
| **Graphify** | **Free access for three repositories** | none stated in the announcement | `not claimed` |
| **Adaption** | **$500 credits** | none stated in the announcement | `not claimed` |
| **Akta.pro** | **First month of Pro free** | none stated in the announcement | `not claimed` |

Deadlines are recorded verbatim from the announcement. Where it gave no time, none is invented here;
confirm in Discord if a cut-off time matters.

## Priority decision — Keenable first

**Keenable is the highest-priority partner integration for Watchtower.** Reasons, already established
before this announcement:

- Research & Study is the primary track, and Keenable pays **+$1,000** to the Research & Study and
  Browser Agent winners — larger than the $800 Grand Prize (runsheet, sponsor economics).
- The approved architecture already consumes Keenable as its live source path: `core:2` (config —
  `KEENABLE_API_KEY`), `core:5` (adapter), `safety-rails:21` (live verification). The $200 credits
  (code `AGENTWARE`) make that path demonstrable instead of a `SKIP`.

**Scope note:** this is a prioritisation record, not a work order. It adds **no product tasks** and
changes **nothing** in the approved spec or plans — the Keenable surface is already in the manifest.

The other four perks are recorded for completeness only. None is integrated; **Treg** appears in the
brief as an optional cost-ledger and stays optional; Graphify, Adaption and Akta.pro are outside the
approved architecture and are not being adopted.

## Gate linkage

- Claiming the Keenable credits and configuring credentials is **Gate 3** in
  `docs/gates/2026-11-27-gate-ledger.md` — now **PARTIAL**: the credential is configured in the workspace
  MCP server and was verified live on 2026-11-27 (`initialize`, `tools/list`, and a real
  `search_web_pages` call all succeeded). Still open: the credit grant itself (participant-run billing
  claim, not visible to any API probe) and wiring the value to `KEENABLE_API_KEY` for the build.
  Nothing is recorded as redeemed in advance.
- The Treg opt-in (2026-11-28) falls inside the build window; it is not a gate and blocks nothing.
