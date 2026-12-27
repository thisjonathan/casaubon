"""Typed grants retain their source even when discovery is bypassed."""
import unittest
from unittest.mock import MagicMock, patch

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

    def test_grant_rendering_preserves_the_parser_error(self):
        class Unprintable:
            def __repr__(self):
                raise RuntimeError("cannot render")

        class UnprintableString(Unprintable, str):
            pass

        proxy = MagicMock(spec=str)
        proxy.lower.return_value = "!"
        proxy.__repr__ = MagicMock(side_effect=RuntimeError("cannot render"))

        for literal, rendered, code in (
            (UnprintableString("!"), "'!'", "syntax"),
            (proxy, "<unprintable>", "non_string"),
            (Unprintable(), "<unprintable>", "non_string"),
            ("!", "'!'", "syntax"),
            (42, "42", "non_string"),
        ):
            with self.subTest(kind=type(literal).__name__):
                doc = registry.Document("Draft", registry.DOCS["681"].url,
                                        {literal: "§8"}, "99-draft")
                with patch.object(dialogue, "DOCS", {"Trial": doc}):
                    with self.assertRaises(Exception) as caught:
                        dialogue.validate()
                error = caught.exception
                self.assertIsInstance(error, ValueError)
                self.assertIsInstance(error.__cause__, terms.SortError)
                self.assertIs(error.__cause__, error.__context__)
                self.assertEqual(error.__cause__.code, code)
                path = registry.SOURCES / doc.case / "case.json"
                self.assertEqual(str(error), f"{path} — Trial passage '§8' has invalid "
                                             f"literal {rendered}: {error.__cause__}")

    def test_grant_context_uses_underlying_string_text(self):
        class RaisingKey(str):
            def __format__(self, spec):
                raise RuntimeError("cannot format key")

        class MisleadingKey(str):
            def __format__(self, spec):
                return "Other"

        class RaisingLocator(str):
            def __repr__(self):
                raise RuntimeError("cannot quote locator")

        class MisleadingLocator(str):
            def __repr__(self):
                return "'§9'"

        path = registry.SOURCES / "99-draft" / "case.json"
        message = "mind argument 1 needs Person, got icon (Image)."
        for key, locator in (
            ("Trial", "§8"),
            (RaisingKey("Trial"), "§8"),
            (MisleadingKey("Trial"), "§8"),
            ("Trial", RaisingLocator("§8")),
            ("Trial", MisleadingLocator("§8")),
        ):
            with self.subTest(key_type=type(key).__name__, locator_type=type(locator).__name__):
                doc = registry.Document("Draft", registry.DOCS["681"].url,
                                        {"union": "§1", "mind(icon)": locator, "!": "§9"},
                                        "99-draft")
                with patch.object(dialogue, "DOCS", {key: doc}):
                    with self.assertRaises(Exception) as caught:
                        dialogue.validate()
                error = caught.exception
                self.assertIsInstance(error, ValueError)
                self.assertIsInstance(error.__cause__, terms.SortError)
                self.assertIs(error.__cause__, error.__context__)
                self.assertEqual(error.__cause__.code, "wrong_sort")
                self.assertEqual(str(error.__cause__), message)
                self.assertEqual(str(error), f"{path} — Trial passage '§8' has invalid "
                                             f"literal 'mind(icon)': {message}")

    def test_grant_parser_uses_underlying_string_text(self):
        class Fold(str):
            def __ne__(self, other):
                return self.lower() != other.lower()

        class MisleadingRepr(str):
            def __repr__(self):
                return "'fusion'"

        class RaisingLower(str):
            def lower(self):
                raise RuntimeError("cannot lowercase")

        class MisleadingLower(str):
            def lower(self):
                return "union"

        spelling = "Noncanonical literal 'MIND(word)'. Use 'mind(word)'."
        wrong_sort = "mind argument 1 needs Person, got icon (Image)."
        syntax = "Expected a predicate with typed arguments, or a registered phrase."
        path = registry.SOURCES / "99-draft" / "case.json"
        for claims, text, locator, code, message in (
            ({Fold("MIND(word)"): "§8"}, "MIND(word)", "§8", "noncanonical", spelling),
            ({MisleadingRepr("MIND(word)"): "§8"}, "MIND(word)", "§8", "noncanonical", spelling),
            ({RaisingLower("mind(icon)"): "§8", "!": "§9"},
             "mind(icon)", "§8", "wrong_sort", wrong_sort),
            ({MisleadingLower("mind(icon)"): "§8", "!": "§9"},
             "mind(icon)", "§8", "wrong_sort", wrong_sort),
            ({RaisingLower("mind(word)"): "§8", "!": "§9"}, "!", "§9", "syntax", syntax),
            ({Fold("mind(word)"): "§8", "!opposition": "§9"}, None, None, None, None),
        ):
            with self.subTest(kind=type(next(iter(claims))).__name__, expected=code):
                doc = registry.Document("Draft", registry.DOCS["681"].url, claims, "99-draft")
                before = tuple(claims.items())
                with patch.object(dialogue, "DOCS", {"Trial": doc}):
                    if code is None:
                        self.assertIsNone(dialogue.validate())
                    else:
                        with self.assertRaises(Exception) as caught:
                            dialogue.validate()
                        error = caught.exception
                        self.assertIsInstance(error, ValueError)
                        self.assertIsInstance(error.__cause__, terms.SortError)
                        self.assertIs(error.__cause__, error.__context__)
                        self.assertEqual(error.__cause__.code, code)
                        self.assertEqual(str(error.__cause__), message)
                        self.assertEqual(str(error), f"{path} — Trial passage {locator!r} has invalid "
                                                     f"literal {text!r}: {message}")
                        if code == "noncanonical":
                            self.assertEqual(error.__cause__.expected, "mind(word)")
                            self.assertIs(type(error.__cause__.actual), str)
                            self.assertEqual(error.__cause__.actual, text)
                self.assertIs(doc.claims, claims)
                for (key, value), (old_key, old_value) in zip(claims.items(), before, strict=True):
                    self.assertIs(key, old_key)
                    self.assertIs(value, old_value)

    def test_rule_errors_keep_their_original_diagnostics(self):
        rule = Rule(("mind(icon)",), "union", "Trial")
        with patch.object(dialogue, "RULES", {"trial": rule}):
            with self.assertRaises(terms.SortError) as caught:
                dialogue.validate()
        self.assertEqual(str(caught.exception), "mind argument 1 needs Person, got icon (Image).")
        self.assertIsNone(caught.exception.__cause__)
