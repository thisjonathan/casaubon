"""Can the builders benefit without crediting God for the improvement?"""
import unittest

from casaubon import plurals


class CorrectionTests(unittest.TestCase):
    def test_benefit_and_credit_at_babel(self):
        trial = getattr(plurals, "correction_supports", None)
        self.assertTrue(callable(trial), "correction_supports")
        baseline = getattr(plurals, "CORRECTION_BASELINE", None)
        self.assertEqual(baseline, {"correction_can_help", "others_execute",
                                    "preserve_divine_goodness"})
        basis = trial()
        questions = ("possible_benefit", "actual_benefit", "divine_credit")

        def answers(given):
            # An empty outstanding request witnesses the corresponding sign.
            return tuple((frozenset() in yes, frozenset() in no)
                         for yes, no in basis.report(given, questions))

        open_ = (False, False)
        yes = (True, False)
        no = (False, True)
        self.assertEqual(answers(baseline), (open_, open_, open_))
        self.assertEqual(answers(baseline | {"apply_to_babel"}), (yes, open_, open_))
        without_general = baseline - {"correction_can_help"}
        self.assertEqual(answers(without_general | {"apply_to_babel"}), (open_, open_, open_))
        self.assertEqual(answers(baseline | {"credit_good_to_god"}), (open_, open_, open_))

        shared = baseline | {"actual_benefit"}
        self.assertEqual(answers(shared), (yes, yes, open_))
        self.assertEqual(answers(shared | {"executor_only_credit"}), (yes, yes, no))
        self.assertEqual(answers(shared | {"credit_good_to_god"}), (yes, yes, yes))
        self.assertEqual(answers(shared | {"executor_only_credit", "credit_good_to_god"}),
                         (yes, yes, (True, True)))

        # Even a denial of credit supplies neither sign of actual benefit.
        exclusive = baseline | {"executor_only_credit"}
        self.assertEqual(answers(exclusive), (open_, open_, no))
        self.assertEqual(answers(exclusive - {"others_execute"}), (open_, open_, open_))
        self.assertEqual(answers(baseline | {"delegation_excludes_benefit"}),
                         (open_, no, open_))

    def test_withdraw_improvement_at_babel(self):
        responses = getattr(plurals, "correction_responses", None)
        self.assertTrue(callable(responses), "correction_responses")
        ak = {"actual_benefit", "credit_good_to_god"}
        lak = ak | {"apply_to_babel"}
        lax = (lak - {"credit_good_to_god"}) | {"executor_only_credit"}

        benefit = {"possible_benefit", "actual_benefit"}
        credited = benefit | {"divine_credit"}
        self.assertEqual(responses(ak), (credited, set()))
        self.assertEqual(responses(lak), (credited, {"possible_benefit"}))
        self.assertEqual(responses(lax), (benefit | {"!divine_credit"},
                                          {"possible_benefit", "!divine_credit"}))

        # The earlier denial concerns need for the very work entrusted.
        scene = plurals.readings()["Confusion 175"]
        self.assertEqual(plurals.assess_need(scene),
                         {("Father", "powers", "entrusted work"): "counterexample"})
