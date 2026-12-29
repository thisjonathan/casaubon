"""Which explanation of Genesis 1:26 survives keeping Adam's formation distinct?"""
import unittest

from casaubon import plurals


class SamlaiTests(unittest.TestCase):
    def test_occasion_of_generation(self):
        supports = getattr(plurals, "samlai_supports", None)
        responses = getattr(plurals, "samlai_responses", None)
        self.assertTrue(callable(supports), "samlai_supports")
        self.assertTrue(callable(responses), "samlai_responses")

        turns = plurals.creation_replies()["Genesis Rabbah 8.9"]
        visitors, students = turns["visitors"], turns["students"]
        prospective = {"anticipate_generation"}
        transpose = {"transpose_to_adam"}
        basis = supports()
        questions = ("rebuttal", "later_generation", "adam_participation", "explanation")

        def check(given, expected, retained):
            self.assertEqual(responses(given), (expected, retained))
            for inputs, answers in ((given, expected), (given - transpose, retained)):
                # Missing support leaves both signs open in this fragment.
                report = basis.report(inputs, questions)
                self.assertEqual(tuple((frozenset() in yes, frozenset() in no)
                                       for yes, no in report),
                                 tuple((q in answers, False) for q in questions))

        for first, rebuttal in ((visitors, {"rebuttal"}), (set(), set())):
            for permissions in (set(), prospective, transpose, prospective | transpose):
                check(first | permissions, rebuttal, rebuttal)

            record = first | students
            later = rebuttal | {"later_generation"}
            explained = later | {"explanation"}
            both = explained | {"adam_participation"}
            check(record, later, later)
            check(record | prospective, explained, explained)
            check(record | transpose, both, later)
            check(record | transpose | prospective, both, explained)
            for missing in students:
                check((record - {missing}) | transpose | prospective, rebuttal, rebuttal)
