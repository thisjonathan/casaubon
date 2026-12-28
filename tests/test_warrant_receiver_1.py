"""Does the power of the command reach the hand independently of the possessive?"""
import unittest

from casaubon import reception as r


class CooperationTests(unittest.TestCase):
    human = "essential-is-human"
    cooperation = "union-conveys-command-power"

    def test_existing_readings_withhold_cooperation(self):
        self.assertEqual(set(r.BRIDGES), {
            "essential-is-divine", "lesson-as-referent", "power-as-referent", "broad-exclusion",
        })
        self.assertEqual(set(r.TRIAL_BRIDGES), set(r.BRIDGES) | {self.human, "iron-identifies-power"})
        for trial in (False, True):
            with self.assertRaises(ValueError):
                r.read("op7", trial=trial, bridges={self.cooperation})
        self.assertEqual(r.read("op7", trial=True, bridges={self.human})["divine-both"], "open")
        for claim in ("divine-both", "divine-referent"):
            self.assertEqual(r.unopposed_bridges(claim, trial=True, given={self.human}), set())

    def test_cooperation_is_independent_of_the_assignment(self):
        self.assertTrue(hasattr(r, "COOPERATION_TRIAL"))
        trial = r.COOPERATION_TRIAL
        choices = {self.human, self.cooperation}
        self.assertEqual(r.read("op7", trial=trial, bridges={self.human}),
                         r.read("op7", trial=True, bridges={self.human}))
        self.assertEqual(r.read("op7", trial=trial, bridges=choices), {
            "life-by-touch": "supported", "human-activity": "supported",
            "shows-union": "supported", "flesh-essential": "supported",
            "divine-both": "supported", "divine-referent": "open", "union-referent": "open",
        })
        for missing in ("coworker", "division"):
            result = r.read("op7", trial=trial, bridges=choices, omit={missing})
            self.assertEqual(result["divine-both"], "open")
        alone = r.read("op7", trial=trial, bridges={self.cooperation}, omit={"union", "restriction"})
        self.assertEqual(alone["divine-both"], "supported")
        self.assertEqual(alone["flesh-essential"], "open")
        with self.assertRaises(ValueError):
            r.read("op7", trial=trial, bridges=choices | {"essential-is-divine"})

    def test_four_work_completions_with_bodily_assignment_fixed(self):
        self.assertTrue(hasattr(r, "COOPERATION_TRIAL"))
        trial = r.COOPERATION_TRIAL
        efficacy = frozenset({self.cooperation, "iron-identifies-power"})
        for claim, need in (("divine-both", efficacy),
                            ("divine-referent", efficacy | {"power-as-referent"})):
            for complete in (r.common_bridges, r.unopposed_bridges):
                self.assertEqual(complete(claim, trial=trial, given={self.human}), {need})
            for act in r.acts():
                result = r.read(act, trial=trial, bridges=need | {self.human})
                self.assertEqual(result[claim], "supported")
        opposed = efficacy | {self.human, "power-as-referent", "broad-exclusion"}
        self.assertEqual(r.read("op7", trial=trial, bridges=opposed)["divine-referent"], "both")
        self.assertEqual(r.unopposed_bridges("divine-referent", trial=trial,
                                             given={self.human}, admissible=[opposed]), set())
