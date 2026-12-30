"""Does a match between two Babel reports have two independent suppliers?"""
import unittest

from casaubon import plurals


class BabelReportTests(unittest.TestCase):
    def test_second_supplier_after_withdrawing_julian(self):
        permissions = {"identify_rank", "identify_character"}
        rows = plurals.babel_reports()
        sources = {"IV.15": rows["target"], "X": {"character_difference"}}
        trial = plurals.compare_babel_sources(sources, permissions)
        self.assertEqual(trial.suppliers["moral_corruption"], {"IV.15", "X"})
        self.assertEqual(trial.suppliers["equal_honour"], {"IV.15"})
        self.assertFalse(trial.witnesses["Julian"])

    def test_fixed_reconstruction_across_genealogies(self):
        sources = {"X": {"resemblance", "character_difference"},
                   "Y": {"equal_honour", "moral_corruption"}, "A": {"resemblance"}}
        xr, xc = ("X", "resemblance"), ("X", "character_difference")
        ye, ym = ("Y", "equal_honour"), ("Y", "moral_corruption")
        ar, br = ("A", "resemblance"), ("B", "resemblance")
        separate = {xr: "x", ar: "a", xc: "diversity", ye: "excerpt", ym: "decline"}
        first = separate | {xr: "excerpt"}
        second = separate | {ar: "excerpt"}
        accounts = {"first": first, "second": second}

        def using(line):
            return {(frozenset({line, xc}), frozenset({ye, ym}))}

        trial = plurals.compare_babel_sources(sources, set())
        self.assertEqual(trial.origin_disjoint_pairs(first), using(ar))
        self.assertEqual(trial.origin_disjoint_pairs(second), using(xr))
        fixed = getattr(trial, "fixed_origin_pairs", None)
        self.assertTrue(callable(fixed), "fixed_origin_pairs")
        with self.assertRaises(ValueError):
            fixed({})
        with self.assertRaises(ValueError):
            fixed(accounts | {"incomplete": {}})
        self.assertEqual(fixed({"separate": separate}), (using(ar) | using(xr), ()))
        self.assertEqual(fixed({"separate": separate, "shared": first | {ar: "excerpt"}}),
                         (set(), ("shared",)))

        for permissions in (set(), {"identify_rank"}, {"identify_character"},
                            {"identify_rank", "identify_character"}):
            with self.subTest(permissions=permissions):
                fixed = plurals.compare_babel_sources(sources, permissions).fixed_origin_pairs
                self.assertEqual(fixed({"first": first}), (using(ar), ()))
                self.assertEqual(fixed({"second": second}), (using(xr), ()))
                self.assertEqual(fixed(accounts), (set(), ("first", "second")))
                self.assertEqual(fixed(accounts | {"separate": separate}),
                                 (set(), ("first", "second")))
                # X shares with Y and with A in different accounts only.
                self.assertEqual(fixed({"first": first, "other": separate | {xr: "a"}}),
                                 (using(ar), ()))
                extra = plurals.compare_babel_sources(dict(sources, B={"resemblance"}), permissions)
                extended = {name: origins | {br: "b"} for name, origins in accounts.items()}
                self.assertEqual(extra.fixed_origin_pairs(extended), (using(br), ()))

    def test_transmission_of_individual_lines(self):
        sources = {"X": {"resemblance", "character_difference"},
                   "Y": {"equal_honour", "moral_corruption"}}
        xr, xc = ("X", "resemblance"), ("X", "character_difference")
        ye, ym = ("Y", "equal_honour"), ("Y", "moral_corruption")
        ar = ("A", "resemblance")
        origins = {xr: "excerpt", xc: "diversity", ye: "excerpt", ym: "decline"}
        x, y = frozenset({"X"}), frozenset({"Y"})
        right = frozenset({ye, ym})
        self.assertTrue(callable(getattr(plurals.BabelComparison, "origin_disjoint_pairs", None)),
                        "origin_disjoint_pairs")
        for permissions in (set(), {"identify_rank"}, {"identify_character"},
                            {"identify_rank", "identify_character"}):
            with self.subTest(permissions=permissions):
                intact = plurals.compare_babel_sources(sources, permissions)
                compare = intact.origin_disjoint_pairs
                self.assertEqual(intact.disjoint_pairs, {(x, y)})
                self.assertEqual(compare(origins), set())
                self.assertEqual(compare(origins | {xr: "independent"}),
                                 {(frozenset({xr, xc}), right)})
                with self.assertRaises(ValueError):
                    compare({})
                with self.assertRaises(ValueError):
                    compare(origins | {ar: "independent"})

                extra = plurals.compare_babel_sources(
                    dict(sources, A={"resemblance"}), permissions)
                self.assertEqual(extra.covers, {"Julian": {x}, "target": {y}})
                self.assertEqual(extra.disjoint_pairs, {(x, y)})
                self.assertEqual(extra.origin_disjoint_pairs(origins | {ar: "independent"}),
                                 {(frozenset({ar, xc}), right)})
                self.assertEqual(extra.origin_disjoint_pairs(origins | {ar: "excerpt"}), set())

        # A single compilation can preserve lines of distinct origin.
        single = plurals.compare_babel_sources({"X": sources["X"] | sources["Y"]}, set())
        target = frozenset(("X", row) for row in sources["Y"])
        self.assertEqual(single.disjoint_pairs, set())
        distinct = {xr: "first", xc: "first"} | dict.fromkeys(target, "second")
        self.assertEqual(single.origin_disjoint_pairs(distinct),
                         {(frozenset({xr, xc}), target)})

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
