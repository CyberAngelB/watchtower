# AGENT.md — Watchtower

Tools used: Python 3.10+ stdlib only (`sqlite3`, `urllib`, `unittest`). No frameworks,
no LLM calls anywhere in the agent path. Adapters: `FixtureAdapter`
(deterministic judged run) and `KeenableAdapter` (Search API + MCP
`fetch_page_content`, verified by `scripts/verify_keenable.py`). Models used: none —
detection is deterministic rules in `watchtower/quarantine.py` (No LLM in the
quarantine path by design). Safety surfaces: `ToolRegistry` read-only allowlist,
`KillController`, JSONL trace, `status.json` + read-only dashboard. Run:
`py -m watchtower.cli run`; stop: `py -m watchtower.cli kill`; inspect:
`py -m watchtower.cli status`.
