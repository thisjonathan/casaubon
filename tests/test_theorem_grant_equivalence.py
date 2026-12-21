"""Compare signed transports with verdicts on the crucifixion fragment."""
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon.dialogue import close, run, status


ROOT = Path(__file__).resolve().parents[1]
EVENT = "suffered(word,human)"
CROSS = "crucified(word,human)"
DENIAL = "!" + EVENT


class GrantEquivalenceTests(unittest.TestCase):
    def test_local_and_global_agreement(self):
        # Independent closure for this slice. Only cross can fire.
        atoms = (CROSS, EVENT, DENIAL)
        contexts = {}
        for size in range(len(atoms) + 1):
            for grants in combinations(atoms, size):
                expected = set(grants)
                if CROSS in grants:
                    expected.add(EVENT)
                known = close(local=dict.fromkeys(grants, "A"))
                self.assertEqual(set(known), expected)
                contexts[grants] = expected, status(known, EVENT)

        agreements = different_closures = 0
        for (left, v), (right, w) in product(contexts.values(), repeat=2):
            forward = left & {EVENT, DENIAL} <= right
            backward = right & {EVENT, DENIAL} <= left
            self.assertEqual(v == w, forward and backward)
            if v == w:
                agreements += 1
                different_closures += left != right
        self.assertEqual((agreements, different_closures), (20, 8))

        # The event alone cannot recover its cause. A new denial breaks
        # even local agreement while preserving every old derivation.
        letter, inferred = contexts[(CROSS,)]
        concession, direct = contexts[(EVENT,)]
        challenged, clash = contexts[(CROSS, DENIAL)]
        self.assertEqual(inferred, direct)
        self.assertEqual(letter - concession, {CROSS})
        self.assertLess(letter, challenged)
        self.assertEqual((inferred, clash), ("supported", "both"))

    def test_theorem_and_article(self):
        module = ROOT / "agda/StatusLaws.agda"
        article = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(article.is_file())
        _, marker, body = module.read_text(encoding="utf-8").partition(
            "module GrantEquivalence where")
        self.assertTrue(marker)
        guide = article.read_text(encoding="utf-8")
        for name in ("transfer", "recoverMaps", "sameVerdict", "allQuestions"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`GrantEquivalence.{name}`", guide)
        self.assertIn("letters-agree = GrantEquivalence.allQuestions", guide)
        self.assertIn("Letters.replace-book (Semantics.preserve Letters.leo-model)", guide)

        trial = ["use none", "A uses Leo28", f"B + {EVENT}",
                 f"A ? {EVENT}", f"B ? {EVENT}", f"A ? {CROSS}", f"B ? {CROSS}"]
        self.assertIn("\n".join(trial), guide)
        for moves, expected in ((trial, ["open", "supported", "supported", "supported", "open"]),
                                (trial[:3] + trial[5:], ["open", "supported", "open"])):
            self.assertEqual([row[3] for row in run(moves, quiet=True).samples], expected)
