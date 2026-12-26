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

    def test_pages_for_every_reading_paragraph(self):
        # Transcribed from the p and pb positions in tlg2035.tlg003.1st1K-grc1.xml.
        # The markers for 196 and 200 follow the last paragraph of their section.
        expected = {
            "1.1": ((None,), (None,), (None, 193)),
            "1.2": ((193,),),
            "1.3": ((193,),),
            "1.4": ((193,), (194,)),
            "1.5": ((194,),),
            "1.6": ((194,), (195,)),
            "1.7": ((195,),),
            "1.8": ((195,),),
            "1.9": ((196,),),
            "1.10": ((196,),),
            "1.11": ((196,), (197,)),
            "1.12": ((197,),),
            "1.13": ((197,), (198,)),
            "1.14": ((198,),),
            "1.15": ((198,), (199,)),
            "1.16": ((199,),),
            "1.17": ((199,),),
            "2.1": ((200,), (200,)),
            "2.2": ((200,),),
            "2.3": ((200,),),
        }
        sections = patristics.read_edition("decrees-grc")[2]
        self.assertEqual(list(sections), list(expected))
        self.assertEqual(sum(len(rows) for rows in expected.values()), 28)
        for ref, rows in expected.items():
            with self.subTest(reference=ref):
                self.assertEqual(len(sections[ref].splitlines()), len(rows))
                self.assertEqual(patristics.decrees_grc_locator(ref), rows)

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
