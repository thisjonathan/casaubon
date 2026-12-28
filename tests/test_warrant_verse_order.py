"""Compare the singular actually cited with alternatives in the same scene."""
from dataclasses import replace
import importlib
from importlib.util import find_spec
import unittest


class VerseOrderTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.plurals"))
        model = importlib.import_module("casaubon.plurals")
        for name in ("verse_choices", "assess_verse"):
            self.assertTrue(callable(getattr(model, name, None)), name)
        self.choices = model.verse_choices()
        self.check = model.assess_verse

    def test_citations_and_separate_midrash_control(self):
        # Chapter, proposal, action, available singulars, cited reply.
        creation = (1, 26, "make", {27: "create"}, 27)
        babel = (11, 7, "descend", {5: "descend", 8: "scatter"}, 5)
        for key, expected, scores in (
                (("Sanhedrin 38b", 1), creation, (True, True, False)),
                (("Sanhedrin 38b", 11), babel, (False, True, True)),
                (("Genesis Rabbah 8.9", 1), creation, (True, True, False))):
            with self.subTest(key=key):
                row = self.choices[key]
                self.assertEqual((row.chapter, row.plural, row.verb,
                                  row.singulars, row.cited), expected)
                result = self.check(row)
                self.assertEqual((result.later, result.nearby, result.same_verb), scores)
        self.assertNotIn(("Genesis Rabbah 8.9", 11), self.choices)

    def test_change_only_the_selection(self):
        row = self.choices["Sanhedrin 38b", 11]
        # Independent order check by walking the narrative in verse order.
        following = [v for v in sorted(row.singulars) if v > row.plural]
        self.assertEqual(following, [8])
        self.assertNotIn(row.cited, following)
        alternative = self.check(replace(row, cited=8))
        self.assertTrue(alternative.later)
        self.assertTrue(alternative.nearby)
        self.assertFalse(alternative.same_verb)
        self.assertIsNone(self.check(replace(row, cited=None)))
        self.assertEqual(row.cited, 5)
        with self.assertRaises(ValueError):
            self.check(replace(row, cited=9))  # No such singular in our inventory.

    def test_order_does_not_depend_on_a_verb_gloss(self):
        row = self.choices["Sanhedrin 38b", 11]
        unknown = self.check(replace(row, singulars={5: None, 8: "scatter"}))
        self.assertFalse(unknown.later)
        self.assertTrue(unknown.nearby)
        self.assertIsNone(unknown.same_verb)
        # Constructed boundary control, no attribution to a reader.
        distant = self.check(replace(row, plural=8, singulars={5: "descend"}))
        self.assertFalse(distant.nearby)
        self.assertTrue(distant.same_verb)
