"""What survives if we withhold a clause of the Flight paraphrase?"""
from dataclasses import replace
import unittest


class FlightTests(unittest.TestCase):
    def setUp(self):
        from casaubon import plurals

        report = getattr(plurals, "flight_report", None)
        self.assertTrue(callable(report), "flight_report")
        self.report = report()
        self.assertTrue(callable(getattr(self.report, "component_assignments", None)))

    def test_withhold_article_then_singleton(self):
        from casaubon import plurals

        scene = plurals.readings()["Flight 68–72"].relations
        self.assertEqual(scene["addresses"], {("God", "powers")})
        self.assertEqual(scene["delegates"], {("God", "powers", "mortal part")})
        self.assertEqual(scene["makes"], {("God", "rational part"), ("powers", "mortal part")})
        self.assertEqual(self.report.rows, {
            ("God", "formation", "rational part", "composite human"),
            ("powers", "formation", "mortal part", "composite human"),
        })
        self.assertTrue(self.report.article)
        without_article = replace(self.report, article=False)
        self.assertFalse(without_article.article)
        for report in (self.report, without_article):
            self.assertTrue(report.composite_plural)
            self.assertTrue(report.intellect_singleton)
            reduced = replace(report, intellect_singleton=False)
            self.assertFalse(reduced.intellect_singleton)
            self.assertTrue(reduced.composite_plural)
            self.assertEqual(reduced.rows, self.report.rows)
            self.assertEqual({len(i) for r, i in reduced.component_assignments()}, {1, 2})

    def test_complete_maker_sets_from_components_only(self):
        one = frozenset({"God"})
        both = one | {"powers"}
        cases = {
            (False, False): {(one, one), (one, both), (both, one), (both, both)},
            (False, True): {(one, one), (both, both)},
            (True, False): {(one, one), (one, both)},
            (True, True): {(one, one)},
        }
        for (exclusive, transfer), expected in cases.items():
            with self.subTest(exclusive=exclusive, transfer=transfer):
                pairs = self.report.component_assignments(exclusive=exclusive, transfer=transfer)
                self.assertEqual(pairs, expected)
                self.assertEqual(all(i == one for r, i in pairs), exclusive and transfer)

    def test_direction_of_maker_transfer(self):
        from inspect import signature

        parameters = signature(self.report.component_assignments).parameters
        self.assertIn("rational_subset_intellect", parameters)
        self.assertIn("intellect_subset_rational", parameters)
        one = frozenset({"God"})
        both = one | {"powers"}
        withheld = replace(self.report, article=False, composite_plural=False,
                           intellect_singleton=False)
        for report in (self.report, withheld):
            assignments = report.component_assignments
            self.assertEqual(assignments(rational_subset_intellect=True),
                             {(one, one), (one, both), (both, both)})
            self.assertEqual(assignments(exclusive=True, rational_subset_intellect=True),
                             {(one, one), (one, both)})
            self.assertEqual(assignments(intellect_subset_rational=True),
                             {(one, one), (both, one), (both, both)})
            self.assertEqual(assignments(exclusive=True, intellect_subset_rational=True),
                             {(one, one)})
            self.assertEqual(assignments(rational_subset_intellect=True,
                                         intellect_subset_rational=True),
                             assignments(transfer=True))

    def test_positive_co_maker_constrains_the_same_formation(self):
        rational = next(row for row in self.report.rows if row.component == "rational part")
        extra = rational._replace(actor="powers")
        shared = replace(self.report, rows=self.report.rows | {extra})
        both = frozenset({"God", "powers"})
        self.assertEqual(shared.component_assignments(transfer=True), {(both, both)})
        self.assertEqual(shared.component_assignments(exclusive=True), set())
        later = replace(self.report, rows=self.report.rows | {extra._replace(occasion="later")})
        self.assertEqual(later.component_assignments(), self.report.component_assignments())
