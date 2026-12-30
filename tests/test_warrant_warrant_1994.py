"""Which witnesses can still give the declaration's argument for Mary's title?"""
from pathlib import Path
import re
import unittest

from casaubon.corpus import DOCS
from casaubon.dialogue import iter_history
from casaubon.supports import agreement_losses, compare_grant
from casaubon.theory import closure


TITLE = "theotokos(mary)"
BIRTH = "born(word,mary,human)"
DIVINITY = "god(word)"


class DeclarationTests(unittest.TestCase):
    def test_title_withheld(self):
        grants = set(DOCS["1994"].claims)
        self.assertIn(TITLE, grants)
        self.assertEqual(len(closure(grants)), 8)
        self.assertEqual(closure(grants - {TITLE}), closure(grants))
        self.assertEqual(agreement_losses(("1994", TITLE)), {
            "conclusions": {},
            "grounds": {"Gregory101": {TITLE}, "681": {TITLE}},
        })
        grounds = compare_grant(("1994", TITLE))["grounds"]
        self.assertEqual(set(grounds), set(DOCS) - {"1994"})
        before, after = grounds["553"]
        self.assertEqual(before, after)
        self.assertIn(TITLE, after)
        shared = (grants - {TITLE}) & set(DOCS["553"].claims)
        self.assertTrue({BIRTH, DIVINITY} <= shared)
        for premise in (BIRTH, DIVINITY):
            self.assertNotIn(TITLE, closure(shared - {premise}))

    def test_birth_withheld(self):
        grants = set(DOCS["1994"].claims)
        remaining = closure(grants - {BIRTH})
        self.assertIn(TITLE, remaining)
        self.assertNotIn(BIRTH, remaining)
        self.assertNotIn("!" + BIRTH, remaining)
        self.assertEqual(remaining, closure(grants) - {BIRTH})
        self.assertEqual(agreement_losses(("1994", BIRTH)), {
            "conclusions": {key: {BIRTH} for key in ("431", "451", "553")},
            "grounds": {"553": {BIRTH}},
        })

    def test_study_replays_both_directions(self):
        study = Path(__file__).resolve().parents[1] / "docs/studies/04-ephesus.md"
        self.assertTrue(study.is_file())
        blocks = re.findall(r"^```dialogue\n(.*?)^```", study.read_text(encoding="utf-8"),
                            re.MULTILINE | re.DOTALL)
        trials = [block for block in blocks if f"? {BIRTH}" in block and f"? {TITLE}" in block]
        self.assertEqual(len(trials), 1, "Expected the two directions in one dialogue")
        moves = iter_history(trials[0].splitlines())
        self.assertEqual([(docs, set(local), claim, verdict)
                          for move in moves if move.op == "?"
                          for docs, local, claim, verdict, _ in move.samples], [
            ((), {BIRTH, DIVINITY}, TITLE, "supported"),
            ((), {TITLE, DIVINITY}, BIRTH, "open"),
        ])
