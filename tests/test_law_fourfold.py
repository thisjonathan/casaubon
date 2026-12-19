import unittest
from itertools import product as pairs
from pathlib import Path

from casaubon.explore import CHAIN, graph, product


def queries(rows, region, i):
    return {e[i] for e in rows if e[1 - i] in region}


class FourfoldTests(unittest.TestCase):
    def test_chain_without_ac(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Fourfold.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        self.assertIn("module WithoutAC where", source)
        for name in ("fullLeft", "fullRight", "notRectangle", "chainOut",
                     "chainIn", "exampleOut", "exampleIn"):
            self.assertRegex(source, rf"(?m)^  {name} :")
        guide = root / "docs" / "laws" / "Fourfold.md"
        self.assertTrue(guide.is_file())
        self.assertIn("`WithoutAC`", guide.read_text(encoding="utf-8"))

        chain = graph(CHAIN)
        square = product(chain, chain)
        cells = set(square.vertices)
        self.assertEqual(len(cells), 9)
        boundary = cells - {("a", "c")}
        left = {u for u, _ in boundary}
        right = {v for _, v in boundary}
        self.assertEqual(left, set(chain.vertices))
        self.assertEqual(right, set(chain.vertices))
        self.assertEqual(set(pairs(left, right)) - boundary, {("a", "c")})

        edges = chain.relations["E"]
        for i, endpoints in enumerate(("ab", "bc")):
            with self.subTest(direction=("outgoing", "incoming")[i]):
                projected = set(pairs(queries(edges, left, i), queries(edges, right, i)))
                actual = queries(square.relations["E"], boundary, i)
                self.assertEqual(actual, set(pairs(endpoints, repeat=2)))
                self.assertEqual(projected - actual, set())
                self.assertLessEqual(actual, projected)

    def test_reconstruction_from_projections(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Fourfold.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        for name in ("projectOut", "projectIn", "rebuildOut", "rebuildIn",
                     "outForcesRectangle", "inForcesRectangle", "noOut", "noIn"):
            self.assertRegex(source, rf"(?m)^  {name} :")
        guide = root / "docs" / "laws" / "Fourfold.md"
        self.assertTrue(guide.is_file())

        chain = graph(CHAIN)
        diagonal = {(v, v) for v in chain.vertices}
        identity = graph(diagonal)

        def gaps(model, boundary):
            left = {u for u, _ in boundary}
            right = {v for _, v in boundary}
            edges = model.relations["E"]
            joint = product(model, model).relations["E"]
            for i in (0, 1):  # query at source, then at target
                projected = set(pairs(queries(edges, left, i), queries(edges, right, i)))
                actual = queries(joint, boundary, i)
                self.assertLessEqual(actual, projected)
                yield projected - actual

        cells = product(chain, chain).vertices
        for mask in range(1 << len(cells)):
            boundary = {z for i, z in enumerate(cells) if mask & (1 << i)}
            missing = {(u, v) for u, _ in boundary for _, v in boundary} - boundary
            self.assertEqual(list(gaps(identity, boundary)), [missing, missing])
            if not missing:
                self.assertEqual(list(gaps(chain, boundary)), [set(), set()])

        self.assertEqual(list(gaps(chain, diagonal)), [
            {("a", "b"), ("b", "a")}, {("b", "c"), ("c", "b")},
        ])
