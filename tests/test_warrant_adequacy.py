"""A pair of answers in a discussion need not occur in one reply."""
import unittest

from casaubon import plurals
from casaubon.theory import audit, closure


class ReplyTests(unittest.TestCase):
    def setUp(self):
        for name in ("creation_replies", "adequacy_rules"):
            self.assertTrue(callable(getattr(plurals, name, None)), name)
        self.replies = plurals.creation_replies()
        self.rules = plurals.adequacy_rules(allow_later_generation=True)

    def test_two_audiences(self):
        turns = self.replies["Genesis Rabbah 8.9"]
        self.assertEqual(turns, {
            "visitors": {"cites_1_27", "singular_possessive"},
            "students": {"first_pair_distinguished", "later_man_woman_presence"},
        })
        visitors, students = turns["visitors"], turns["students"]
        first = closure(visitors, self.rules)
        second = closure(students, self.rules)
        self.assertEqual(first - visitors, {"rebuttal"})
        self.assertEqual(second - students, {"explanation"})
        pool = closure(visitors | students, self.rules)
        self.assertEqual(pool - (first | second), {"both_tasks"})
        self.assertEqual(audit(turns, self.rules)["together"].counterexample,
                         ("visitors", "students"))
        # Give the visitors the second answer too. The pool stays fixed.
        trial = {"visitors": visitors | students, "students": students}
        self.assertEqual(closure(trial["visitors"], self.rules), pool)
        self.assertIsNone(audit(trial, self.rules)["together"].counterexample)

    def test_scope_and_independent_control(self):
        strict = plurals.adequacy_rules(allow_later_generation=False)
        turns = self.replies["Genesis Rabbah 8.9"]
        pooled = turns["visitors"] | turns["students"]
        self.assertEqual(closure(pooled, strict) - pooled, {"rebuttal"})
        self.assertEqual(closure(turns["students"], strict), turns["students"])
        for withheld in turns["students"]:
            reduced = pooled - {withheld}
            self.assertEqual(closure(reduced, self.rules) - reduced, {"rebuttal"})
        # The possessive is recorded, but the test tracks the cited verb.
        without_verb = pooled - {"cites_1_27"}
        self.assertEqual(closure(without_verb, self.rules) - without_verb, {"explanation"})

        control = self.replies["Sanhedrin 38b"]
        self.assertEqual(control, {
            "objection": {"cites_1_27"}, "why_plural": {"household_consultation"},
        })
        for rules in (strict, self.rules):
            reply, reason = control["objection"], control["why_plural"]
            self.assertEqual(closure(reply, rules) - reply, {"rebuttal"})
            self.assertEqual(closure(reason, rules) - reason, {"explanation"})
            self.assertEqual(closure(reply | reason, rules) - (reply | reason),
                             {"rebuttal", "explanation", "both_tasks"})
