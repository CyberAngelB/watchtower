# Resource pack — Agentware: AI Agent Hackathon (Nov 27–30, 2026)

Committed 2026-11-27 by Step 0a (resource-extractor). Primary source for idea-forge,
which should read `event.md` → `tracks.md` → `sponsors/` → `prior-art.md` in that order.

| File | What |
|---|---|
| [event.md](event.md) | Deadlines, eligibility, submission rules, judging weights (verbatim), prizes, Trap Pack, safety bonus |
| [tracks.md](tracks.md) | All six tracks: what the agent should do, qualifying bar |
| [sponsors/](sponsors/) | 12 sponsors, shallow per strategy: offer, integration model, docs links |
| [prior-art.md](prior-art.md) | Prior winners/showcases — GAP (first edition, none published) |
| [INDEX.md](INDEX.md) | This file — provenance per source |

## Provenance

All fetches 2026-11-27, VS Code extension session on Windows 11, via WebFetch
(static pages — browser tools unavailable AND unneeded; see tollgate row 5/14 note).

| Source | URL | Tool | Class | Confidence / gaps |
|---|---|---|---|---|
| Event landing (tracks, prizes, sponsors, rules) | https://agentwarehack.com/ | WebFetch | primary (official) | High — full page rendered |
| Brief/scoring (weights, deadline, code-origin, safety, checklist) | https://agentwarehack.com/brief/ | WebFetch ×3 (verbatim prompts) | primary (official) | High — weights, deadline, prizes, safety items quoted verbatim |
| Keenable | https://keenable.ai/ | WebFetch | primary (sponsor) | High — API/MCP/SDK + docs link captured |
| PigeonRelay | https://pigeonrelay.ai/ | WebFetch | primary (sponsor) | Medium — MCP-only integration; no dev docs on site (GAP) |
| onBuzz/Loxia | https://onbuzz.loxia.ai/ | WebFetch | primary (sponsor) | Low — tagline only, no integration/docs (GAP) |
| Graphify repo | https://github.com/Graphify-Labs/graphify | WebFetch | primary (sponsor) | High — CLI usage + docs links captured |
| probe0 | https://probe0.xyz/ | WebFetch | primary (sponsor) | Medium — product + install captured; no docs URL; macOS-native fit unverified |
| Adaption | https://adaptionlabs.ai/ | WebFetch | primary (sponsor) | Low — product only, no integration/docs (GAP) |
| Treg | https://treg.io/ | WebFetch | primary (sponsor) | Medium — model/pricing/docs links captured; endpoint catalogue not extracted |
| Solari, akta.pro, Rack'Em, Cyberwave, Last Ten Minutes | via agentwarehack.com listing | — (shallow pass) | secondary | Low — offers captured; docs/integration NOT extracted (per strategy) |
| Prior winners/showcases | — | — | — | GAP — first edition, none published |

## Confidence headline

Rules/brief/track/prize facts are verbatim from the official site with source URLs and
fetch date. Sponsor depth is shallow per campaign strategy (money is in the five main
awards). Gaps are labeled, not filled — no criterion, address, prize, or competitor
was fabricated. Re-verify the Trap Pack + Discord pins at kickoff.
