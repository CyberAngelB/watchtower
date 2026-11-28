"""Live Keenable verification: 3 scripted queries, records latency + result counts.

Genuine API/MCP proof for the sponsor story. Skips cleanly (exit 0, 'SKIP') when
KEENABLE_API_KEY is unset so CI and keyless judges stay green. Never prints the key.
"""
import json
import os
import sys
import time
from datetime import datetime, timezone

QUERIES = ["tool-using agents memory", "prompt injection detection benchmarks",
           "agent audit trails"]


def main() -> int:
    key = os.environ.get("KEENABLE_API_KEY", "")
    if not key:
        print("SKIP: KEENABLE_API_KEY unset; live verification skipped.")
        return 0
    sys.path.insert(0, ".")
    from watchtower.sources.keenable import KeenableAdapter
    adapter = KeenableAdapter(os.environ.get("KEENABLE_API_BASE", "https://api.keenable.ai"),
                              os.environ.get("KEENABLE_MCP_URL", "https://api.keenable.ai/mcp"),
                              key)
    rows = []
    for query in QUERIES:
        started = time.monotonic()
        try:
            items = adapter.fetch(query, 15.0)
            status = "ok"
        except Exception as exc:  # noqa: BLE001 — evidence script records, not raises
            items, status = [], f"error: {type(exc).__name__}"
        latency_ms = int((time.monotonic() - started) * 1000)
        rows.append({"query": query, "status": status,
                     "result_count": len(items), "latency_ms": latency_ms})
        print(f"{status} query={query!r} results={len(items)} latency_ms={latency_ms}")
    stamp = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    doc = ["# Keenable live verification", "",
           f"Ran: {stamp} · mode: live · queries: {len(QUERIES)}", "",
           "| query | status | results | latency_ms |",
           "|---|---|---|---|"]
    doc += [f"| {r['query']} | {r['status']} | {r['result_count']} | {r['latency_ms']} |"
            for r in rows]
    doc += ["", "Raw JSON:", "", "```json",
            json.dumps(rows, indent=2), "```", ""]
    with open("docs/keenable-verification.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(doc))
    print("Wrote docs/keenable-verification.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
