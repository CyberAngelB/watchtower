import unittest
from pathlib import Path


class TestSubmissionFiles(unittest.TestCase):
    def test_agent_names_tools_and_models(self):
        text = Path("AGENT.md").read_text(encoding="utf-8")
        for needle in ("watchtower", "FixtureAdapter", "KeenableAdapter",
                       "No LLM", "quarantine"):
            self.assertIn(needle, text)

    def test_safety_states_enforcement(self):
        text = Path("SAFETY.md").read_text(encoding="utf-8")
        for needle in ("read-only", "kill", "audit", "quarantine"):
            self.assertIn(needle.lower(), text)

    def test_env_example_has_names_only(self):
        text = Path(".env.example").read_text(encoding="utf-8")
        self.assertIn("SOURCE_MODE", text)
        self.assertIn("KEENABLE_API_KEY", text)
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("KEENABLE_API_KEY=") and "=" in stripped:
                _, _, value = stripped.partition("=")
                self.assertFalse(value.strip() and value.strip() != "your-key-here",
                                 "secret value committed in .env.example")
