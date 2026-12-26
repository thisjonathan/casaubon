"""Track classes under inclusion of the full labelled support complexes."""
from itertools import combinations
from pathlib import Path
import unittest

from casaubon import agreement, dialogue, theory, visualize
from casaubon.corpus import DOCS


P, T, M = visualize.PASSION, visualize.TITLE, visualize.MIND
K = "crucified(word,human)"
CHILD = "born(child,mary,human)"
SAME = "sameperson(child,word)"
GOD = "god(word)"
GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
LABELS = {
    (T, frozenset([CHILD, SAME, GOD])): "A",
    (P, frozenset([P])): "B",
    (P, frozenset([K])): "C",
    (T, frozenset([T])): "D",
    (M, frozenset([M])): "E",
    (P, frozenset([SAME, "suffered(child,human)"])): "F",
    (T, frozenset(["born(word,mary,human)", GOD])): "G",
}


def routes(grants, questions):
    return {name for (q, support), name in LABELS.items()
            if q in questions and support <= grants}


def dual(records, questions):
    basis = theory.supports(frozenset.union(*records.values()))
    data = agreement.dowker(records, basis.requirements, questions)
    names = [LABELS[c["claim"], frozenset(c["leaves"])] for c in data["columns"]]
    return agreement.maximal({names[i] for i in face} for face in data["dual"])


class Coalescence(unittest.TestCase):
    def attachment(self, records, left, right, questions, extra=""):
        merged = records.copy()
        pooled = merged.pop(left) | merged.pop(right)
        merged["pool"] = pooled
        old, new = dual(records, questions), dual(merged, questions)
        sides = routes(records[left], questions) | routes(records[right], questions)
        simplex = routes(pooled, questions)
        self.assertEqual(simplex - sides, set(extra))
        self.assertEqual(new, agreement.maximal([*old, simplex]))
        overlap = agreement.maximal(simplex.intersection(face) for face in old)
        return old, overlap, new

    def test_letter_supports_from_every_subset(self):
        # Check minimality by forward closure independently of theory.supports.
        x, y = GRANTS["Cyril12"], GRANTS["431"]
        self.assertEqual((len(GRANTS), len(x | y)), (22, 11))
        found = set()
        for size in range(len(x | y) + 1):
            for subset in combinations(sorted(x | y), size):
                grants = frozenset(subset)
                known = dialogue.close([], dict.fromkeys(grants, "trial"))
                for q in (P, T, M):
                    if q in known and not any(r == q and s <= grants for r, s in found):
                        found.add((q, grants))
        self.assertEqual({LABELS[key] for key in found}, set("ABCF"))
        self.assertTrue(all(s <= x or s <= y for _, s in found))

    def test_letter_and_title(self):
        for qs, expected in [((P, T), ("AF", "BC")), ((P, M), ("F", "BC")),
                             ((P, T, M), ("AF", "BC"))]:
            with self.subTest(questions=qs):
                old, overlap, new = self.attachment(GRANTS, "Cyril12", "431", qs)
                self.assertEqual(tuple(map("".join, overlap)), expected)
                self.assertEqual(agreement.incidence(old, [set().union(*overlap)])["kernel"],
                                 int(len(qs) == 3))
                self.assertEqual(agreement.betti1(old), 1)
                self.assertEqual(agreement.betti1(new), 1 + int(len(qs) == 3))
                self.assertEqual(agreement.triangle_class(new, "BCD" if T in qs else "BCE"),
                                 "nonzero")
                if len(qs) == 3:
                    self.assertEqual(agreement.triangle_class(old, "ACE"), "absent")
                    self.assertEqual(agreement.triangle_class(new, "ACE"), "nonzero")

                old, overlap, new = self.attachment(dict(GRANTS, first={T}),
                                                    "Cyril12", "first", qs)
                self.assertEqual(agreement.betti1(overlap), int(T in qs))
                self.assertEqual(agreement.betti1(new), int(T not in qs))
                if T in qs:
                    self.assertEqual(agreement.triangle_class(old, "BCD"), "nonzero")
                    self.assertEqual(agreement.triangle_class(new, "BCD"), "boundary")
                else:
                    self.assertEqual(old, new)

    def test_intersection_cycle_already_bounds_outside_it(self):
        # BCE together with Gregory's BDE and the council's CDE fills BCD.
        records = dict(GRANTS, first={T}, trial={P, K, M})
        old, overlap, new = self.attachment(records, "Cyril12", "first", (P, T, M))
        self.assertEqual(agreement.triangle_class(overlap, "BCD"), "nonzero")
        self.assertEqual(agreement.triangle_class(old, "BCD"), "boundary")
        self.assertEqual([agreement.betti1(d) for d in (old, new)], [0, 0])

    def test_same_rank_different_class(self):
        records = dict(GRANTS, X={P, CHILD}, Y={K, SAME, GOD, T})
        old, overlap, new = self.attachment(records, "X", "Y", (P, T, M), extra="A")
        self.assertEqual(old, dual(GRANTS, (P, T, M)))
        self.assertEqual(tuple(map("".join, overlap)), ("A", "BC", "BD", "CD"))
        self.assertEqual([agreement.betti1(d) for d in (old, new)], [1, 1])
        results = [[agreement.triangle_class(d, cycle) for d in (old, new)]
                   for cycle in ("BCD", "ACE")]
        self.assertEqual(results, [["nonzero", "boundary"], ["absent", "nonzero"]])

    def test_published_counterexample(self):
        article = Path(__file__).resolve().parents[1] / "docs/research/agreement-topology.md"
        self.assertTrue(article.is_file())
        paper = article.read_text(encoding="utf-8")
        prose = " ".join(paper.split())
        self.assertIn("Filling the simplex kills BCD while the path through E "
                      "again closes across CA.", prose)
        self.assertIn("The rank stays at one, yet the map on first homology is zero.", prose)
        self.assertIn("tests.test_grounds_coalescence", paper)
