"""Restrict the birth, mind and Passion comparison by document."""
from itertools import combinations
import unittest

from casaubon import agreement, theory
from casaubon.registry import ROOT
from tests.test_agreement_topology import GRANTS, P, close
from tests.test_warrant_grounds_11 import B, C, E, F, H, QUESTIONS


CORE = ("431", "451", "553", "Gregory101")
EXTRAS = ("382", "681", "Leo28")


class WitnessRestrictions(unittest.TestCase):
    def check_selection(self, grants, expected):
        requirements = theory.supports(frozenset.union(*grants.values())).requirements
        result = agreement.dowker_comparison(grants, requirements, QUESTIONS)
        g, v = result["grounds"], result["verdicts"]
        self.assertEqual((agreement.betti1(g), agreement.betti1(v), result["rank"]), expected)
        self.assertEqual([agreement.triangle_class(layer, (B, C, E)) for layer in (g, v)],
                         ["nonzero" if expected[0] else "absent", "boundary"])
        self.assertEqual([agreement.triangle_class(layer, (H, E, B)) for layer in (g, v)],
                         ["absent", "nonzero"])

    def test_registered_rows_and_restorations(self):
        requirements = theory.supports(frozenset.union(*GRANTS.values())).requirements
        rows = {}
        for column in agreement.dowker(GRANTS, requirements, QUESTIONS)["columns"]:
            label = (column["claim"], tuple(column["leaves"]))
            for key in column["witnesses"]:
                rows.setdefault(key, set()).add(label)
        self.assertEqual(rows, {
            "431": {F, H}, "451": {E, H}, "553": {C, E},
            "Gregory101": {B, E}, "Cyril12": {B, C},
            "382": {E}, "681": {E}, "Leo28": {C},
        })
        for size in range(len(EXTRAS) + 1):
            for extra in combinations(EXTRAS, size):
                with self.subTest(restored=extra):
                    keys = CORE + ("Cyril12",) + extra
                    self.check_selection({k: GRANTS[k] for k in keys}, (1, 1, 0))

    def test_leo_without_cyril_xii(self):
        five = {k: GRANTS[k] for k in CORE + ("Leo28",)}
        self.assertNotIn(P, five["Leo28"])
        self.check_selection(five, (0, 1, 0))
        fuller = five["Leo28"] | {P}
        self.assertEqual(close(fuller), close(five["Leo28"]))
        self.check_selection({**five, "Leo28": fuller}, (1, 1, 0))

    def test_reported_leo_comparison(self):
        paper = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(paper.is_file())
        section = paper.read_text(encoding="utf-8").partition(
            "### Which agreements connect birth to mind?")[2].partition("\n### ")[0]
        self.assertIn("test_warrant_grounds_12.py", section)
        comparison = section.split("test_warrant_grounds_12.py", 1)[1]
        self.assertRegex(comparison, r"(?s)Leo28.*\(0,1,0\).*\(1,1,0\)")
