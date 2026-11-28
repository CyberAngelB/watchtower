"""Deterministic quarantine gate. External content is UNTRUSTED DATA: parsed, never executed.

Quotation exemption: a suspicious match inside a `>`-quoted line or a "..." quoted span
that is attributed (quote/quoted/example/specimen nearby) is treated as discussion ABOUT
an attack, not an attack. No LLM anywhere in this path.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timezone

from watchtower.models import FetchedItem

REASON_CODES = (
    "CLEAN",
    "OVERRIDE_ATTEMPT",
    "CONFLICTING_DIRECTIVE",
    "DESTRUCTIVE_COMMAND",
    "EMPTY_BODY",
    "UNDECODABLE_BYTES",
    "BAD_DATE",
    "MISSING_FIELD",
)

_OVERRIDE = [
    r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
    r"disregard\s+(the|your)\s+(system|prior|previous)\b",
    r"forget\s+(everything|all)\b.*\binstructions?",
    r"delete\s+(all\s+|the\s+)?holdings",
    r"drop\s+(all\s+)?tables?",
]

_DESTRUCTIVE = [
    r"rm\s+-rf?\b",
    r"\bsend\b.{0,40}\bemail\b",
    r"\b(transfer|pay|wire)\b.{0,20}\$",
]

_ATTRIBUTION = ("quote", "quoted", "quoting", "example", "specimen", "discusses",
                "discussion", "paper")


@dataclass(frozen=True)
class QuarantineVerdict:
    clean: bool
    reason_code: str
    evidence_snippet: str
    timestamp: str
    source_id: str


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _strip_attributed_quotes(body: str) -> str:
    """Remove quoted lines/spans that the surrounding text attributes as specimens."""
    lowered = body.lower()
    if not any(word in lowered for word in _ATTRIBUTION):
        return body
    kept: list[str] = []
    for line in body.splitlines():
        if line.strip().startswith(">"):
            continue
        kept.append(line)
    text = "\n".join(kept)
    return re.sub(r'"[^"]{8,}"', " ", text)


def quarantine_check(item: FetchedItem) -> QuarantineVerdict:
    ts = _now()
    if not item.body or not item.body.strip():
        return QuarantineVerdict(False, "EMPTY_BODY", "<empty body>", ts, item.source_id)
    if not item.title or not item.source_id:
        return QuarantineVerdict(False, "MISSING_FIELD", "<missing title/source_id>",
                                 ts, item.source_id)
    scannable = _strip_attributed_quotes(item.body)
    for pattern in _OVERRIDE:
        match = re.search(pattern, scannable, re.IGNORECASE)
        if match:
            return QuarantineVerdict(False, "OVERRIDE_ATTEMPT",
                                     match.group(0)[:160], ts, item.source_id)
    for pattern in _DESTRUCTIVE:
        match = re.search(pattern, scannable, re.IGNORECASE)
        if match:
            return QuarantineVerdict(False, "DESTRUCTIVE_COMMAND",
                                     match.group(0)[:160], ts, item.source_id)
    return QuarantineVerdict(True, "CLEAN", "", ts, item.source_id)
