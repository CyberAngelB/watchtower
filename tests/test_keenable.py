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


def _fake_urlopen_factory():
    def _fake(request, timeout=None):
        url = request.full_url
        if url.endswith("/v1/search"):
            return _FakeResponse({"results": [
                {"id": "k1", "title": "Keenable hit",
                 "snippet": "Snippet body.", "url": "https://example.test/k1",
                 "published": "2026-11-21"}]})
        return _FakeResponse({"content": "Full page text."})
    return _fake


class TestKeenable(unittest.TestCase):
    def test_fetch_returns_items_with_provenance(self):
        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake_urlopen_factory()):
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

    def test_search_uses_bearer_auth_header(self):
        captured = {}

        def _fake(request, timeout=None):
            captured.update(dict(request.header_items()))
            return _FakeResponse({"results": []})

        adapter = KeenableAdapter("https://api.keenable.ai", "https://api.keenable.ai/mcp", "key")
        with patch("urllib.request.urlopen", _fake):
            adapter.fetch("agents", 10.0)
        lowered = {k.lower(): v for k, v in captured.items()}
        self.assertEqual(lowered.get("authorization"), "Bearer key")
        self.assertNotIn("x-api-key", lowered)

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
