"""Replay the terms guide's questions against the selected fragment."""
from pathlib import Path
import re
import unittest

from casaubon.dialogue import Session
from casaubon.terms import SortError, parse_claim


class TermsGuideTests(unittest.TestCase):
    def test_leo_readings_and_rejected_subject(self):
        guide = Path(__file__).resolve().parents[1] / "docs/terms/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        sessions = [block for block in re.findall(r"```text\n(.*?)```", text, re.S)
                    if "use Leo28" in block]
        self.assertTrue(sessions, "Missing dialogue with Leo28")
        session = Session()
        answers = {}
        for line in sessions[0].splitlines():
            move, _, expected = line.partition("#")
            reply = session.turn(move)
            if "?" in move:
                verdict = reply[0].split()[0]
                self.assertEqual(expected.strip(), verdict, move)
                answers[verdict] = move.split("?", 1)[1].strip()

        self.assertEqual(answers.get("AMBIGUOUS"), "God suffered")
        self.assertEqual(answers.get("ILL-TYPED"), "suffered(icon,human)")
        with self.assertRaises(SortError) as caught:
            parse_claim(answers["ILL-TYPED"])
        error = caught.exception
        for field in ("code", "head", "position", "expected", "actual", "value"):
            self.assertIn(f"`{field}={getattr(error, field)!r}`", text)
        self.assertEqual(error.suggestions().names, ())
        self.assertEqual([(docs, local, claim, verdict)
                          for docs, local, claim, verdict, _ in session.samples], [
            (("Leo28",), (), "suffered(word,human)", "supported"),
            (("Leo28",), (), "suffered(word,divine)", "open"),
        ])
