"""Cost of a test run. Mock runs cost $0 by construction (no network, no tokens,
no LLM anywhere). Live runs report the counted Keenable calls; per-call pricing
follows the builder's Keenable plan, so the report cites calls + latency, not a
fabricated dollar figure."""
from __future__ import annotations

from dataclasses import dataclass

from watchtower.config import Config


@dataclass(frozen=True)
class CostReport:
    total_usd: float
    live_calls: int
    line: str


def estimate_cost(config: Config, items: int, live_calls: int = 0) -> CostReport:
    if config.source_mode == "mock":
        return CostReport(
            total_usd=0.0, live_calls=0,
            line=f"mock run: {items} items, 0 network calls, $0.00 (deterministic fixtures)")
    return CostReport(
        total_usd=0.0, live_calls=live_calls,
        line=f"live run: {items} items, {live_calls} Keenable calls "
        f"(see docs/keenable-verification.md for latency evidence; "
        f"dollar cost per your Keenable plan)")
