"""Check the keyboard guidance in the generated question panel."""
import unittest
from xml.etree import ElementTree

from casaubon import atlas


class AtlasKeyboardTests(unittest.TestCase):
    def test_question_describes_visible_typeahead_alternative(self):
        page = atlas.render()
        start = page.index('<section aria-label="Question">')
        end = page.index("</section>", start) + len("</section>")
        panel = ElementTree.fromstring(page[start:end])
        selector = panel.find("select[@id='question']")
        self.assertIsNotNone(selector)
        description = selector.get("aria-describedby")
        self.assertTrue(description)
        hint = panel.find(f"p[@id='{description}']")
        self.assertIsNotNone(hint)
        self.assertNotIn("hidden", hint.attrib)
        self.assertNotIn("tabindex", hint.attrib)
        self.assertNotEqual(hint.get("aria-hidden"), "true")
        text = " ".join("".join(hint.itertext()).split())
        self.assertRegex(text, r"(?i)type g\b.*cycle.*God suffered")
        self.assertIn("three “God suffered” options, then the formula god(word)", text)
