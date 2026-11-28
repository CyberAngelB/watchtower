"""Genuine Keenable integration: Search API query + MCP fetch_page_content.

Live path only (SOURCE_MODE=live, KEENABLE_API_KEY set). The judged demo run never
touches this adapter; the verification task (plan 2) proves it against the real API
and records latency/cost evidence.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request
from datetime import datetime, timezone

from watchtower.models import FetchedItem, sha256_text
from watchtower.sources.base import SourceError


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


class KeenableAdapter:
    name = "keenable"

    def __init__(self, base_url: str, mcp_url: str, api_key: str) -> None:
        if not api_key:
            raise ValueError("KEENABLE_API_KEY is required for live mode")
        self.base_url = base_url.rstrip("/")
        self.mcp_url = mcp_url
        self.api_key = api_key

    def _post(self, url: str, payload: dict, timeout_s: float, *, mcp: bool = False) -> dict:
        headers = {"Content-Type": "application/json"}
        if mcp:
            # Verified live 2026-11-27: MCP server authenticates via X-API-Key
            # (workspace MCP config header + gate-ledger HTTP 200 probe).
            headers["X-API-Key"] = self.api_key
        else:
            # Search API: per plan spec (no independent live probe in repo).
            headers["Authorization"] = f"Bearer {self.api_key}"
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
                          timeout_s, mcp=True)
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

    def fetch(self, query: str, timeout_s: float) -> list[FetchedItem]:
        data = self._post(f"{self.base_url}/v1/search",
                          {"query": query, "count": 10}, timeout_s)
        results = data.get("results", [])
        if not isinstance(results, list):
            raise SourceError("keenable search returned a malformed payload")
        items: list[FetchedItem] = []
        for hit in results:
            url = str(hit.get("url", ""))
            snippet = str(hit.get("snippet", "") or hit.get("body", ""))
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
