"""Budget limits still matter when hypothetical grants are free."""
import unittest

from casaubon.completions import analyze


class CompletionContractTests(unittest.TestCase):
    def test_zero_cost_at_cutoff_leaves_an_unseen_tie(self):
        # The two Nestorius routes in docs/completions/README.md.
        birth = "born(word,mary,human)"
        pair = ["born(child,mary,human)", "sameperson(child,word)"]
        candidates = [birth, *pair]

        def search(limit):
            return analyze("theotokos(mary)", candidates, docs=["Nestorius"],
                           costs=dict.fromkeys(candidates, 0), max_checks=limit)

        partial = search(2)
        self.assertEqual([s["add"] for s in partial["solutions"]], [[birth]])
        self.assertEqual(partial["best_cost"], 0)
        self.assertTrue(partial["truncated"])
        self.assertFalse(partial["optimality_proven"])

        complete = search(7)
        self.assertEqual([(s["add"], s["cost"]) for s in complete["solutions"]],
                         [([birth], 0), (pair, 0)])
        self.assertTrue(complete["optimality_proven"])
