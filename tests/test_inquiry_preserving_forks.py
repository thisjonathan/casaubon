"""Minimum images for the immediate fork times chain, with partial names."""

import unittest
from itertools import combinations, permutations, product
from pathlib import Path

from casaubon import dialogue
from casaubon.explore import CHAIN, FORK, Model, core, graph, product as compare


GUIDE = Path(__file__).resolve().parents[1] / "docs/research"
CELLS = tuple(product("abc", repeat=2))
EDGES = {(("a", i), (x, j)) for i, j in ("ab", "bc") for x in "bc"}
APART = {(u, v) for u, v in product(CELLS, repeat=2)
         if u[0] != v[0] and u[1] != v[1]}


def subsets(values):
    for size in range(len(values) + 1):
        yield from combinations(values, size)


def possible_images():
    """Test each induced image by extending the identity on it one star at a time."""
    children = {x: {v for u, v in EDGES if u == x} for x, _ in EDGES}
    for cells in subsets(CELLS):
        image = set(cells)
        choices = {x: {x} if x in image else image for x in CELLS}

        def extends(root):
            for target in choices[root]:
                leaves = children.get(target, set())
                if all(choices[y] & leaves for y in children[root]):
                    return True
            return False

        # Leaves have unique parents, so different roots need no coordination.
        if all(extends(root) for root in children):
            yield image


class PreservingForks(unittest.TestCase):
    def test_all_cell_subsets(self):
        model = compare(graph(FORK), graph(CHAIN))
        self.assertEqual(model.relations, {"E": EDGES})
        images = list(possible_images())
        a, b, c = ((x, x) for x in "abc")
        w = ("a", "b")
        # The two-vertex counterexample fixes w. Neither second name fits.
        self.assertIn({w, c}, images)
        self.assertTrue(all(w in s for s in images if c in s))
        for other in (a, b):
            self.assertFalse(any({c, other} <= s and len(s) <= 3 for s in images))
        self.assertIn({a, b, w, c}, images)
        for pins in subsets(CELLS):
            names = {str(i): x for i, x in enumerate(pins)}
            small, fold = core(Model(CELLS, model.relations, names))
            eligible = [s for s in images if s.issuperset(pins)]
            minimum = min(map(len, eligible))
            self.assertIn(set(small.vertices), eligible)
            self.assertEqual(len(small.vertices), minimum, pins)
            self.assertEqual(set(fold.values()), set(small.vertices))
            self.assertTrue(all(fold[x] == x for x in small.vertices))
            self.assertTrue(all((fold[x], fold[y]) in EDGES for x, y in EDGES))

            # Count the named isolates and the cost of each occupied star.
            cost = sum(x in pins for x in (("a", "c"), ("b", "a"), ("c", "a")))
            stars = 0
            for i, j in ("ab", "bc"):
                leaves = sum((x, j) in pins for x in "bc")
                if leaves or ("a", i) in pins:
                    stars += 1 + max(1, leaves)
            self.assertEqual(minimum, cost + (stars or 2), pins)

    def test_apart_coordinates(self):
        # Each coordinate must colour every apart pair differently.
        colours = []
        for values in product("abc", repeat=9):
            f = dict(zip(CELLS, values))
            if all(f[u] != f[v] for u, v in APART):
                colours.append(f)
        self.assertEqual(len(colours), 12)
        maps = []
        for first, second in product(colours, repeat=2):
            h = {v: (first[v], second[v]) for v in CELLS}
            if all((h[u], h[v]) in EDGES for u, v in EDGES):
                maps.append(h)
        swap = dict(zip("abc", "acb"))
        self.assertCountEqual(maps, [{v: v for v in CELLS},
                                     {(x, y): (swap[x], y) for x, y in CELLS}])

    def test_article_and_alignments(self):
        page = GUIDE / "preserving-forks.md"
        self.assertTrue(page.is_file(), "missing study of partial names")
        article = page.read_text(encoding="utf-8")
        table = (GUIDE / "README.md").read_text(encoding="utf-8").partition(
            "## Investigations")[2].strip().partition("\n\n")[0]
        entry, = [line for line in table.splitlines() if "(preserving-forks.md)" in line]
        self.assertIn("(../../tests/test_inquiry_preserving_forks.py)", entry)
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_preserving_forks", article)
        closure = dialogue.close(["381"])
        for query, expected in [("begotten(word,father)", "supported"),
                                ("proceeds(spirit,father)", "supported"),
                                ("soleorigin(spirit,father)", "open")]:
            self.assertIn(query, article)
            self.assertEqual(dialogue.status(closure, query), expected)

        rows = []
        for order in permutations("abc"):
            counts = []
            for apart in (False, True):
                for names in subsets("abc"):
                    left, right = graph(FORK, apart=apart), graph(CHAIN, apart=apart)
                    left.names = {x: x for x in names}
                    right.names = {x: y for x, y in zip("abc", order) if x in names}
                    board = compare(left, right)
                    if apart:
                        self.assertEqual(board.relations["Apart"], APART)
                    small, _ = core(board)
                    counts.append(len(small.vertices))
            self.assertEqual(counts[8:], [9] * 8)
            if order == tuple("abc"):
                # Fixing c forces its predecessor but permits a single edge.
                self.assertEqual(counts[:8], [2, 2, 2, 2, 2, 4, 4, 4])
            rows.append("| " + " | ".join(["".join(order), *map(str, counts[:8])]) + " |")
        self.assertIn("| Alignment | ∅ | a | b | c | ab | ac | bc | abc |", article)
        self.assertIn("\n".join(rows), article)
        self.assertIn("all 48 minima are nine", article)
