import json
import unittest
from unittest.mock import patch

from watchtower.sources.keenable import KeenableAdapter


class _FakeResponse:
    def __init__(self, payload, status=200):
        self._payload = payload
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return json.dumps(self._payload).encode("utf-8")


def _mcp_search_payload(results):
    return {"jsonrpc": "2.0", "id": 1,
            "result": {"results": results}}


def _mcp_single_hit_payload():
    return _mcp_search_payload([
        {"id": "k0", "title": "Probe hit", "snippet": "Probe body.",
         "url": "https://example.test/k0", "published": "2026-11-20"}])


# Concise synthetic fixture matching the real plain-text MCP search shape:
# Title/URL/Published(optional)/Acquired/Snippets records separated by ---,
# plus a _meta block carrying usage metadata (ignored by the parser, and no
# real balance/credential values appear here).
_PLAIN_TEXT_BODY = """Title: Memory in Tool-Using Agents
URL: https://example.test/memory-agents
Published: 2026-10-04
Acquired: 2026-11-28
Snippets: Episodic memory lets tool-using agents reuse prior tool outputs across long tasks.
---
Title: Benchmarking Prompt Injection Detectors
URL: https://example.test/prompt-bench
Acquired: 2026-11-28
Snippets: A benchmark suite comparing detectors on indirect injection cases,
with wrapped continuation lines folded into one snippet.
---
Title: Agent Audit Trails Considered Useful
URL: https://example.test/audit-trails
Published: 2026-09-18
Acquired: 2026-11-28
Snippets: Replayable per-run traces make agent failures debuggable."""

_PLAIN_TEXT_PAYLOAD = {"jsonrpc": "2.0", "id": 1,
                       "result": {"content": [{"type": "text", "text": _PLAIN_TEXT_BODY}],
                                  "_meta": {"keenable/usage": {"note": "redacted"}}}}


def _fake_mcp_search_urlopen(request, timeout=None):
    body = json.loads(request.data.decode("utf-8"))
    assert body["method"] == "tools/call"
    if body["params"]["name"] == "search_web_pages":
        return _FakeResponse(_mcp_search_payload([
            {"id": "k1", "title": "Keenable hit",
             "snippet": "Snippet body.", "url": "https://example.test/k1",
             "published": "2026-11-21"}]))
    return _FakeResponse({"result": {"content": "Full page text."}})


