import unittest
from pathlib import Path


class TestReadme(unittest.TestCase):
    WANT = ["# Watchtower", "## Demo", "## What it does", "## Quickstart",
            "## Built at Agentware: AI Agent Hackathon (Nov 27-30, 2026)",
            "## How the agent works", "## Prompts & safety", "## Run it",
            "## Tech stack", "## Trace", "## Trap Pack results",
            "## Cost of a test run", "## Roadmap", "## License"]
    STAMP = "<!-- readme-schema: R5-agent-ai v1 + event-overlay -->"

    def test_headings_and_stamp(self):
        lines = Path("README.md").read_text(encoding="utf-8").splitlines()
        in_fence = False
        got = []
        for line in lines:
            if line.startswith("```"):
                in_fence = not in_fence
            elif not in_fence and (line.startswith("# ") or line.startswith("## ")):
                got.append(line)
        self.assertEqual(got, self.WANT)
        self.assertEqual(lines[0], self.STAMP)

    def test_no_placeholders(self):
        text = Path("README.md").read_text(encoding="utf-8")
        for banned in ("TODO", "lorem", "your-project-here"):
            self.assertNotIn(banned, text)
        tbds = [l for l in text.splitlines() if "TBD-post-build:" in l]
        self.assertEqual(len(tbds), 1)
        self.assertIn("video-url", tbds[0])
