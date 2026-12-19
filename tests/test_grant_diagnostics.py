"""Typed grants retain their source even when discovery is bypassed."""
import unittest
from unittest.mock import patch

from casaubon import dialogue, registry, terms
from casaubon.corpus import Rule


class GrantDiagnostics(unittest.TestCase):
    def test_checked_in_grants(self):
        self.assertEqual(dialogue.DOCS["681"].claims["!opposition"],
                         "Exposition, natural volitions and action")
        self.assertIsNone(dialogue.validate())

    def test_injected_grant_errors(self):
        locator = "§8 · θέλημα"
        for literal, code in (("!", "syntax"), ("!trial2(term3)", "unknown_predicate"),
                              ("mind(icon)", "wrong_sort"), ("!FUSION()", "noncanonical")):
            with self.subTest(literal=literal):
                doc = registry.Document("Draft", registry.DOCS["681"].url,
                                        {"union": "§1", literal: locator}, "99-draft")
                with patch.object(dialogue, "DOCS", {"Trial": doc}):
                    with self.assertRaises(ValueError) as caught:
                        dialogue.validate()
                error = caught.exception
                for detail in (str(registry.SOURCES / doc.case / "case.json"),
                               "Trial", locator, repr(literal)):
                    self.assertIn(detail, str(error))
                self.assertIsInstance(error.__cause__, terms.SortError)
                self.assertEqual(error.__cause__.code, code)
                self.assertIn(str(error.__cause__), str(error))

    def test_rule_errors_keep_their_original_diagnostics(self):
        rule = Rule(("mind(icon)",), "union", "Trial")
        with patch.object(dialogue, "RULES", {"trial": rule}):
            with self.assertRaises(terms.SortError) as caught:
                dialogue.validate()
        self.assertEqual(str(caught.exception), "mind argument 1 needs Person, got icon (Image).")
        self.assertIsNone(caught.exception.__cause__)