class TestKeenable(unittest.TestCase):
    def test_fetch_returns_items_with_provenance(self):
        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake_mcp_search_urlopen):
            items = adapter.fetch("agents", 10.0)
        self.assertEqual(len(items), 1)
        self.assertTrue(items[0].source_id.startswith("keenable:"))
        self.assertTrue(items[0].content_hash)
        self.assertTrue(items[0].retrieved_at)

    def test_missing_key_rejected(self):
        with self.assertRaises(ValueError):
            KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "")

    def test_http_error_maps_to_source_error(self):
        from watchtower.sources.base import SourceError
        import urllib.error
        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen",
                   side_effect=urllib.error.HTTPError("u", 500, "x", {}, None)):
            with self.assertRaises(SourceError):
                adapter.fetch("agents", 10.0)

    def test_search_uses_mcp_tool_call_with_x_api_key(self):
        captured = {}
        seen_body = {}
        seen_urls = []

        def _fake(request, timeout=None):
            captured.update(dict(request.header_items()))
            seen_body.update(json.loads(request.data.decode("utf-8")))
            seen_urls.append(request.full_url)
            return _FakeResponse(_mcp_single_hit_payload())

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            adapter.fetch("agents", 10.0)
        lowered = {k.lower(): v for k, v in captured.items()}
        self.assertEqual(lowered.get("x-api-key"), "key")
        self.assertNotIn("authorization", lowered)
        self.assertEqual(seen_body["method"], "tools/call")
        self.assertEqual(seen_body["params"]["name"], "search_web_pages")
        self.assertEqual(seen_body["params"]["arguments"], {"query": "agents"})
        # search goes to the MCP endpoint, never POST /v1/search
        self.assertEqual(seen_urls, ["https://api.keenable.ai/mcp"])

    def test_mcp_post_sends_streamable_http_accept_header(self):
        captured = {}

        def _fake(request, timeout=None):
            captured.update(dict(request.header_items()))
            return _FakeResponse(_mcp_single_hit_payload())

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            adapter.fetch("agents", 10.0)
        lowered = {k.lower(): v for k, v in captured.items()}
        self.assertEqual(lowered.get("accept"), "application/json, text/event-stream")
        self.assertEqual(lowered.get("content-type"), "application/json")
        self.assertEqual(lowered.get("x-api-key"), "key")

    def test_search_does_not_hit_v1_search(self):
        urls = []

        def _fake(request, timeout=None):
            urls.append(request.full_url)
            return _FakeResponse(_mcp_single_hit_payload())

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            adapter.fetch("agents", 10.0)
        self.assertEqual(urls, ["https://api.keenable.ai/mcp"])

    def test_search_content_block_envelope_parsed(self):
        inner = {"results": [
            {"id": "k2", "title": "Block hit", "snippet": "Block body.",
             "url": "https://example.test/k2", "published": "2026-11-22"}]}
        payload = {"jsonrpc": "2.0", "id": 1,
                   "result": {"content": [{"type": "text", "text": json.dumps(inner)}]}}

        def _fake(request, timeout=None):
            return _FakeResponse(payload)

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            items = adapter.fetch("agents", 10.0)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].source_id, "keenable:k2")
        self.assertEqual(items[0].body, "Block body.")

    def test_search_plain_text_records_parsed(self):
        def _fake(request, timeout=None):
            return _FakeResponse(_PLAIN_TEXT_PAYLOAD)

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            items = adapter.fetch("agents", 10.0)
        self.assertEqual(len(items), 3)
        self.assertEqual(items[0].title, "Memory in Tool-Using Agents")
        self.assertEqual(items[0].original_ref, "https://example.test/memory-agents")
        self.assertEqual(items[0].published, "2026-10-04")
        self.assertIn("Episodic memory", items[0].body)
        # optional Published missing -> empty string, snippet still extracted
        self.assertEqual(items[1].published, "")
        self.assertIn("wrapped continuation lines", items[1].body)
        self.assertEqual(items[2].source_id, "keenable:https://example.test/audit-trails")
        self.assertTrue(all(i.source_id.startswith("keenable:") for i in items))
        self.assertTrue(all(i.content_hash and i.retrieved_at for i in items))

    def test_search_plain_text_single_string_content_parsed(self):
        payload = {"jsonrpc": "2.0", "id": 1,
                   "result": {"content": _PLAIN_TEXT_BODY}}

        def _fake(request, timeout=None):
            return _FakeResponse(payload)

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            items = adapter.fetch("agents", 10.0)
        self.assertEqual(len(items), 3)

    def test_search_text_without_records_raises_source_error(self):
        from watchtower.sources.base import SourceError

        def _text_payload(text):
            return {"jsonrpc": "2.0", "id": 1,
                    "result": {"content": [{"type": "text", "text": text}]}}

        for body in ("no records here",
                     "   ",
                     "Title: Only a title, no URL"):
            payload = _text_payload(body)

            def _fake(request, timeout=None, _p=payload):
                return _FakeResponse(_p)

            adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
            with patch("urllib.request.urlopen", _fake):
                with self.assertRaises(SourceError, msg=repr(body)):
                    adapter.fetch("agents", 10.0)

    def test_search_malformed_payload_raises_source_error(self):
        from watchtower.sources.base import SourceError
        bad_payloads = [
            {"jsonrpc": "2.0", "id": 1},  # no result
            {"jsonrpc": "2.0", "id": 1, "result": "not-a-dict"},
            {"jsonrpc": "2.0", "id": 1, "result": {"results": "not-a-list"}},
            {"jsonrpc": "2.0", "id": 1, "result": {"results": ["not-a-dict"]}},
            {"jsonrpc": "2.0", "id": 1, "result": {"results": []}},  # empty, not silent ok
            {"jsonrpc": "2.0", "id": 1, "result": {"content": []}},  # empty blocks
        ]
        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        for payload in bad_payloads:
            def _fake(request, timeout=None, _p=payload):
                return _FakeResponse(_p)

            with patch("urllib.request.urlopen", _fake):
                with self.assertRaises(SourceError, msg=repr(payload)):
                    adapter.fetch("agents", 10.0)

    def test_search_snippet_fallbacks(self):
        payload = _mcp_search_payload([
            {"id": "b1", "title": "T", "body": "Body text.",
             "url": "https://example.test/b1"},
            {"id": "c1", "title": "T", "content": "Content text.",
             "url": "https://example.test/c1"},
        ])

        def _fake(request, timeout=None):
            return _FakeResponse(payload)

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            items = adapter.fetch("agents", 10.0)
        self.assertEqual([i.body for i in items], ["Body text.", "Content text."])

    def test_mcp_uses_x_api_key_header(self):
        captured = {}

        def _fake(request, timeout=None):
            captured.update(dict(request.header_items()))
            return _FakeResponse({"result": {"content": "hello"}})

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            text = adapter.fetch_page_content("https://example.test/k1", 10.0)
        lowered = {k.lower(): v for k, v in captured.items()}
        self.assertEqual(lowered.get("x-api-key"), "key")
        self.assertNotIn("authorization", lowered)
        self.assertEqual(text, "hello")

    def test_mcp_content_blocks_extracted_as_text(self):
        payload = {"result": {"content": [
            {"type": "text", "text": "First part. "},
            {"type": "text", "text": "Second part."},
        ]}}

        def _fake(request, timeout=None):
            return _FakeResponse(payload)

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            text = adapter.fetch_page_content("https://example.test/k1", 10.0)
        self.assertEqual(text, "First part. Second part.")

    def test_malformed_mcp_response_returns_empty_string(self):
        for payload in ({"result": {"content": [{"type": "text"}]}},
                        {"result": {"content": None}},
                        {"result": "not-a-dict"},
                        {}):
            def _fake(request, timeout=None, _p=payload):
                return _FakeResponse(_p)

            adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
            with patch("urllib.request.urlopen", _fake):
                self.assertEqual(adapter.fetch_page_content("https://example.test/k1", 10.0), "")
