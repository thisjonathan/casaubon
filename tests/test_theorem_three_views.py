"""Independent finite check of source projection and its documented laws."""

import unittest
from itertools import product
from pathlib import Path


def sources(people):
    return [(x,) for x in people] + list(product(people, repeat=2))


class ThreeViewsTests(unittest.TestCase):
    def test_three_projections(self):
        people = "abc"
        image = {}
        for term in sources(list(product(people, repeat=3))):
            triple = tuple(tuple(slot[i] for slot in term) for i in range(3))
            self.assertNotIn(triple, image)
            image[triple] = term

        missed = set()
        for x, y, z in product(sources(people), repeat=3):
            triple = x, y, z
            if len(x) == len(y) == len(z):
                self.assertEqual(image[triple], tuple(zip(x, y, z, strict=True)))
            else:
                self.assertNotIn(triple, image)
                if len(x) == len(y):
                    missed.add(triple)
        self.assertEqual(len(image), 27 + 729)
        self.assertEqual(len(missed), 324)

        first_pair = (("a", "a"),)
        prefix = tuple(zip(*first_pair))
        self.assertEqual(prefix, (("a",), ("a",)))
        self.assertEqual(image[(*prefix, ("a",))], (("a", "a", "a"),))
        self.assertIn((*prefix, ("a", "b")), missed)

        repeated = (("a", "a"), ("b", "b"))
        ordered = (("a", "b", "a"), ("a", "b", "b"))
        self.assertEqual(image[(*repeated, ("a", "b"))], ordered)
        self.assertEqual(image[(*repeated, ("b", "a"))], ordered[::-1])

    def test_article_tracks_declarations(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Origins.agda"
        article = root / "docs" / "laws" / "Origins.md"
        self.assertTrue(module.is_file())
        self.assertTrue(article.is_file())
        source = module.read_text(encoding="utf-8")
        guide = article.read_text(encoding="utf-8")
        for name in ("splitShape", "rebuild"):
            self.assertIn(f"\n{name} :", source)
            self.assertIn(f"`{name}`", guide)

        _, namespace, body = source.partition("\nmodule ThreeViews where\n")
        self.assertTrue(namespace, "Origins must define module ThreeViews")
        self.assertIn("`ThreeViews`", guide)
        self.assertIn("  record Preimage₃ ", body)
        self.assertIn("`Preimage₃`", guide)
        for name in ("split₃", "SameShape", "necessary", "rebuild₃", "firstPair",
                     "processionWitness", "thirdObstruction", "noUniform₃",
                     "split₃Injective", "preimage₃TermUnique"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`{name}`", guide)
        signatures = " ".join(body.split())
        self.assertIn("Preimage₃ x y z → SameShape x y z", signatures)
        self.assertIn("SameShape x y z → Preimage₃ x y z", signatures)
        self.assertIn("Preimage₃ (single a) (single a) (joint a b) → ⊥", signatures)
