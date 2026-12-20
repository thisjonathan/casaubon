"""Compare two bracketings and a competing isomorphism of named graphs."""

import unittest
from pathlib import Path

from casaubon.explore import CHAIN, FORK, graph, product


class AssociateProductTests(unittest.TestCase):
    def test_ordered_observations(self):
        fork = graph(FORK, named=True)
        chain = graph(CHAIN, named=True)
        left = product(product(fork, chain), fork)
        right = product(fork, product(chain, fork))
        self.assertEqual((len(left.vertices), len(left.relations["E"])), (27, 8))

        forward = {((x, y), z): (x, (y, z)) for (x, y), z in left.vertices}
        backward = {(x, (y, z)): ((x, y), z) for x, (y, z) in right.vertices}
        swapped = {((x, y), z): (z, (y, x)) for (x, y), z in left.vertices}
        for source, target, mapping in ((left, right, forward), (right, left, backward),
                                        (left, right, swapped)):
            self.assertEqual(set(mapping.values()), set(target.vertices))
            self.assertEqual({n: mapping[v] for n, v in source.names.items()}, target.names)
            self.assertEqual({(mapping[u], mapping[v]) for u, v in source.relations["E"]},
                             target.relations["E"])

        def observe_left(p):
            return p[0][0], p[0][1], p[1]

        def observe_right(p):
            return p[0], p[1][0], p[1][1]

        for p in left.vertices:
            self.assertEqual(backward[forward[p]], p)
            self.assertEqual(observe_right(forward[p]), observe_left(p))
        for q in right.vertices:
            self.assertEqual(forward[backward[q]], q)
            self.assertEqual(observe_left(backward[q]), observe_right(q))

        target = (("b", "b"), "c")
        self.assertIn((left.names["a"], target), left.relations["E"])
        self.assertEqual(observe_right(swapped[target]), ("c", "b", "b"))
        self.assertNotEqual(observe_right(swapped[target]), observe_left(target))

    def test_guide_names_the_inverse_and_projection_laws(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Patterns.agda"
        guide = root / "docs/laws/Patterns.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        _, declaration, body = source.partition("\nmodule AssociateProduct ")
        self.assertTrue(declaration, "missing AssociateProduct module")
        self.assertIn("`AssociateProduct`", article)
        for law in ("forward", "backward", "back-forward", "forward-back",
                    "observe-A", "observe-B", "observe-C"):
            self.assertIn(f"\n  {law} :", body)
            self.assertIn(f"`{law}`", article)
