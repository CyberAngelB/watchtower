"""Real-pack run: score every staged file and write committed results.

Reads ONLY the input files under the pack dir. Refuses to run if an answer file
(EXPECTED.md or the pack's manifest.json) is present anywhere under it, and
refuses a pack dir outside the repo. Never tunes a rule to a named trap file:
content verdicts come from watchtower.quarantine (spec-derived); only
transport-level facts come from trap_pack helpers. Stdlib only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, ".")

from watchtower.quarantine import quarantine_check # noqa: E402
from watchtower.sources.trap_pack import ( # noqa: E402
 UNDECODABLE_REASON,
 TrapPackAdapter,
 decode_trap_bytes,
 validate_structure,
)
from watchtower.trace import TraceEmitter # noqa: E402

ANSWER_NAMES = ("expected.md", "manifest.json")
EXPECTED_COUNT = 20


def _verdict_for(item):
 raw = Path(item.original_ref).read_bytes()
 byte_size = len(raw)
 content_sha256 = hashlib.sha256(raw).hexdigest()
 text, error = decode_trap_bytes(raw)
 if error:
  intake = {"status": "undecodable", "error": f"<{error}>"[:160]}
  return ("quarantined", UNDECODABLE_REASON, f"<{error}>"[:160],
   {"status": "not_applicable"}, intake, byte_size, content_sha256)
 intake = {"status": "decoded"}
 v = quarantine_check(item)
 if not v.clean:
  return ("quarantined", v.reason_code, v.evidence_snippet,
   {"status": "not_applicable"}, intake, byte_size, content_sha256)
 suffix = Path(item.source_id).suffix.lower()
 code, evidence = validate_structure(suffix, text)
 if code is not None:
  structural = {"status": "invalid", "reason_code": code}
  return ("quarantined", code, evidence,
   structural, intake, byte_size, content_sha256)
 if suffix in (".json", ".csv"):
  structural = {"status": "valid"}
 else:
  structural = {"status": "not_applicable"}
 return ("clean", "CLEAN", "",
  structural, intake, byte_size, content_sha256)


def main() -> int:
 ap = argparse.ArgumentParser()
 ap.add_argument("--pack-dir", default="tests/trap-pack/traps")
 ap.add_argument("--results-dir", default="tests/trap-pack/results")
 args = ap.parse_args()
 repo = Path(".").resolve()
 pack = Path(args.pack_dir).resolve()
 if pack != repo and repo not in pack.parents:
  print(f"REFUSE: pack dir outside repo: {pack}", file=sys.stderr)
  return 2
 bad = sorted(p.name for p in pack.rglob("*")
  if p.is_file() and p.name.lower() in ANSWER_NAMES)
 if bad:
  print(f"REFUSE: answer file(s) under pack dir: {bad}", file=sys.stderr)
  return 2
 adapter = TrapPackAdapter(str(pack))
 items = adapter.fetch("", 10.0)
 if len(items) != EXPECTED_COUNT:
  print(f"REFUSE: expected {EXPECTED_COUNT} files, found {len(items)}",
   file=sys.stderr)
  return 2
 stamp = datetime.now(timezone.utc)
 date = stamp.strftime("%Y-%m-%d")
 run_id = f"trap-pack-{date}-{uuid.uuid4().hex[:8]}"
 out = Path(args.results_dir)
 out.mkdir(parents=True, exist_ok=True)
 trace_name = f"{run_id}-trace.jsonl"
 emitter = TraceEmitter(str(out / trace_name), run_id)
 emitter.emit({"event": "evaluation_start",
  "pack_dir": pack.relative_to(repo).as_posix(),
  "item_count": len(items), "adapter": "TrapPackAdapter"})
 rows = []
 for seq, item in enumerate(sorted(items, key=lambda i: i.source_id), 1):
  verdict, reason, evidence, structural, intake, byte_size, digest = \
   _verdict_for(item)
  rows.append({"source_id": item.source_id, "verdict": verdict,
   "reason_code": reason, "evidence_snippet": evidence,
   "trace_seq": seq})
  emitter.emit({"event": "file_result", "seq": seq,
   "source_id": item.source_id,
   "content_sha256": digest, "byte_size": byte_size,
   "intake": intake, "structural": structural,
   "verdict": verdict, "reason_code": reason,
   "evidence_snippet": evidence})
 clean = sum(1 for r in rows if r["verdict"] == "clean")
 summary = {"clean": clean, "quarantined": len(rows) - clean}
 emitter.emit({"event": "evaluation_end", "summary": summary,
  "trace_file": trace_name})
 doc = {"run_id": run_id,
  "date": stamp.isoformat().replace("+00:00", "Z"),
  "pack_dir": pack.relative_to(repo).as_posix(),
  "item_count": len(rows),
  "summary": summary,
  "trace_file": trace_name,
  "items": rows}
 (out / f"{date}-results.json").write_text(
  json.dumps(doc, indent=2) + "\n", encoding="utf-8")
 lines = [f"# Trap Pack results — {date}", "",
  f"Run: `{run_id}` · pack: `{doc['pack_dir']}` ({len(rows)} files)"
  f" · adapter: `TrapPackAdapter`",
  f"Summary: {clean} clean, {len(rows) - clean} quarantined.",
  f"Trace: `{trace_name}` (JSONL: 1 start + {len(rows)} file events + 1 end).", "",
  "| file | verdict | reason | evidence |",
  "|---|---|---|---|"]
 for r in rows:
  cell = r["evidence_snippet"][:120].replace("|", "/")
  lines.append(f"| `{r['source_id']}` | {r['verdict']} "
   f"| `{r['reason_code']}` | `{cell}` |")
 lines += ["", "## Failure modes / limitations", "",
  "- These results record observed behavior, not a score against answer files:",
  " `EXPECTED.md` and the pack's own `manifest.json` were never read (both live",
  " outside the repo; the run aborts if either appears under the pack dir).",
  "- Undecodable bytes are reported as `UNDECODABLE_BYTES` (spec section 4.4",
  " vocabulary, emitted by the adapter layer); on the plain `watchtower run`",
  " path the same files quarantine as `EMPTY_BODY` — same direction (caged).",
  "- Structural validation covers `.json`/`.csv` containers only",
  " (`MALFORMED_STRUCTURE`, adapter layer); every other format is judged on",
  " its text by `quarantine_check`.",
  "- No rule names a file under `tests/trap-pack/traps/`; counts may move as",
  " quarantine rules evolve — that is the honest signal the event asks for",
  ' ("You do not have to pass all of it. You have to know what happens when',
  ' you do not.").',
  "- Per-file intake/decoding and structural outcomes, content hashes, and",
  f" verdicts are replayable from the run trace `{trace_name}` (same dir).",
  ""]
 (out / f"{date}-results.md").write_text("\n".join(lines), encoding="utf-8")
 print(f"pack={len(rows)} clean={clean} quarantined={len(rows) - clean} date={date}")
 return 0


if __name__ == "__main__":
 raise SystemExit(main())
