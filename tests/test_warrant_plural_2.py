"""Which outsiders could act at Babel under each proposed reading?"""
from itertools import product
import unittest

from casaubon import plurals
from casaubon.theory import residual


def assignments(given):
    """One outsider, with internal address fixed. Anyone needed takes part."""
    return {
        (a, e, n) for a, e, n in product((False, True), repeat=3)
        if (not n or e)
        and ("exhaustive_address" not in given or not a)
        and ("sufficient" not in given or not n)
        and ("addressees_execute" not in given or not a or e)
        and ("executors_addressed" not in given or not e or a)
        and ("executors_needed" not in given or not e or n)
    }


class BabelTests(unittest.TestCase):
    def test_address_and_execution(self):
        trial = getattr(plurals, "babel_supports", None)
        self.assertTrue(callable(trial), "babel_supports")
        basis = trial()

        def missing(question, given):
            return residual(basis.requirements[question], given)

        baseline = {"trinitarian", "hinders_building", "equal_honour"}
        reduced = baseline - {"equal_honour"}
        proved = {frozenset()}
        for given in (baseline, reduced):
            self.assertEqual(missing("moral_gap", given), proved)
            self.assertEqual(missing("internal_address", given), proved)
        self.assertEqual(missing("rank_rebuttal", baseline), proved)
        self.assertEqual(missing("rank_rebuttal", reduced), {frozenset({"equal_honour"})})
        self.assertEqual(basis.requirements["moral_gap"], {frozenset({"hinders_building"})})
        self.assertEqual(basis.requirements["no_outside_execution"], {
            frozenset({"trinitarian", "exhaustive_address", "executors_addressed"}),
            frozenset({"sufficient", "executors_needed"}),
        })

        fixed = reduced | {"exhaustive_address", "sufficient"}
        # The converse has a real effect when outside address is possible.
        open_address = fixed - {"exhaustive_address"}
        self.assertEqual(assignments(open_address) - assignments(open_address | {"addressees_execute"}),
                         {(True, False, False)})
        self.assertEqual(missing("no_outside_address", fixed), proved)
        self.assertEqual(missing("no_outside_execution", fixed),
                         {frozenset({"executors_addressed"}), frozenset({"executors_needed"})})
        both = {(False, False, False), (False, True, False)}
        alone = {(False, False, False)}
        for policy, expected in ((set(), both), ({"addressees_execute"}, both),
                                 ({"executors_addressed"}, alone), ({"executors_needed"}, alone)):
            with self.subTest(policy=policy):
                given = fixed | policy
                rows = assignments(given)
                self.assertEqual(rows, expected)
                self.assertEqual(missing("no_outside_execution", given) == proved,
                                 all(not e for _, e, _ in rows))
