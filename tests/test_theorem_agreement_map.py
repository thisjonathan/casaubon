"""Compare binary choices with every response of the three named persons."""

import unittest
from itertools import product
from pathlib import Path


class VolitionalAgreementTests(unittest.TestCase):
    def test_same_counts_different_outputs(self):
        wills, activities = ("wd", "wh"), ("ed", "eh")
        subjects = ("b", "b")
        responses = [dict(zip("abc", row)) for row in product(range(2), repeat=3)]
        factors = {}
        for row in product(range(2), repeat=2):
            output = dict(zip(wills, row))
            self.assertEqual((len(output), len(set(activities))), (2, 2))
            factors[row] = [f for f in responses
                            if all(output[w] == f[p] for w, p in zip(wills, subjects))]
        # The other two persons are unconstrained. A split choice never fits.
        self.assertEqual({row: len(fs) for row, fs in factors.items()},
                         {(0, 0): 4, (0, 1): 0, (1, 0): 0, (1, 1): 4})
        # Dropping the common subject permits the very same split choice.
        self.assertTrue(any((f["a"], f["b"]) == (0, 1) for f in responses))

    def test_guide_identifies_the_checked_boundary(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Independence.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        source = (agda / "Independence.agda").read_text(encoding="utf-8")
        guide = (agda / "README.md").read_text(encoding="utf-8")
        self.assertIn("  module VolitionalAgreement ", source)
        body = source.partition("  module VolitionalAgreement ")[2].split("\nmodule ")[0]
        article = guide.partition("### Must two wills agree?")[2].split("\n## ")[0]
        for name in ("throughSubject", "fromAgreement"):
            self.assertIn(f"    {name} :", body)
            self.assertIn(f"`VolitionalAgreement.{name}`", article)
        self.assertIn("module FixedCounts where", source)
        self.assertIn("  witnesses :", source.partition("module FixedCounts where")[2])
        self.assertIn("`FixedCounts.witnesses`", article)
