"""What does fire acting through matter establish in Opusculum 9?"""
import unittest

from casaubon import reception as r


class MediumTests(unittest.TestCase):
    medium = "medium-identifies-power"
    gloss = "retain-op9-gloss"
    power = "power-as-referent"
    iron = "iron-identifies-power"

    def test_existing_trials_keep_the_combined_reading(self):
        self.assertEqual(set(r.COOPERATION_BRIDGES),
                         set(r.TRIAL_BRIDGES) | {"union-conveys-command-power"})
        for trial in (False, True, r.COOPERATION_TRIAL):
            for permission in (self.medium, self.gloss):
                with self.assertRaises(ValueError):
                    r.read("op9", trial=trial, bridges={permission})
            for omit, expected in ((set(), "supported"), ({"divine"}, "open")):
                result = r.read("op9", trial=trial, omit=omit)
                for q in ("life-by-touch", "divine-both", "divine-referent"):
                    self.assertEqual(result[q], expected)

    def test_medium_and_gloss_depend_on_the_same_clause(self):
        self.assertTrue(hasattr(r, "MEDIUM_TRIAL"))
        trial = r.MEDIUM_TRIAL
        for choices, identity, reference in (
            (set(), "open", "open"),
            ({self.power}, "open", "open"),
            ({self.medium}, "supported", "open"),
            ({self.gloss}, "supported", "supported"),
            ({self.medium, self.power}, "supported", "supported"),
        ):
            with self.subTest(choices=choices):
                result = r.read("op9", trial=trial, bridges=choices)
                self.assertEqual(result["life-by-touch"], "supported")
                self.assertEqual(result["human-activity"], "supported")
                self.assertEqual(result["divine-both"], identity)
                self.assertEqual(result["divine-referent"], reference)
        self.assertEqual(r.read("op9", trial=trial, bridges={self.gloss}),
                         r.read("op9", trial=True))
        self.assertEqual(r.read("pyrrhus", trial=trial), r.read("pyrrhus", trial=True))
        both = {self.medium, self.gloss, self.power}
        self.assertEqual(r.read("op9", trial=trial, bridges=both, omit={"divine"}),
                         r.read("op9", trial=True, omit={"divine"}))
        clause = frozenset({"divine"})
        for q, routes in (
            ("life-by-touch", [()]),
            ("divine-both", [(self.medium,), (self.gloss,)]),
            ("divine-referent", [(self.medium, self.power), (self.gloss,)]),
        ):
            self.assertEqual(r.grounds("op9", q, trial=trial),
                             {r.Grounds(clause, frozenset(route)) for route in routes})
            self.assertFalse(r.grounds("op9", q, trial=trial, omit=clause))

    def test_withdrawing_reference_changes_only_the_local_comparison(self):
        self.assertTrue(hasattr(r, "MEDIUM_TRIAL"))

        def signs(act, choices):
            result = r.read(act, trial=r.MEDIUM_TRIAL, bridges=choices)
            return {(q, sign) for q in r.QUESTIONS for sign in ("supported", "opposed")
                    if result[q] in (sign, "both")}

        for given in (set(), {self.iron}, {self.power}, {self.iron, self.power}):
            with self.subTest(given=given):
                medium = signs("op9", given | {self.medium})
                gloss = signs("op9", given | {self.gloss})
                reference = {("divine-referent", "supported")}
                self.assertEqual(gloss - medium, set() if self.power in given else reference)
                self.assertFalse(medium - gloss)
                early = signs("op8", given)
                self.assertEqual(early, signs("op8", given | {self.medium}))
                self.assertEqual(early, signs("op8", given | {self.gloss}))
                self.assertEqual(early & medium, early & gloss)
                self.assertEqual(reference <= early & gloss, given == {self.iron, self.power})
