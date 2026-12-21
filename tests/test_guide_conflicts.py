"""Distinguish case 01's pooled answer from a reader's private trial."""
import re
import unittest

from casaubon.dialogue import Session, close, flip
from casaubon.registry import ROOT


class ConflictsGuideTests(unittest.TestCase):
    def test_prior_absence_in_three_contexts(self):
        guide = ROOT / "docs/conflicts/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        source = ROOT / "sources/01-nicaea/dialogue.txt"
        self.assertTrue(source.is_file())
        claim = "priorabsence(word)"
        original = Session()
        for line in source.read_text(encoding="utf-8").splitlines():
            original.turn(line)
        baseline = [s[:4] for s in original.samples if s[2] == claim]
        self.assertEqual([s[3] for s in baseline], ["supported", "opposed", "both"])

        trials = [block for block in re.findall(r"```text\n(.*?)```", text, re.S)
                  if "Reader&Defender" in block and claim in block]
        self.assertTrue(trials, "Missing pooled and private replay of case 01")
        self.assertIn("(../../sources/01-nicaea/dialogue.txt)", text)
        session = Session()
        answers = []
        for line in trials[0].splitlines():
            move, _, expected = line.partition("#")
            before = len(session.samples)
            session.turn(move)
            if "?" in move:
                self.assertEqual(len(session.samples), before + 1, move)
                if len(answers) >= len(baseline):
                    self.assertEqual(move.split()[0], "Defender")
                sample = session.samples[-1][:4]
                self.assertEqual(sample[2], claim, move)
                self.assertEqual(expected.strip(), sample[3].upper(), move)
                answers.append(sample)
        self.assertEqual(answers[:3], baseline)
        self.assertEqual(answers[3:], [
            (("325",), (), claim, "opposed"),
            (("325",), (claim,), claim, "both"),
            (("325",), (), claim, "opposed"),
        ])
        self.assertFalse(session.stack)
        self.assertEqual(session.context(["Defender"]), (("325",), {}))
        self.assertEqual(session.context(["Reader"]), (("Arius",), {}))
        common = close(["Arius"]).keys() & close(["325"]).keys()
        self.assertTrue({claim, flip(claim)}.isdisjoint(common))
        self.assertIn("begotten(word,father)", common)
