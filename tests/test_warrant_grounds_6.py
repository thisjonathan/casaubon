"""Compare Passion agreements from supports with direct closure of grant intersections."""
from itertools import combinations
import unittest

from casaubon import agreement, dialogue, theory
from casaubon.corpus import DOCS
from casaubon.registry import ROOT


K, P = "crucified(word,human)", "suffered(word,human)"
D = "suffered(word,divine)"


def facets(grants, supports):
    data = agreement.complex_data(grants, supports)
    witnesses = {key for route in data["routes"] for key in route["witnesses"]}
    return (iter(face) for face in data["facets"]), iter([iter(sorted(witnesses))])


def direct_edges(grants):
    def supports_p(facts):
        return P in dialogue.close([], dict.fromkeys(facts, "comparison"))

    grounds = {(a, b) for a, b in combinations(sorted(grants), 2)
               if supports_p(grants[a] & grants[b])}
    witnesses = sorted(k for k, facts in grants.items() if supports_p(facts))
    return grounds, set(combinations(witnesses, 2))


class PassionEdges(unittest.TestCase):
    def test_published_gregory_denial(self):
        path = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(path.is_file())
        section = path.read_text(encoding="utf-8").partition(
            "### What would we have to read differently?")[2].partition("\n### ")[0]
        self.assertIn("!" + D, section)
        self.assertIn("`OPPOSED`", section)

    def test_changes_of_reading(self):
        self.assertTrue(hasattr(agreement, "edge_changes"))
        registered = {k: frozenset(d.claims) for k, d in DOCS.items()}
        supports = theory.supports(frozenset.union(*registered.values())).requirements[P]
        leo = dict(registered, Leo28=registered["Leo28"] - {K})
        gregory = dict(registered, Gregory101=registered["Gregory101"] | {K})
        named = dict(registered, Gregory101=registered["Gregory101"] - {P, "!" + D})
        joint = dict(leo, Gregory101=registered["Gregory101"] - {P})
        grounds, verdicts = direct_edges(registered)
        self.assertEqual((len(grounds), len(verdicts)), (4, 10))

        def compare(before, after):
            old_g, old_v = direct_edges(before)
            g, v = direct_edges(after)
            changes = agreement.edge_changes(facets(before, supports), facets(after, supports))
            self.assertEqual(changes, dict(
                grounds_gained=sorted(g - old_g), grounds_lost=sorted(old_g - g),
                verdicts_gained=sorted(v - old_v), verdicts_lost=sorted(old_v - v),
                verdict_only=sorted(v - g)))
            return changes

        report = compare(registered, leo)
        fuller = compare(registered, gregory)
        self.assertEqual(len(report["verdict_only"]), 4)
        self.assertEqual(len(fuller["verdict_only"]), 4)
        self.assertEqual(report["grounds_lost"], [("553", "Leo28"), ("Cyril12", "Leo28")])
        self.assertEqual(len(report["verdicts_lost"]), 4)
        self.assertEqual(fuller["grounds_gained"], [("553", "Gregory101"), ("Gregory101", "Leo28")])
        self.assertEqual(fuller["verdicts_lost"], [])
        self.assertEqual(fuller["verdicts_gained"], [])

        def answers(trial, key, *queries):
            known = dialogue.close([], dict.fromkeys(trial[key], "comparison"))
            return tuple(dialogue.status(known, q) for q in queries)

        self.assertEqual(answers(named, "Leo28", K, P), ("supported", "supported"))
        self.assertEqual(answers(named, "Gregory101", P, D), ("open", "open"))
        subject = compare(registered, named)
        self.assertEqual(subject["grounds_lost"], [("Cyril12", "Gregory101")])
        self.assertEqual(subject["grounds_gained"], [])
        self.assertEqual(subject["verdict_only"],
                         [("431", "553"), ("431", "Cyril12"), ("431", "Leo28")])

        self.assertEqual(answers(joint, "Leo28", K, P), ("open", "open"))
        self.assertIn("!" + D, joint["Gregory101"])
        self.assertEqual(answers(joint, "Gregory101", P, D), ("open", "opposed"))
        narrow = compare(registered, joint)
        self.assertEqual(narrow["grounds_lost"], [
            ("553", "Leo28"), ("Cyril12", "Gregory101"), ("Cyril12", "Leo28")])
        self.assertEqual(narrow["grounds_gained"], [])
        self.assertEqual(direct_edges(joint)[0], {("553", "Cyril12")})
        self.assertEqual(narrow["verdict_only"], [("431", "553"), ("431", "Cyril12")])
        self.assertEqual(grounds - set(narrow["grounds_lost"]), {("553", "Cyril12")})
        restored = compare(joint, registered)
        self.assertEqual(len(restored["verdicts_gained"]), 7)
        self.assertEqual(registered, {k: frozenset(d.claims) for k, d in DOCS.items()})

    def test_shorter_cyril_loses_one_support_on_a_retained_edge(self):
        self.assertTrue(hasattr(agreement, "support_changes"))
        registered = {k: frozenset(d.claims) for k, d in DOCS.items()}
        supports = theory.supports(frozenset.union(*registered.values())).requirements[P]
        full = dict(registered, Gregory101=registered["Gregory101"] | {K})
        short = dict(full, Cyril12=full["Cyril12"] - {P})
        before, after = (agreement.complex_data(g, supports) for g in (full, short))
        self.assertEqual(before["facets"], [["431"], ["553", "Cyril12", "Gregory101", "Leo28"]])
        self.assertEqual(after["facets"], before["facets"])
        self.assertEqual((before["betti1"], after["betti1"]), (0, 0))
        grounds, verdicts = direct_edges(full)
        self.assertEqual(direct_edges(short), (grounds, verdicts))
        self.assertEqual((len(grounds), len(verdicts)), (6, 10))
        self.assertEqual(agreement.edge_changes(facets(full, supports), facets(short, supports)),
                         dict(grounds_gained=[], grounds_lost=[], verdicts_gained=[],
                              verdicts_lost=[], verdict_only=sorted(verdicts - grounds)))

        pair = ("Cyril12", "Gregory101")
        self.assertEqual(agreement.support_changes(before["routes"], after["routes"]),
                         {pair: dict(gained=[], lost=[(P,)], retained=[(K,)])})
        self.assertEqual(agreement.support_changes(after["routes"], before["routes"]),
                         {pair: dict(gained=[(P,)], lost=[], retained=[(K,)])})
        self.assertEqual(registered, {k: frozenset(d.claims) for k, d in DOCS.items()})

    def test_one_shot_facets(self):
        self.assertTrue(hasattr(agreement, "edge_changes"))
        before = (iter(()), iter([iter("b")]))
        after = (iter([iter("baa")]), (iter(f) for f in ("caba", "ab", "")))
        self.assertEqual(agreement.edge_changes(before, after), dict(
            grounds_gained=[("a", "b")], grounds_lost=[],
            verdicts_gained=[("a", "b"), ("a", "c"), ("b", "c")], verdicts_lost=[],
            verdict_only=[("a", "c"), ("b", "c")]))
