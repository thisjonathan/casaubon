"""Does a match between two Babel reports have two independent suppliers?"""
import unittest

from casaubon import plurals


class BabelReportTests(unittest.TestCase):
    def test_matches_and_sources(self):
        reports = getattr(plurals, "babel_reports", None)
        trial = getattr(plurals, "babel_report_supports", None)
        self.assertTrue(callable(reports), "babel_reports")
        self.assertTrue(callable(trial), "babel_report_supports")
        voices = reports()
        basis = trial()
        julian, target = voices["Julian"], voices["target"]
        self.assertEqual(julian, {"resemblance", "character_difference"})
        self.assertEqual(target, {"equal_honour", "moral_corruption"})
        topics = {"rank", "character"}

        def answers(rows, permissions):
            given = rows | permissions
            return {q for q, routes in basis.requirements.items()
                    if any(route <= given for route in routes)}

        rank, character = "identify_rank", "identify_character"
        for permissions, expected in (
            (set(), set()),
            ({rank}, {"equal_honour"}),
            ({character}, {"moral_corruption"}),
            ({rank, character}, target),
        ):
            with self.subTest(permissions=permissions):
                common = answers(julian, permissions) & answers(target, permissions)
                self.assertEqual(common - permissions, topics | expected)
                matched = common & target

                # Only now group reports by independently retainable source.
                shared = julian | target
                for sources, counts in (
                    ([julian, target], {"equal_honour": 2, "moral_corruption": 2}),
                    ([shared], {"equal_honour": 1, "moral_corruption": 1}),
                    ([shared, {"character_difference"}],
                     {"equal_honour": 1, "moral_corruption": 2}),
                ):
                    suppliers = [answers(source, permissions) for source in sources]
                    self.assertEqual(
                        {q: sum(q in row for row in suppliers) for q in matched},
                        {q: counts[q] for q in expected})
