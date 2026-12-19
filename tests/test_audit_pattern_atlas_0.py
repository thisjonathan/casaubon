"""Audit the embedded atlas maps using only the two three-vertex inputs."""

import importlib.util
import itertools
import json
import unittest


LABELS = "abc"
PAIRS = tuple(itertools.product(LABELS, repeat=2))


def minimum_retractions(names, edges):
    """Enumerate every map at the first feasible rank, starting with the names."""
    unnamed = [v for v in PAIRS if v not in names]
    for count in range(len(unnamed) + 1):
        solutions = []
        for extra in itertools.combinations(unnamed, count):
            # An idempotent fixes its entire image. Only other vertices vary.
            image = names + extra
            free = [v for v in unnamed if v not in extra]
            fixed = {v: v for v in image}
            for targets in itertools.product(image, repeat=len(free)):
                mapping = fixed | dict(zip(free, targets))
                if all((mapping[u], mapping[v]) in edges for u, v in edges):
                    solutions.append(mapping)
        if solutions:
            return solutions
    raise AssertionError("The identity must be a retraction")


class PatternAtlasAudit(unittest.TestCase):
    def test_rendered_retractions(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.pattern_atlas"))
        from casaubon import pattern_atlas

        _, marker, tail = pattern_atlas.render().partition(
            '<script type="application/json" id="data">')
        self.assertTrue(marker)
        cases = json.loads(tail.partition("</script>")[0])
        expected = list(itertools.product((False, True), itertools.permutations(LABELS)))
        self.assertCountEqual([(c["reach"], tuple(c["order"])) for c in cases], expected)

        for case in cases:
            with self.subTest(reach=case["reach"], order=case["order"]):
                self.check_case(case)

    def check_case(self, case):
        self.assertIsInstance(case["reach"], bool)
        fork = ("ab", "ac")
        chain = ("ab", "bc", "ac") if case["reach"] else ("ab", "bc")
        edges = {((x, y), (u, v)) for x, u in fork for y, v in chain}
        names = dict(zip(LABELS, zip(LABELS, case["order"])))
        product = case["product"]
        vertices = list(map(tuple, product["vertices"]))
        arrows = [(tuple(u), tuple(v)) for u, v in product["edges"]]
        self.assertCountEqual(vertices, PAIRS)
        self.assertCountEqual(arrows, edges)
        self.assertEqual(product["names"], {k: list(v) for k, v in names.items()})

        minima = minimum_retractions(tuple(names.values()), edges)
        mapping = dict(zip(vertices, map(tuple, case["images"]), strict=True))
        image = set(mapping.values())
        self.assertEqual(len(image), len(set(minima[0].values())))
        for v in names.values():
            self.assertEqual(mapping[v], v)
        for v in vertices:
            self.assertEqual(mapping[mapping[v]], mapping[v])
        self.assertIn(mapping, minima)

        core = case["core"]
        induced = {(u, v) for u, v in edges if u in image and v in image}
        self.assertEqual(core["names"], product["names"])
        self.assertCountEqual(list(map(tuple, core["vertices"])), image)
        self.assertCountEqual([(tuple(u), tuple(v)) for u, v in core["edges"]], induced)
        self.assertTrue(all(isinstance(flag, bool) for flag in case["retained"]))
        self.assertEqual(case["retained"], [edge in induced for edge in arrows])

        if not case["reach"] and case["order"] == list(LABELS):
            ab, bc, bb = tuple("ab"), tuple("bc"), tuple("bb")
            self.assertEqual(mapping[bc], tuple("cc"))
            mutated = mapping | {bc: bb}
            self.assertEqual(set(mutated.values()), image)
            for v in names.values():
                self.assertEqual(mutated[v], v)
            self.assertIn((ab, bc), edges)
            self.assertNotIn((mutated[ab], mutated[bc]), edges)
            self.assertNotIn(mutated, minima)


if __name__ == "__main__":
    unittest.main()
