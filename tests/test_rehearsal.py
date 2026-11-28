import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class TestRehearsal(unittest.TestCase):
    def test_quickstart_commands_execute(self):
        with tempfile.TemporaryDirectory() as tmp:
            env_example = Path(".env.example").read_text(encoding="utf-8")
            self.assertIn("SOURCE_MODE", env_example)
            code = subprocess.run(
                [sys.executable, "-m", "watchtower.cli", "run",
                 "--query", "", "--data-dir", tmp, "--briefs-dir", tmp,
                 "--corpus", "fixtures/corpus.json"],
                capture_output=True, text=True, timeout=120).returncode
            self.assertEqual(code, 0)
            self.assertTrue(list(Path(tmp).glob("*.md")))

    def test_readme_claims_match_code(self):
        readme = Path("README.md").read_text(encoding="utf-8")
        self.assertIn("py -m watchtower.cli run", readme)
        self.assertIn("SOURCE_MODE", readme)
        self.assertIn("mock", readme)
        trace_files = [p for p in Path(".").rglob("trace.py")]
        self.assertTrue(trace_files)
