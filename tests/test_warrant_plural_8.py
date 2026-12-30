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

    def split_generation(self):
        turns = self.replies[self.midrash]
        turns["students"].remove("first_pair_distinguished")
        turns["visitors"].add("first_pair_distinguished")

    def test_redistribution_preserves_comparison(self):
        original = self.compare(self.replies, allow_later_generation=True)
        self.split_generation()
        trial = self.compare(self.replies, allow_later_generation=True)
        self.assertEqual(trial.reasons, original.reasons)
        self.assertEqual(trial.witnesses, original.witnesses)
        for exclusive in (False, True):
            self.assertEqual(trial.assignments(exclusive=exclusive),
                             original.assignments(exclusive=exclusive))
        self.assertTrue(hasattr(original, "reply_sets"), "reply_sets")
        self.assertEqual(original.reply_sets, {
            self.midrash: {self.generation: {frozenset({"students"})}},
            self.talmud: {self.household: {frozenset({"why_plural"})}},
        })
        self.assertEqual(trial.reply_sets, {
            self.midrash: {self.generation: {frozenset({"visitors", "students"})}},
            self.talmud: original.reply_sets[self.talmud],
        })

    def test_independent_consultation_does_not_hide_distributed_generation(self):
        self.split_generation()
        self.replies[self.midrash]["students"].update(self.household)
        allowed = self.compare(self.replies, allow_later_generation=True)
        strict = self.compare(self.replies, allow_later_generation=False)
        self.assertTrue(hasattr(allowed, "reply_sets"), "reply_sets")
        consultation = {self.household: {frozenset({"students"})}}
        self.assertEqual(allowed.reply_sets[self.midrash], {
            **consultation, self.generation: {frozenset({"visitors", "students"})},
        })
        self.assertEqual(strict.reply_sets, {
            self.midrash: consultation,
            self.talmud: {self.household: {frozenset({"why_plural"})}},
        })
        self.assertEqual(allowed.reply_sets[self.talmud], strict.reply_sets[self.talmud])

    def test_incomparable_reply_sets_of_different_sizes(self):
        self.split_generation()
        self.replies[self.midrash]["additional"] = set(self.generation)
        result = self.compare(self.replies, allow_later_generation=True)
        self.assertTrue(hasattr(result, "reply_sets"), "reply_sets")
        self.assertEqual(result.reply_sets[self.midrash][self.generation], {
            frozenset({"additional"}), frozenset({"visitors", "students"}),
        })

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
