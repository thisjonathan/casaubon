"""Compare independent projection swaps with one swap of paired slots."""

import unittest
from collections import defaultdict
from itertools import product
from pathlib import Path


class JointSymmetryTests(unittest.TestCase):
    def test_unordered_projections(self):
        # Sorting each column forgets the two orders independently.
        # Sorting the rows exchanges only whole pairs. Both retain repeats.
        fibres = defaultdict(set)
        for term in product(product("ab", repeat=2), repeat=2):
            observations = tuple(tuple(sorted(column)) for column in zip(*term))
            fibres[observations].add(tuple(sorted(term)))

        self.assertEqual(len(fibres), 9)
        for ((x, u), (y, v)), terms in fibres.items():
            self.assertEqual(len(terms), 1 if x == u or y == v else 2)
        ab = ("a", "b")
        self.assertEqual(fibres[ab, ab], {
            (("a", "a"), ("b", "b")),
            (("a", "b"), ("b", "a")),
        })
        self.assertEqual(fibres[("a", "a"), ab], {(("a", "a"), ("a", "b"))})

    def test_article_and_module_agree_on_scope(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Origins.agda"
        article = root / "docs" / "laws" / "Origins.md"
        self.assertTrue(module.is_file())
        self.assertTrue(article.is_file())
        source = module.read_text(encoding="utf-8")
        guide = article.read_text(encoding="utf-8")
        self.assertIn("splitInjective :", source)
        self.assertIn("`splitInjective`", guide)

        _, namespace, body = source.partition("\nmodule UnorderedJoints where\n")
        self.assertTrue(namespace, "Origins must define module UnorderedJoints")
        _, mention, discussion = guide.partition("`UnorderedJoints`")
        self.assertTrue(mention, "The article must explain UnorderedJoints")
        section = discussion.partition("\n## ")[0]
        signatures = " ".join(body.split())
        for law in ("necessary : Unique → Repetition",
                    "sufficient : Repetition → Unique",
                    "obstruction : Fits aligned × Fits crossed × (Matches aligned crossed → ⊥)"):
            self.assertIn(law, signatures)
            self.assertIn(f"`{law.split()[0]}`", section)
