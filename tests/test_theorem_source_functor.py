"""Model single and joint sources by tuples of length one and two."""

import unittest
from itertools import product
from pathlib import Path


def lift(mapping, source):
    return tuple(mapping[p] for p in source)


class SourceFunctorTests(unittest.TestCase):
    def test_all_maps_on_three_people(self):
        people = range(3)
        sources = [(p,) for p in people] + list(product(people, repeat=2))
        maps = list(product(people, repeat=3))
        for s in sources:
            self.assertEqual(lift(people, s), s)
        for f in maps:
            images = {lift(f, s) for s in sources}
            injective = len(set(f)) == 3
            self.assertEqual(len(images) == 12, injective)
            self.assertEqual(len({lift(f, (p, p)) for p in people}) == 3, injective)
            for g in maps:
                composite = tuple(g[x] for x in f)
                for s in sources:
                    self.assertEqual(lift(composite, s), lift(g, lift(f, s)))

    def test_collision_retains_both_places(self):
        merge = ("x", "x", "y")
        self.assertEqual(lift(merge, (0, 0)), ("x", "x"))
        self.assertEqual(lift(merge, (0, 1)), lift(merge, (0, 0)))
        self.assertEqual(lift(merge, (1, 1)), lift(merge, (0, 0)))
        self.assertNotEqual(lift(merge, (0, 0)), lift(merge, (0,)))
        self.assertNotEqual(lift(merge, (0, 2)), lift(merge, (2, 0)))

    def test_guide_names_checked_laws(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Trinity.agda", "README.md", "All.agda"):
            self.assertTrue((agda / name).is_file(), name)
        imports = (agda / "All.agda").read_text(encoding="utf-8").splitlines()
        self.assertIn("import Trinity", imports)
        source = (agda / "Trinity.agda").read_text(encoding="utf-8")
        article = (agda / "README.md").read_text(encoding="utf-8")
        _, namespace, body = source.partition("\nmodule SourceFunctor where\n")
        self.assertTrue(namespace, "Trinity must define SourceFunctor")
        for law in ("identity", "composition", "preserves", "reflects",
                    "repeated", "profileSources"):
            self.assertIn(f"\n  {law} :", body)
            self.assertIn(f"`SourceFunctor.{law}`", article)
