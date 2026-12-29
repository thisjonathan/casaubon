"""Do two rebuttals of the same objection share an explanation?"""
import unittest

from casaubon import plurals
from casaubon.theory import closure


class CreationExplanationTests(unittest.TestCase):
    def setUp(self):
        self.compare = getattr(plurals, "creation_explanations", None)
        self.assertTrue(callable(self.compare), "creation_explanations")
        self.replies = plurals.creation_replies()
        self.midrash = "Genesis Rabbah 8.9"
        self.talmud = "Sanhedrin 38b"
        self.generation = frozenset({"first_pair_distinguished", "later_man_woman_presence"})
        self.household = frozenset({"household_consultation"})

    def test_distinct_reasons(self):
        result = self.compare(self.replies, allow_later_generation=True)
        self.assertEqual(result.witnesses, {
            self.midrash: {self.generation}, self.talmud: {self.household},
        })
        self.assertEqual(result.assignments(), {
            frozenset({(self.generation, True), (self.household, True)})})
        self.assertEqual(result.assignments(exclusive=True), set())
        rules = plurals.adequacy_rules(allow_later_generation=True)
        common = set.intersection(*(set.union(*turns.values())
                                    for turns in self.replies.values()))
        self.assertEqual(closure(common, rules), {"cites_1_27", "rebuttal"})

    def test_missing_reason(self):
        result = self.compare(self.replies, allow_later_generation=False)
        self.assertEqual(result.witnesses, {
            self.midrash: set(), self.talmud: {self.household},
        })
        self.assertIsNone(result.assignments())
        self.assertIsNone(result.assignments(exclusive=True))

    def test_substitution_preserves_scores(self):
        rules = plurals.adequacy_rules(allow_later_generation=True)
        tasks = {"rebuttal", "explanation", "both_tasks"}

        def scores():
            return {name: closure(set.union(*turns.values()), rules) & tasks
                    for name, turns in self.replies.items()}

        original = scores()
        self.assertEqual(original, {self.midrash: tasks, self.talmud: tasks})
        self.replies[self.midrash]["students"] = set(self.household)
        self.assertEqual(scores(), original)
        result = self.compare(self.replies, allow_later_generation=True)
        self.assertEqual(result.witnesses, {
            self.midrash: {self.household}, self.talmud: {self.household},
        })
        self.assertEqual(result.assignments(exclusive=True), {
            frozenset({(self.generation, False), (self.household, True)})})
