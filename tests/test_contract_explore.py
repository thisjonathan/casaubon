"""Variable bounds apply to each candidate in the distinguishing search."""

import unittest

from casaubon import explore


class ExploreContractTests(unittest.TestCase):
    def test_over_bound_candidate_does_not_hide_a_ground_fact(self):
        self.assertTrue(hasattr(explore, "distinguish"))
        left = explore.Model((0, 1), {"P": {(0,), (1,)}}, {"c": 1})
        right = explore.Model((2,), {"P": set()}, {"c": 2}, arities={"P": 1})

        # Vertex order puts P(x) before P(c). Skip P(x), but charge its step.
        def search(limit):
            return explore.distinguish(left, right, max_atoms=1, max_variables=0,
                                       limit=limit)

        result = search(3)
        self.assertEqual(result.status, "found")
        self.assertEqual((result.side, result.atoms), ("left", (("P", ("c",)),)))
        self.assertEqual((result.witness, result.failed_maps), ((), 1))

        # Two candidates consume the budget before the sole empty assignment.
        self.assertEqual(search(2).status, "truncated")
