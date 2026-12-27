"""Visit limits for one proper retraction and for complete core reduction."""

import hashlib
from itertools import product
import subprocess
import sys
import unittest

from casaubon import explore


class ExploreCommandTests(unittest.TestCase):
    def invoke(self, *args, module="casaubon.explore"):
        return subprocess.run([sys.executable, "-B", "-m", module, *args],
                              capture_output=True)

    def report(self, *args, module="casaubon.explore"):
        result = self.invoke(*args, module=module)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        return result.stdout

    def test_zero_visits_leave_all_eleven_searches_truncated(self):
        lines = self.report("--limit=0").decode().splitlines()
        self.assertEqual(len(lines), 11)
        titles = [title for title, _ in explore.examples()]
        titles.extend(("abc", "acb", "bac", "bca", "cab", "cba"))
        self.assertEqual(lines, [
            f"{title}    truncated steps=0 pruned=0 retractions=0" for title in titles
        ])

    def test_final_visit_and_independent_alignment_budgets(self):
        for limit, bac_pruned, cab_pruned in ((25, 15, 12), (26, 16, 13)):
            with self.subTest(limit=limit):
                lines = self.report("--limit", str(limit)).decode().splitlines()
                named = ("truncated steps=25 pruned=12 retractions=2" if limit == 25
                         else "complete steps=26 pruned=13 retractions=2, 4 vertices")
                self.assertIn(f"Immediate, named    {named}", lines)
                self.assertEqual(lines[5:], [
                    f"abc    {named}",
                    f"acb    {named}",
                    f"bac    truncated steps={limit} pruned={bac_pruned} retractions=1",
                    "bca    truncated steps=25 pruned=13 retractions=2" if limit == 25
                    else "bca    complete steps=26 pruned=13 retractions=2, 3 vertices",
                    f"cab    truncated steps={limit} pruned={cab_pruned} retractions=2",
                    "cba    complete steps=18 pruned=9 retractions=1, 4 vertices",
                ])

    def test_invalid_arguments_print_no_report(self):
        for args, diagnostic in [
            (("--limit",), b"expected one argument"),
            (("--limit", "-1"), b"nonnegative integer"),
            (("--limit", "0.5"), b"nonnegative integer"),
            (("--bogus",), b"unrecognized arguments: --bogus"),
            (("--limit", "bad", "--bogus"), b"nonnegative integer"),
        ]:
            with self.subTest(args=args):
                result = self.invoke(*args)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(args[0].encode(), result.stderr)
                self.assertIn(diagnostic, result.stderr)
        self.assertIn(b"Immediate, named    complete", self.report("--limit", "26"))

    def test_exhaustive_report_and_package_dispatch(self):
        report = self.report()
        self.assertEqual(len(report), 931)
        self.assertEqual(hashlib.sha256(report).hexdigest(),
                         "af67957b7d4853778fb3cb394026e958b80743f23d48c1252377049f6feea848")
        self.assertEqual(self.report("explore", module="casaubon"), report)
        result = self.invoke("explore", "--limit", "0", module="casaubon")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"unrecognized arguments", result.stderr)


class ProperRetractionSearchTests(unittest.TestCase):
    def test_first_fold_precedes_minimality(self):
        self.assertTrue(callable(getattr(explore, "search_retraction", None)))
        pair = explore.Model((0, 1), {})
        short = explore.search_retraction(pair, limit=2)
        self.assertEqual((short.status, short.steps, short.pruned, short.witness),
                         ("truncated", 2, 0, None))
        found = explore.search_retraction(pair, limit=3)
        self.assertEqual((found.status, found.steps, found.pruned, found.witness),
                         ("found", 3, 0, {0: 0, 1: 0}))
        self.assertTrue(explore.search_core(pair, limit=3).truncated)
        self.assertEqual(explore.search_retraction(pair), found)
        self.assertEqual(explore.search_retraction(pair, limit=None), found)
        self.assertEqual(found.witness, explore.proper_retraction(pair))

    def test_edge_exhausts_on_last_prune(self):
        self.assertTrue(callable(getattr(explore, "search_retraction", None)))
        edge = explore.Model((0, 1), {"E": {(0, 1)}})
        short = explore.search_retraction(edge, limit=4)
        self.assertEqual((short.status, short.steps, short.pruned, short.witness),
                         ("truncated", 4, 1, None))
        done = explore.search_retraction(edge, limit=5)
        self.assertEqual((done.status, done.steps, done.pruned, done.witness),
                         ("exhausted", 5, 2, None))
        self.assertEqual(explore.search_retraction(edge), done)
        self.assertEqual(explore.search_retraction(edge, limit=None), done)
        self.assertEqual(done.witness, explore.proper_retraction(edge))

    def test_limits_and_empty_root(self):
        self.assertTrue(callable(getattr(explore, "search_retraction", None)))
        empty = explore.Model((), {})
        for limit in (-1, False, True, 1.0, "1"):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                explore.search_retraction(empty, limit=limit)
        self.assertEqual(explore.search_retraction(empty, limit=0).status, "truncated")
        self.assertEqual(explore.search_retraction(empty, limit=1).status, "exhausted")


