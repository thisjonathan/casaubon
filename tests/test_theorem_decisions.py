"""Check the two decisions in a finite model and in a trial reading of Leo."""
import unittest
from itertools import product
from pathlib import Path

from casaubon.dialogue import close, run, status


ROOT = Path(__file__).resolve().parents[1]


class VerdictDecisionTests(unittest.TestCase):
    def test_one_decision_can_leave_the_other_pending(self):
        # Upward-closed truth sets on two worlds, earlier < later.
        worlds = {0, 1}
        values = (set(), {1}, worlds)

        def neg(p):
            return {i for i in worlds if all(j < i for j in p)}

        for p, q in product(values, repeat=2):
            with self.subTest(p=p, q=q):
                certificates = (p & neg(q), neg(p) & q, neg(p) & neg(q), p & q)
                decisions = (p | neg(p)) & (q | neg(q))
                self.assertEqual(set().union(*certificates), decisions)
                for i in worlds:
                    self.assertEqual(sum(i in v for v in certificates), int(i in decisions))

        # Affirmation impossible, denial true only later. No verdict yet.
        self.assertEqual(neg(set()), worlds)
        self.assertEqual({1} | neg({1}), {1})

    def test_article_and_trial(self):
        module = ROOT / "agda/StatusLaws.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        _, namespace, body = module.read_text(encoding="utf-8").partition(
            "module VerdictDecisions where")
        self.assertTrue(namespace)
        article = guide.read_text(encoding="utf-8")
        for name in ("toCertificate", "fromCertificate", "agrees", "roundTrip",
                     "decideGrant", "trialCertificate"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`VerdictDecisions.{name}`", article)

        question = "suffered(word,divine)"
        query = f"A ? {question}"
        trial = ["use Leo28", query, f"A - {question}", query]
        self.assertIn("\n".join(trial), article)
        for lines, expected in ((trial, ["open", "open", "opposed"]),
                                (trial[:2] + trial[3:], ["open", "open"])):
            samples = run(lines, quiet=True).samples
            self.assertEqual([row[3] for row in samples], expected)

    def test_four_sign_pairs(self):
        question = "suffered(word,divine)"
        denial = "!" + question
        signs = {"open": (False, False), "opposed": (False, True),
                 "supported": (True, False), "both": (True, True)}
        for verdict, pair in signs.items():
            grants = {s: "A" for s, include in zip((question, denial), pair) if include}
            facts = close(("Leo28",), grants)
            observed = status(facts, question)
            self.assertEqual(observed, verdict)
            self.assertEqual(signs[observed], (question in facts, denial in facts))
