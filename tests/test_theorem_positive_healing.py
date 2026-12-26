"""Withhold the reader's hope while retaining every source of denial."""

import unittest
from pathlib import Path

from casaubon.corpus import DOCS
from casaubon.dialogue import close, status


class PositiveHealingTests(unittest.TestCase):
    def test_withhold_hope(self):
        healing = "healed(intellect)"
        denial = "!" + healing
        # Even all the books together supply no affirmative proof.
        for books, grants, before, after in (
            (tuple(DOCS), (), "supported", "open"),
            (tuple(DOCS), ("!mind(word)",), "both", "opposed"),
            ((), ("requires(intellect)", "!mind(word)"), "both", "opposed"),
            ((), (denial,), "both", "opposed"),
        ):
            with self.subTest(books=books, grants=grants):
                local = dict.fromkeys(grants, "objection")
                full = close(books, {**local, healing: "hope"})
                reduced = close(books, local)
                self.assertEqual((status(full, healing), status(reduced, healing)),
                                 (before, after))
                self.assertEqual(full[healing].origin, "hope")
                self.assertNotIn(healing, reduced)
                self.assertEqual(full.get(denial), reduced.get(denial))

    def test_article_identifies_positive_healing_proof(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Healing.agda"
        guide = root / "docs/laws/Healing.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        _, header, body = module.read_text(encoding="utf-8").partition(
            "module PositiveHealing where")
        self.assertTrue(header)
        _, link, section = guide.read_text(encoding="utf-8").partition(
            "[Healing.PositiveHealing](../../agda/Healing.agda)")
        self.assertTrue(link)
        for name in ("localGrant", "rebuild", "retainDenial", "withoutHope", "trial"):
            self.assertIn(f"\n  {name} :", body.partition("\nmodule ")[0])
            self.assertIn(f"`{name}`", section.partition("\n## ")[0])