class CoreSearchTests(unittest.TestCase):
    def test_examples_match_exhaustive_cores_and_projections(self):
        self.assertTrue(callable(getattr(explore, "search_core", None)))
        for title, model in explore.examples():
            with self.subTest(title=title):
                expected = explore.core(model)
                full = explore.search_core(model)
                self.assertFalse(full.truncated)
                self.assertEqual(full.result, expected)
                self.assertEqual(explore.search_core(model, limit=full.steps), full)
                short = explore.search_core(model, limit=full.steps - 1)
                self.assertTrue(short.truncated)
                self.assertIsNone(short.result)
                self.assertEqual(short.steps, full.steps - 1)

    def test_named_product_needs_final_minimality_check(self):
        self.assertTrue(callable(getattr(explore, "search_core", None)))
        fork = explore.graph(explore.FORK, named=True)
        chain = explore.graph(explore.CHAIN, named=True)
        model = explore.product(fork, chain)
        trial = explore.search_core(model, limit=25)
        self.assertTrue(trial.truncated)
        self.assertEqual((trial.steps, trial.pruned, trial.retractions), (25, 12, 2))
        done = explore.search_core(model, limit=26)
        self.assertEqual((done.steps, done.pruned, done.retractions), (26, 13, 2))
        self.assertFalse(done.truncated)
        core, projection = done.result
        witness = ("a", "b")
        self.assertEqual(set(core.vertices), set(model.names.values()) | {witness})
        self.assertEqual(projection[witness], witness)
        self.assertIn((witness, core.names["c"]), core.relations["E"])

    def test_all_two_vertex_graphs_against_total_maps(self):
        self.assertTrue(callable(getattr(explore, "search_core", None)))
        vertices = (0, 1)
        maps = tuple(product(vertices, repeat=2))
        for mask in range(16):
            edges = {edge for i, edge in enumerate(maps) if mask & (1 << i)}
            for names in ({}, {"root": 0}):
                model = explore.Model(vertices, {"E": edges}, names, {"E": 2})
                valid = [f for f in maps if all(f[x] == x for x in names.values())
                         and all((f[x], f[y]) in edges for x, y in edges)]
                report = explore.search_core(model, limit=10)
                self.assertFalse(report.truncated)
                core, projection = report.result
                self.assertIn(tuple(projection[x] for x in vertices), valid)
                self.assertEqual(set(projection.values()), set(core.vertices))
                self.assertEqual(len(core.vertices), min(len(set(f)) for f in valid))

    def test_last_step_and_budget_across_rounds(self):
        self.assertTrue(callable(getattr(explore, "search_core", None)))
        # Root, 0 fixed, 1 sent to 0. The singleton still needs two visits.
        pair = explore.Model((0, 1), {})
        for limit, folds in ((0, 0), (2, 0), (3, 1), (4, 1)):
            r = explore.search_core(pair, limit=limit)
            self.assertTrue(r.truncated)
            self.assertIsNone(r.result)
            self.assertEqual((r.steps, r.pruned, r.retractions), (limit, 0, folds))
        done = explore.search_core(pair, limit=5)
        self.assertFalse(done.truncated)
        self.assertEqual(done.result, (explore.Model((0,), {}), {0: 0, 1: 0}))
        self.assertEqual((done.steps, done.pruned, done.retractions), (5, 0, 1))

        # The same two constant maps now lose an edge. Only identity survives.
        edge = explore.Model((0, 1), {"E": {(0, 1)}})
        done = explore.search_core(edge, limit=5)
        self.assertEqual(done.result, (edge, {0: 0, 1: 1}))
        self.assertEqual((done.steps, done.pruned, done.retractions), (5, 2, 0))

    def test_invalid_limits_and_empty_root(self):
        self.assertTrue(callable(getattr(explore, "search_core", None)))
        empty = explore.Model((), {})
        for limit in (-1, False, True, 1.0, "1"):
            with self.assertRaises(ValueError):
                explore.search_core(empty, limit=limit)
        self.assertTrue(explore.search_core(empty, limit=0).truncated)
        self.assertEqual(explore.search_core(empty, limit=1).result, (empty, {}))
