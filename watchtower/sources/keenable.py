"""Genuine Keenable integration: MCP search_web_pages + MCP fetch_page_content.

Live path only (SOURCE_MODE=live, KEENABLE_API_KEY set). The judged demo run never
touches this adapter; the verification task (plan 2) proves it against the real API
and records latency/cost evidence.

Search goes through the hosted MCP endpoint (``tools/call`` with tool name
``search_web_pages``, auth via ``X-API-Key``) — the ``POST /v1/search`` Bearer
endpoint returns HTTP 400 and is not used. ``base_url`` is retained on the
constructor for backward compatibility only.
"""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone

from watchtower.models import FetchedItem, sha256_text
from watchtower.sources.base import SourceError


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


_RECORD_SPLIT = re.compile(r"(?m)^[ \t]*---[ \t]*$")
_FIELD_LINE = re.compile(r"^(Title|URL|Published|Acquired|Snippets):[ \t]*(.*)$")


def _parse_text_records(text: str) -> list[dict]:
    """Parse plain-text MCP search records into hit dicts.

    Each record looks like::

        Title: Example
        URL: https://example.test/x
        Published: 2026-11-20
        Acquired: 2026-11-28
        Snippets: some snippet text...
        (optional wrapped continuation lines belong to Snippets)

    Only ``Title`` and ``URL`` are required; ``Published`` is optional.
    ``result._meta`` (e.g. ``keenable/usage``) is ignored — never surfaced.
    """
    records: list[dict] = []
    for chunk in _RECORD_SPLIT.split(text):
        fields: dict[str, str] = {}
        current: str | None = None
        for raw_line in chunk.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            match = _FIELD_LINE.match(line)
            if match:
                name, value = match.group(1), match.group(2).strip()
                if name not in fields:  # first occurrence wins
                    fields[name] = value
                current = name
            elif current == "Snippets" and "Snippets" in fields:
                fields["Snippets"] += " " + line  # wrapped snippet line
            # stray lines outside Snippets are ignored
        title = fields.get("Title", "").strip()
        url = fields.get("URL", "").strip()
        if not title or not url:
            continue
        records.append({
            "id": url,
            "title": title,
            "url": url,
            "snippet": fields.get("Snippets", "").strip(),
            "published": fields.get("Published", "").strip(),
        })
    return records


class KeenableAdapter:
    name = "keenable"

    def __init__(self, base_url: str, mcp_url: str, api_key: str) -> None:
        if not api_key:
            raise ValueError("KEENABLE_API_KEY is required for live mode")
        self.base_url = base_url.rstrip("/")
        self.mcp_url = mcp_url
        self.api_key = api_key

    def _post(self, url: str, payload: dict, timeout_s: float) -> dict:
        # MCP server authenticates via X-API-Key
        # (workspace MCP config header + gate-ledger HTTP 200 probe, 2026-11-27).
        # MCP Streamable HTTP requires the Accept header; without it the
        # server returns HTTP 406 Not Acceptable (observed live 2026-11-28).
        headers = {"Content-Type": "application/json",
                   "Accept": "application/json, text/event-stream",
                   "X-API-Key": self.api_key}
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise SourceError(f"keenable request to {url} failed: {exc}")

    def fetch_page_content(self, url: str, timeout_s: float) -> str:
        data = self._post(self.mcp_url,
                          {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                           "params": {"name": "fetch_page_content",
                                      "arguments": {"url": url}}},
                          timeout_s)
        try:
            result = data.get("result", {})
            if not isinstance(result, dict):
                return ""
            content = result.get("content", "")
            # MCP tools/call returns content as a list of blocks:
            # {"content": [{"type": "text", "text": "..."}], ...}
            # (gate-ledger 2026-11-27 probe: one large content block of results).
            if isinstance(content, str):
                return content
            if isinstance(content, list):
                texts = []
                for block in content:
                    if isinstance(block, dict):
                        text = block.get("text", "")
                        if isinstance(text, str) and text:
                            texts.append(text)
                    elif isinstance(block, str) and block:
                        texts.append(block)
                return "".join(texts)
            return ""
        except (KeyError, AttributeError):
            return ""

    def _extract_search_results(self, data: dict) -> list[dict]:
        """Pull the result list out of an MCP search_web_pages response.

        Accepted shapes (first match wins):
          {"result": {"results": [...]}}  # structured
          {"result": {"content": ...}}    # JSON string, JSON in text blocks,
                                          # or plain-text records:
                                          #   Title: ... / URL: ... /
                                          #   Published: ... (optional) /
                                          #   Acquired: ... / Snippets: ...
                                          # separated by "---" lines.
        Anything else raises SourceError — never silently treated as empty.
        """
        result = data.get("result")
        if not isinstance(result, dict):
            raise SourceError("keenable search returned a malformed payload: no result object")
        if isinstance(result.get("results"), list):
            results = result["results"]
            if not results:
                raise SourceError("keenable search returned no results")
            return results
        content = result.get("content")
        if isinstance(content, list):
            parts: list[str] = []
            for block in content:
                if isinstance(block, dict):
                    text = block.get("text", "")
                    parts.append(text if isinstance(text, str) else "")
                elif isinstance(block, str):
                    parts.append(block)
            joined = "".join(parts)
        elif isinstance(content, str):
            joined = content
        else:
            raise SourceError("keenable search returned a malformed payload: no results")
        if not joined.strip():
            raise SourceError("keenable search returned empty content")
        try:
            parsed = json.loads(joined)
        except (json.JSONDecodeError, ValueError):
            parsed = None
        if parsed is not None:
            if isinstance(parsed, dict) and isinstance(parsed.get("results"), list):
                if not parsed["results"]:
                    raise SourceError("keenable search returned no results")
                return parsed["results"]
            if isinstance(parsed, list):
                if not parsed:
                    raise SourceError("keenable search returned no results")
                return parsed
            # JSON but not a result list — fall through to plain-text parse,
            # which will raise the malformed-content error if it finds nothing.
        records = _parse_text_records(joined)
        if not records:
            raise SourceError("keenable search returned malformed content: no records parsed")
        return records

    def fetch(self, query: str, timeout_s: float) -> list[FetchedItem]:
        data = self._post(self.mcp_url,
                          {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                           "params": {"name": "search_web_pages",
                                      "arguments": {"query": query}}},
                          timeout_s)
        results = self._extract_search_results(data)
        items: list[FetchedItem] = []
        for hit in results:
            if not isinstance(hit, dict):
                raise SourceError("keenable search returned a malformed payload: hit not an object")
            url = str(hit.get("url", ""))
            snippet = str(hit.get("snippet", "") or hit.get("body", "") or hit.get("content", ""))
            items.append(FetchedItem(
                source_id=f"keenable:{hit.get('id', url or snippet[:16])}",
                title=str(hit.get("title", "")),
                body=snippet,
                retrieved_at=_now(),
                content_hash=sha256_text(snippet),
                original_ref=url,
                published=str(hit.get("published", "")),
            ))
        return items
