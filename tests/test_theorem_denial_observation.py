"""Which pooled denials can be read from the two private verdicts?"""

import unittest
from itertools import product
from pathlib import Path

from casaubon.dialogue import Session


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"
HEALING = "healed(intellect)"


def answers(question, *moves):
    session = Session()
    session.turn("use none")
    for move in moves:
        session.turn(move)
    results = []
    for speaker in ("A", "B", "A&B"):
        session.turn(f"{speaker} ? {question}")
        results.append(session.samples[-1][3])
    return tuple(results)


class DenialObservationTests(unittest.TestCase):
    def test_title_denial_with_and_without_distributed_proof(self):
        # A's book supplies an inferred title, B's supplies a direct one.
        choices = {"open": (), "opposed": ("- " + TITLE,),
                   "supported": ("uses {}",), "both": ("uses {}", "- " + TITLE)}
        for a, b in product(choices, repeat=2):
            moves = [voice + " " + move.format(book)
                     for voice, book, verdict in (("A", "431", a), ("B", "1994", b))
                     for move in choices[verdict]]
            left, right, pool = answers(TITLE, *moves)
            self.assertEqual((left, right), (a, b))
            self.assertEqual(pool in {"opposed", "both"},
                             bool({a, b} & {"opposed", "both"}), moves)

        objection = "B - " + TITLE
        self.assertEqual(answers(TITLE, objection), ("open", "opposed", "opposed"))
        self.assertEqual(answers(TITLE, objection, "A + born(word,mary,human)",
                                 "B + god(word)"), ("open", "opposed", "both"))

    def test_preference_and_explicit_objection(self):
        books = ("A uses 431", "B uses Nestorius")
        self.assertEqual(answers(TITLE, *books), ("supported", "open", "supported"))
        self.assertEqual(answers(TITLE, *books, "B - " + TITLE),
                         ("supported", "opposed", "both"))

    def test_healing_needs_both_premises(self):
        grants = ("A + requires(intellect)", "B - mind(word)")
        for trial in ((), grants[:1], grants[1:]):
            self.assertEqual(answers(HEALING, *trial), ("open", "open", "open"))
        self.assertEqual(answers(HEALING, *grants), ("open", "open", "opposed"))

    def test_article_identifies_checked_boundary(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        _, namespace, body = module.read_text(encoding="utf-8").partition(
            "module DenialObservation where")
        self.assertTrue(namespace)
        article = guide.read_text(encoding="utf-8")
        for name in ("titleDenial", "noPositivePredictor", "noHealingPredictor"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"[DenialObservation.{name}](../../agda/Pooling.agda)", article)
