"""Which makers count together in Flight 68–72?"""
from dataclasses import replace
import unittest


class FlightCountTests(unittest.TestCase):
    def setUp(self):
        from casaubon import plurals

        report = getattr(plurals, "flight_report", None)
        self.assertTrue(callable(report), "flight_report")
        self.report = report()
        self.assertTrue(callable(getattr(self.report, "trial_maker_count", None)),
                        "FlightReport.trial_maker_count")

    def test_count_by_contributor_or_ultimate_source(self):
        rows = {
            ("God", "formation", "rational part", "composite human"),
            ("powers", "formation", "mortal part", "composite human"),
        }
        for powers, expected in (("powers", 2), ("God", 1)):
            with self.subTest(powers=powers):
                grouping = {"God": "God", "powers": powers}
                self.assertEqual(self.report.trial_maker_count(grouping), expected)
                self.assertEqual(self.report.rows, rows)
                self.assertTrue(self.report.composite_plural)
                self.assertTrue(self.report.intellect_singleton)

    def test_rational_row_alone_does_not_supply_a_count_clause(self):
        rational = next(r for r in self.report.rows if r.component == "rational part")
        shortened = replace(self.report, rows=frozenset({rational}))
        self.assertTrue(shortened.composite_plural)
        self.assertTrue(shortened.intellect_singleton)
        reduced = replace(shortened, article=False, composite_plural=False,
                          intellect_singleton=False)
        self.assertEqual(reduced.trial_maker_count({"God": "God"}), 1)
        self.assertFalse(reduced.composite_plural)
        self.assertFalse(reduced.intellect_singleton)
        self.assertEqual({(len(r), len(i)) for r, i in reduced.component_assignments()},
                         {(1, 1), (1, 2), (2, 1), (2, 2)})

    def test_group_only_contributors_to_this_formation(self):
        row = next(iter(self.report.rows))
        extra = {row._replace(actor="X", occasion="later"),
                 row._replace(actor="Y", whole="another human")}
        report = replace(self.report, rows=self.report.rows | extra)
        self.assertEqual(report.trial_maker_count({"God": "a", "powers": "b"}), 2)
        for grouping in ({"God": "a"}, {"God": "a", "powers": " "}):
            with self.assertRaises(ValueError):
                report.trial_maker_count(grouping)
