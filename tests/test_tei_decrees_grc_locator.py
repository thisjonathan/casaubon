"""Reading paragraphs and encoded pages in the Greek De decretis excerpts."""

import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class DecreesGreekLocatorTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "decrees_grc_locator"))

    def test_terminal_break_carries_across_addresses(self):
        self.assertEqual(patristics.decrees_grc_locator("1.17"), ((199,),))
        self.assertEqual(patristics.decrees_grc_locator("2.1"), ((200,), (200,)))

    def test_inline_and_between_paragraph_breaks(self):
        self.assertEqual(patristics.decrees_grc_locator("1.1"),
                         ((None,), (None,), (None, 193)))
        self.assertEqual(patristics.decrees_grc_locator("1.4"), ((193,), (194,)))

    def test_note_alone_cannot_occupy_a_page(self):
        # Isolate the distinction that the inline notes in 1.1 cannot show
        # by themselves, since they share a page with reading text.
        body = ET.fromstring(f'<div xmlns="{patristics.TEI[1:-1]}"><div n="1"><div n="1">'
                             '<p>a<pb n="193"/> <note>apparatus</note> <pb n="194"/>b</p>'
                             '</div></div></div>')
        with patch.object(patristics, "_load_edition", return_value=("", body)):
            self.assertEqual(patristics.decrees_grc_locator("1.1"), ((None, 194),))

    def test_exact_section_required(self):
        for ref in ("2.4", "2"):
            with self.subTest(ref=ref), self.assertRaisesRegex(ValueError, "No section"):
                patristics.decrees_grc_locator(ref)
