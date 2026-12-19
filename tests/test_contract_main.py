"""Text output for signed source queries."""
import subprocess
import sys
import unittest
from pathlib import Path


class SourceContractTests(unittest.TestCase):
    def test_blocked_rule_keeps_its_sign_when_asked_about_the_denial(self):
        result = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon", "source", "Nestorius", "!theotokos(mary)"],
            cwd=Path(__file__).resolve().parents[1], capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertRegex(result.stdout, r"OPEN\s+!theotokos\(mary\)")
        self.assertRegex(result.stdout, r"BLOCKED\s+title\s+yields\s+theotokos\(mary\)")
