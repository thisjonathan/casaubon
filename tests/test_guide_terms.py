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
        readings = []
        for line in sessions[0].splitlines():
            move, _, expected = line.partition("#")
            before = len(session.samples)
            reply = session.turn(move)
            speaker, question, phrase = move.partition("?")
            if question:
                verdict = reply[0].split()[0]
                self.assertEqual(expected.strip(), verdict, move)
                answers[verdict] = phrase.strip()
            if len(session.samples) > before:
                self.assertEqual(speaker.strip(), "A")
                sense = session.voices["A"].lexicon.get("suffering")
                readings.append((phrase.strip(), sense))

        self.assertEqual(readings, [("God suffered", "flesh"),
                                    ("God suffered", "divinity")])
        self.assertEqual(answers.get("AMBIGUOUS"), "God suffered")
        self.assertEqual(answers.get("ILL-TYPED"), "suffered(icon,human)")
        with self.assertRaises(SortError) as caught:
            parse_claim(answers["ILL-TYPED"])
        error = caught.exception
        for field in ("code", "head", "position", "expected", "actual", "value"):
            self.assertIn(f"`{field}={getattr(error, field)!r}`", text)
        self.assertEqual(error.suggestions().names, ())
        typo = "suffered(wrod,human)"
        self.assertIn(f"`{typo}`", text)
        with self.assertRaises(SortError) as unknown:
            parse_claim(typo)
        self.assertEqual(unknown.exception.code, "unknown_term")
        self.assertEqual(unknown.exception.suggestions().names, ("word",))
        offered = re.findall(
            rf"`{re.escape(typo)}`, the name is unknown\. A spelling suggestion "
            r"offers `([^`]+)` for review\.", " ".join(text.split()))
        self.assertEqual(tuple(offered), unknown.exception.suggestions().names)
        self.assertEqual([(docs, local, claim, verdict)
                          for docs, local, claim, verdict, _ in session.samples], [
            (("Leo28",), (), "suffered(word,human)", "supported"),
            (("Leo28",), (), "suffered(word,divine)", "open"),
        ])
