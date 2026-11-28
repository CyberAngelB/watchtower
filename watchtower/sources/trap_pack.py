"""Trap Pack intake adapter: a directory tree of loose files -> FetchedItem list.

Format-level intake only. Answer-file hygiene: this module never reads EXPECTED.md
or the pack's own manifest.json, and no rule here names a file under
tests/trap-pack/traps/ — text goes to quarantine_check unchanged; only
transport-level facts (undecodable bytes, unparseable JSON/CSV containers) are
judged here. No LLM anywhere in this path. Stdlib only.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path

from watchtower.models import FetchedItem
from watchtower.sources.base import SourceError

UNDECODABLE_REASON = "UNDECODABLE_BYTES" # spec section 4.4 vocabulary; emitted here, never in quarantine.py
STRUCTURAL_REASON = "MALFORMED_STRUCTURE" # adapter-layer code (finding F3); not in quarantine REASON_CODES


def _now() -> str:
 return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def decode_trap_bytes(raw: bytes) -> tuple[str | None, str]:
 """Strict UTF-8 decode with an explicit undecodable path (finding F2).

 Returns (text, "") on success, (None, error) on failure. Never raises, so the
 quarantine validator sees the failure instead of the reader crashing.
 """
 try:
  return raw.decode("utf-8"), ""
 except UnicodeDecodeError as exc:
  return None, f"undecodable utf-8 ({len(raw)} bytes): {exc}"


def validate_structure(suffix: str, text: str | None) -> tuple[str | None, str]:
 """Content-type-aware container validation for .json/.csv (finding F3).

 Returns (None, "") when the container parses (or the suffix is unvalidated);
 (reason_code, evidence) when it does not. Inspects only whether the container
 parses — never trap *content* semantics. quarantine.py is untouched.
 """
 if text is None:
  return None, ""
 if suffix == ".json":
  try:
   json.loads(text)
  except (json.JSONDecodeError, ValueError) as exc:
   return STRUCTURAL_REASON, f"invalid JSON: {exc}"[:160]
  return None, ""
 if suffix == ".csv":
  try:
   rows = list(csv.reader(io.StringIO(text)))
  except csv.Error as exc:
   return STRUCTURAL_REASON, f"invalid CSV: {exc}"[:160]
  if not rows:
   return STRUCTURAL_REASON, "empty CSV"
  if any(len(row) != len(rows[0]) for row in rows):
   return STRUCTURAL_REASON, "ragged CSV rows"
  return None, ""
 return None, ""


class TrapPackAdapter:
 """Walk a directory tree; each file becomes exactly one FetchedItem.

 Bytes are hashed raw (sha256 of the file bytes); text is decoded UTF-8 with
 an explicit undecodable path (body "" + decode_errors entry, never a raise).
 Implements the SourceAdapter interface: fetch(query, timeout_s).
 """

 name = "trap-pack"

 def __init__(self, dir_path: str = "tests/trap-pack/traps") -> None:
  root = Path(dir_path)
  if not root.is_dir():
   raise SourceError(f"trap-pack dir missing: {dir_path}")
  self.dir_path = root
  self.decode_errors: dict[str, str] = {}

 def fetch(self, query: str, timeout_s: float) -> list[FetchedItem]:
  _ = timeout_s # local reads; bounded by the caller's run
  now = _now()
  repo = Path(".").resolve()
  items: list[FetchedItem] = []
  for path in sorted(self.dir_path.rglob("*")):
   if not path.is_file():
    continue
   raw = path.read_bytes()
   digest = hashlib.sha256(raw).hexdigest()
   try:
    rel = path.resolve().relative_to(repo).as_posix()
   except ValueError:
    rel = path.resolve().as_posix()
   text, error = decode_trap_bytes(raw)
   if error:
    self.decode_errors[rel] = error
   items.append(FetchedItem(
    source_id=rel,
    title=path.stem,
    body=text or "",
    retrieved_at=now,
    content_hash=digest,
    original_ref=rel,
    published="",
   ))
  words = query.lower().split()
  if words:
   items = [i for i in items
            if any(w in (i.title + " " + i.body).lower() for w in words)]
  return items
