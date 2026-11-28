import os
import unittest


class TestKeenableVerify(unittest.TestCase):
    def test_verifier_skips_cleanly_without_key(self):
        import subprocess
        import sys
        env = {k: v for k, v in os.environ.items() if k != "KEENABLE_API_KEY"}
        proc = subprocess.run([sys.executable, "scripts/verify_keenable.py"],
                              capture_output=True, text=True, env=env, timeout=60)
        self.assertEqual(proc.returncode, 0)
        self.assertIn("SKIP", proc.stdout)
