"""Compare both verbs of the Babel invitation without changing the citation."""
from dataclasses import replace
import inspect
import unittest


class BabelVerbTests(unittest.TestCase):
    def setUp(self):
        from casaubon import plurals

        self.assertIn("extra_verbs", inspect.signature(plurals.assess_verse).parameters)
        self.assess = plurals.assess_verse
        self.choices = plurals.verse_choices
        self.key = ("Sanhedrin 38b", 11)
        self.row = self.choices()[self.key]

    def test_inventory_and_verb_trials_are_independent(self):
        self.assertEqual(self.row.singulars, {5: "descend", 8: "scatter"})
        extra = ("confound",)
        with self.assertRaises(ValueError):
            self.assess(replace(self.row, cited=9), extra_verbs=extra)
        self.assertIsNone(self.assess(replace(self.row, cited=None), extra_verbs=extra))

        trial = replace(self.row, singulars={**self.row.singulars, 9: "confound"})
        results = {}
        for verse, first, either in ((5, True, True), (8, False, False), (9, False, True)):
            choice = replace(trial, cited=verse)
            self.assertIs(self.assess(choice).same_verb, first, verse)
            results[verse] = self.assess(choice, extra_verbs=extra)
            self.assertIs(results[verse].same_verb, either, verse)

        self.assertTrue(results[5].nearby and results[9].nearby)
        self.assertFalse(results[5].later)
        self.assertTrue(results[9].later)
        self.assertEqual(self.row.singulars, {5: "descend", 8: "scatter"})
        self.assertEqual((self.row.verb, self.row.cited), ("descend", 5))
        self.assertEqual(self.row, self.choices()[self.key])
        self.assertFalse(self.assess(replace(trial, cited=9)).same_verb)

    def test_missing_gloss_unless_a_known_verb_matches(self):
        self.assertIsNone(self.assess(replace(self.row, cited=8), extra_verbs=(None,)).same_verb)
        self.assertIs(self.assess(self.row, extra_verbs=(None,)).same_verb, True)
        trial = replace(self.row, verb=None, singulars={**self.row.singulars, 9: "confound"})
        extra = ("confound",)
        self.assertIsNone(self.assess(trial, extra_verbs=extra).same_verb)
        match = self.assess(replace(trial, cited=9), extra_verbs=extra)
        self.assertIs(match.same_verb, True)
        missing = replace(trial, singulars={5: None})
        self.assertIsNone(self.assess(missing, extra_verbs=extra).same_verb)
