"""Compare independent projection swaps with one swap of paired slots."""

import unittest
from collections import defaultdict
from itertools import combinations_with_replacement, product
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

    def test_triangle_declarations(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Origins.agda"
        article = root / "docs" / "laws" / "Origins.md"
        self.assertTrue(module.is_file())
        self.assertTrue(article.is_file())
        _, marker, body = module.read_text(encoding="utf-8").partition(
            "\nmodule UnorderedTriangle where\n")
        self.assertTrue(marker, "Missing unordered triangle theorem")
        guide = article.read_text(encoding="utf-8")
        self.assertIn("`UnorderedTriangle`", guide)
        for name in ("necessary", "sufficient", "uniqueRows", "repeated",
                     "obstruction", "control"):
            self.assertRegex(body, rf"(?m)^  {name} :")
            self.assertIn(f"`{name}`", guide)
        signatures = " ".join(body.split())
        for law in ("Reconstruction x y z x′ y′ z′ → Compatible x y z x′ y′ z′",
                    "Compatible x y z x′ y′ z′ → Reconstruction x y z x′ y′ z′",
                    "Local x y z x′ y′ z′ → Repeated x y z → Compatible x y z x′ y′ z′",
                    "Reconstruction labels labels labels labels labels (swap labels) → ⊥",
                    "control : Reconstruction labels labels labels labels labels labels",
                    "Matches (term s) (term t)"):
            self.assertIn(law, signatures)

    def test_unordered_triangle(self):
        # Construct the domain independently of the image, retaining duplicate rows.
        reports = list(combinations_with_replacement(product("ab", repeat=2), 2))
        self.assertEqual(len(reports), 10)

        def column(report, i):
            return sorted(row[i] for row in report)

        local = {(xy, xz, yz) for xy, xz, yz in product(reports, repeat=3)
                 if column(xy, 0) == column(xz, 0)
                 and column(xy, 1) == column(yz, 0)
                 and column(xz, 1) == column(yz, 1)}
        self.assertEqual(len(local), 40)
        fibres = defaultdict(set)
        terms = list(product(product("ab", repeat=3), repeat=2))
        self.assertEqual(len(terms), 64)
        for term in terms:
            triple = tuple(tuple(sorted((row[i], row[j]) for row in term))
                           for i, j in ((0, 1), (0, 2), (1, 2)))
            self.assertIn(triple, local)
            fibres[triple].add(tuple(sorted(term)))
        self.assertEqual(len(fibres), 36)
        for triple, classes in fibres.items():
            self.assertEqual(len(classes), 1, triple)

        # Check parity independently of the representatives chosen for each report.
        def orientations(first, second):
            return [bit for bit, order in enumerate((first, first[::-1]))
                    if order == second]

        for triple in local:
            for xy, xz, yz in product(*((r, r[::-1]) for r in triple)):
                x, y = zip(*xy)
                x2, z = zip(*xz)
                y2, z2 = zip(*yz)
                choices = product(orientations(x, x2), orientations(y, y2),
                                  orientations(z, z2))
                compatible = any(sum(bits) % 2 == 0 for bits in choices)
                self.assertEqual(compatible, triple in fibres, (xy, xz, yz))

        aligned = (("a", "a"), ("b", "b"))
        crossed = (("a", "b"), ("b", "a"))
        failures = local.difference(fibres)
        self.assertEqual(len(failures), 4)
        self.assertEqual(failures, {triple for triple in product((aligned, crossed), repeat=3)
                                   if triple.count(crossed) % 2})
        self.assertEqual(fibres[aligned, aligned, aligned],
                         {(("a", "a", "a"), ("b", "b", "b"))})
