"""Can one decision on verse profiles reproduce both Sanhedrin citations?"""
from dataclasses import replace
import unittest


class CitationTests(unittest.TestCase):
    def setUp(self):
        from casaubon import plurals

        self.compare = getattr(plurals, "compare_citations", None)
        self.assertTrue(callable(self.compare), "compare_citations")
        choices = plurals.verse_choices()
        self.creation = choices["Sanhedrin 38b", 1]
        self.babel = choices["Sanhedrin 38b", 11]

    def test_coverage_and_exact_selection(self):
        result = self.compare(self.creation, self.babel)
        self.assertIs(result.nearby_covers, True)
        self.assertCountEqual(result.conflict, [(1, 27), (11, 8)])
        for row in (self.creation, self.babel):
            self.assertEqual(self.compare(row).conflict, ())

        trial = self.compare(self.creation, replace(self.babel, cited=8))
        self.assertEqual(trial.conflict, ())
        self.assertIs(trial.nearby_covers, True)
        self.assertEqual(self.babel.cited, 5)
        distant = replace(self.babel, plural=8)
        self.assertIs(self.compare(self.creation, distant).nearby_covers, False)

    def test_missing_citation_imposes_no_constraint(self):
        missing = replace(self.babel, cited=None)
        self.assertEqual(self.compare(self.creation, missing), self.compare(self.creation))
        self.assertIsNone(self.compare(missing).nearby_covers)
        self.assertIsNone(self.compare(missing).conflict)
        with self.assertRaises(ValueError):
            self.compare(replace(self.babel, cited=9))
        with self.assertRaises(ValueError):
            self.compare(self.babel, replace(self.babel, cited=8))

    def test_incomplete_profiles_still_allow_distance_checks(self):
        for row in (replace(self.babel, verb=None),
                    replace(self.babel, singulars={5: "descend", 8: None})):
            with self.subTest(row=row):
                result = self.compare(self.creation, row)
                self.assertIsNone(result.conflict)
                self.assertIs(result.nearby_covers, True)

        # Losing the gloss of 11:5 leaves both sides of the conflict intact.
        row = replace(self.babel, singulars={5: None, 8: "scatter"})
        self.assertIsNone(self.compare(row).conflict)
        self.assertEqual(self.compare(self.creation, row),
                         self.compare(self.creation, self.babel))
