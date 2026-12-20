import unittest
from pathlib import Path

from casaubon.dialogue import close, status


class StableAssumptionTests(unittest.TestCase):
    def test_fixed_assumption_on_three_element_chain(self):
        # Upward sets of two ordered worlds: nowhere, later only, everywhere.
        values = range(3)

        def implies(x, y):
            return max(z for z in values if min(x, z) <= y)

        def neg(x):
            return implies(x, 0)

        def recovery(a, h):
            maxim = implies(neg(a), neg(h))
            return implies(maxim, implies(h, a))

        for a in values:
            stable = implies(neg(neg(a)), a)
            for h in values:
                with self.subTest(a=a, h=h):
                    self.assertEqual(recovery(a, h), implies(h, stable))
            self.assertEqual(min(recovery(a, h) for h in values), stable)
            self.assertEqual(recovery(a, 2), stable)
            self.assertEqual(neg(neg(neg(a))), neg(a))
        # At the earlier world the maxim and healing hold but A does not.
        self.assertEqual(implies(neg(1), neg(2)), 2)
        self.assertEqual(neg(neg(1)), 2)
        self.assertEqual(recovery(1, 0), 2)
        self.assertEqual(recovery(1, 2), 1)

    def test_signed_reader_and_letter(self):
        maxim, healing, mind = "requires(intellect)", "healed(intellect)", "mind(word)"
        reader = close(local={maxim: "Reader", healing: "Reader"})
        self.assertEqual(set(reader), {maxim, healing})
        self.assertEqual(status(reader, mind), "open")
        letter = close(("Gregory101",))
        self.assertEqual(status(letter, mind), "supported")
        self.assertEqual(letter[mind].premises, ())
        self.assertEqual(status(letter, healing), "open")

    def test_article_names_checked_declarations(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Healing.agda"
        article = root / "docs" / "laws" / "Healing.md"
        self.assertTrue(module.is_file())
        self.assertTrue(article.is_file())
        source = module.read_text(encoding="utf-8")
        guide = article.read_text(encoding="utf-8")
        self.assertIn("module StableAssumption where", source)
        self.assertIn("Healing.StableAssumption", guide)
        for name in ("stableImpliesRecovery", "recoveryImpliesStable",
                     "FixedRecovery", "conditionalStableImpliesFixedRecovery",
                     "fixedRecoveryImpliesConditionalStable",
                     "recoverNegation", "readerStable", "noSignedRecovery"):
            self.assertRegex(source, rf"(?m)^  {name} :")
            self.assertIn(f"`{name}`", guide)
        self.assertIn("`H → Stable A`", guide)
