"""Check the two closure orders against exact walk lengths in each factor."""
from collections import defaultdict
from itertools import permutations, product
import unittest

from casaubon import dialogue, explore
from casaubon.registry import DOCS, ROOT


PAPER = ROOT / "docs/research/synchronous-paths.md"
VERTICES = "abc"
GRAPHS = {
    "F": explore.FORK, "C": explore.CHAIN, "I": explore.INWARD,
    "T": {("a", "b"), ("b", "a")},
    "R": explore.CHAIN | {("c", "a")},
}


def lengths(edges):
    # Nine product vertices suffice even for a shortest positive return.
    result = defaultdict(set)
    for start in VERTICES:
        frontier = {start}
        for n in range(1, 10):
            frontier = {y for x, y in edges if x in frontier}
            for end in frontier:
                result[start, end].add(n)
    return result


def relations(left, right):
    a, b = GRAPHS[left], GRAPHS[right]
    direct = explore.product(explore.graph(a), explore.graph(b))
    independent = explore.product(explore.graph(a, reach=True), explore.graph(b, reach=True))
    return independent.relations["E"], explore.closure(direct.relations["E"])


class SynchronousPaths(unittest.TestCase):
    def setUp(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        self.article = PAPER.read_text(encoding="utf-8")

    def test_witness_and_index(self):
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        row, = [line for line in index.split("## Investigations")[1].splitlines()
                if "(synchronous-paths.md)" in line]
        self.assertIn("(../../tests/test_inquiry_synchronous_paths.py)", row)
        self.assertIn("common successor", row)
        for sign, clause in [("begotten(word,father)", "Son"),
                             ("proceeds(spirit,father)", "Spirit")]:
            self.assertEqual(DOCS["381"].claims[sign], "Exposition of the 150, " + clause)
            self.assertIn(sign, self.article)
        self.assertEqual(dialogue.status(dialogue.close(["381"]), "soleorigin(spirit,father)"),
                         "open")
        self.assertIn("ἐκ τοῦ πατρὸς", self.article)
        self.assertIn("soleorigin(spirit,father)", self.article)

    def test_all_endpoints_and_alignments(self):
        self.assertEqual(explore.FORK, {("a", "b"), ("a", "c")})
        self.assertEqual(explore.CHAIN, {("a", "b"), ("b", "c")})
        self.assertEqual(explore.INWARD, {("a", "c"), ("b", "c")})
        spectra = {key: lengths(edges) for key, edges in GRAPHS.items()}
        rows = []
        family = [a + b for a, b in product("FCI", repeat=2)]
        for key in family + ["TT", "TI", "TR", "RR"]:
            with self.subTest(pair=key):
                left, right = key
                independent, synchronous = relations(left, right)
                expected, common = set(), set()
                for x, y, u, v in product(VERTICES, repeat=4):
                    a, b = spectra[left][x, y], spectra[right][u, v]
                    edge = ((x, u), (y, v))
                    if a and b:
                        expected.add(edge)
                    if a & b:
                        common.add(edge)
                self.assertEqual(independent, expected)
                self.assertEqual(synchronous, common)
                gap = independent - synchronous
                exposed = set()
                hits = 0
                first = explore.graph(GRAPHS[left], named=True)
                second = explore.graph(GRAPHS[right], named=True)
                for order in permutations(VERTICES):
                    second.names = dict(zip(VERTICES, order))
                    names = set(explore.product(first, second).names.values())
                    seen = gap.intersection(product(names, repeat=2))
                    if key == "TI":
                        self.assertEqual(seen, set(), order)
                    if key == "CC" and order == tuple(VERTICES):
                        self.assertEqual(seen, set())
                    if key == "FC" and order == tuple("acb"):
                        self.assertEqual(seen, {(("a", "a"), ("b", "c"))})
                    hits += bool(seen)
                    exposed.update(seen)
                self.assertEqual(exposed, {((x, u), (y, v)) for (x, u), (y, v) in gap
                                           if (x == y) == (u == v)})
                rows.append(f"| {key} | {len(independent)} | {len(synchronous)} | "
                            f"{len(gap)} | {len(exposed)} | {hits} |")
        table = [line for line in self.article.splitlines() if line.startswith("|")]
        self.assertEqual(table[0], "| Pair | Independent | Synchronized | Lost | Exposed | Alignments |")
        self.assertEqual(table[2:], rows)

    def test_inward_fork_common_successor(self):
        independent, synchronous = relations("T", "I")
        self.assertEqual((len(independent), len(synchronous)), (8, 4))

        def successors(edges, name):
            return {z for source, z in edges if source == (name, name)}

        both = {("a", "c"), ("b", "c")}
        self.assertEqual(successors(independent, "a") & successors(independent, "b"), both)
        left, right = successors(synchronous, "a"), successors(synchronous, "b")
        self.assertEqual(left, {("b", "c")})
        self.assertEqual(right, {("a", "c")})
        self.assertEqual(left & right, set())
        self.assertIn("∃z (E(a,z) ∧ E(b,z))", self.article)

    def test_shortest_lengths_and_hidden_gaps(self):
        back = (("a", "a"), ("a", "a"))
        first = lengths(GRAPHS["T"])["a", "a"]
        second = lengths(GRAPHS["R"])["a", "a"]
        self.assertEqual((min(first), min(second), min(first & second)), (2, 3, 6))
        self.assertIn(back, relations("T", "R")[1])
        independent, synchronous = relations("T", "T")
        self.assertIn((("a", "a"), ("a", "b")), independent - synchronous)
        self.assertLess(synchronous, independent)
        active = set(product("ab", repeat=2))
        for order in permutations(VERTICES):
            names = set(zip(VERTICES, order))
            anchor = min(names & active)
            fold = {v: anchor if v in active - names else v
                    for v in product(VERTICES, repeat=2)}
            self.assertTrue(all(fold[v] == v for v in names))
            self.assertTrue(all((fold[x], fold[y]) in synchronous for x, y in independent))
