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

    def test_crossed_sources(self):
        compare = getattr(plurals, "compare_babel_sources", None)
        self.assertTrue(callable(compare), "compare_babel_sources")
        julian = {"resemblance", "character_difference"}
        target = {"equal_honour", "moral_corruption"}
        intact = {"X": julian, "Y": target}
        crossed = {"X": {"resemblance", "moral_corruption"},
                   "Y": {"character_difference", "equal_honour"}}
        rank, character = "identify_rank", "identify_character"
        with self.assertRaises(ValueError):
            compare({"X": {rank}}, set())
        with self.assertRaises(ValueError):
            compare(intact, {"equal_honour"})
        for sources, witnesses in (
            (intact, {"Julian": {"X"}, "target": {"Y"}}),
            (crossed, {"Julian": set(), "target": set()}),
        ):
            provenance = {row: {s for s, rows in sources.items() if row in rows}
                          for row in julian | target}
            for permissions, matches in (
                ({rank, character}, target),
                ({rank}, {"equal_honour"}),
                ({character}, {"moral_corruption"}),
                (set(), set()),
            ):
                with self.subTest(sources=sources, permissions=permissions):
                    result = compare(sources, permissions)
                    self.assertEqual(result.matches, matches)
                    self.assertEqual(result.provenance, provenance)
                    self.assertEqual(result.witnesses, witnesses)
                    self.assertEqual(result.suppliers, {
                        q: {"X", "Y"} if q in matches else provenance[q]
                        for q in target
                    })

    def test_original_report_covers(self):
        compare = getattr(plurals, "compare_babel_sources", None)
        self.assertTrue(callable(compare), "compare_babel_sources")
        crossed = {"X": {"resemblance", "moral_corruption"},
                   "Y": {"character_difference", "equal_honour"}}
        split = {"A": {"resemblance"}, "B": {"character_difference"},
                 "C": {"equal_honour"}, "D": {"moral_corruption"}}
        target = split["C"] | split["D"]
        xy, ab, cd, x = map(frozenset, ("XY", "AB", "CD", "X"))
        rank, character = "identify_rank", "identify_character"
        for sources, left, right, pairs in (
            (crossed, {xy}, {xy}, set()),
            (split, {ab}, {cd}, {(ab, cd)}),
            # Both shortest covers use X. Longer minimal alternatives matter.
            (dict(split, X=set().union(*split.values())), {x, ab}, {x, cd},
             {(x, cd), (ab, x), (ab, cd)}),
            (dict(split, A=set()), set(), {cd}, set()),
            (dict(split, C=set()), {ab}, set(), set()),
        ):
            for permissions, matches in (
                (set(), set()), ({rank}, split["C"]), ({character}, split["D"]),
                ({rank, character}, target),
            ):
                with self.subTest(sources=sources, permissions=permissions):
                    result = compare(sources, permissions)
                    self.assertEqual(len(result), 4)
                    self.assertEqual(result.matches, matches)
                    self.assertEqual(getattr(result, "covers", None),
                                     {"Julian": left, "target": right})
                    self.assertEqual(getattr(result, "disjoint_pairs", None), pairs)
                    self.assertEqual(result.witnesses, {
                        voice: {s for cover in covers if len(cover) == 1 for s in cover}
                        for voice, covers in (("Julian", left), ("target", right))
                    })
