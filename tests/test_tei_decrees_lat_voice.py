"""De decretis, decrees-lat §§1.1–1.17. Short forms retain local spelling.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. XML entities decoded
and whitespace collapsed.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml
"""

import unittest

from casaubon import patristics


KEY = "decrees-lat"


class DecreesLatinVoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "section_footnotes"))

    def test_variant_and_reading(self):
        notes = patristics.section_footnotes(KEY, "1.4")
        self.assertEqual(notes, [
            dict(note=1, placement="paragraph", text="9 qua HS corr. Schw. Gelasius"),
            dict(note=2, placement="paragraph", text="14 nomen HS corr. G. L."),
        ])
        reading = patristics.read_edition(KEY)[2]["1.4"]
        self.assertIn("patitur numen", reading)
        self.assertNotIn("nomen", reading)
        self.assertEqual(patristics.quotation_spans(KEY, "1.4"), [])

    def test_placements_across_letter(self):
        sections = {f"1.{n}": patristics.section_footnotes(KEY, f"1.{n}")
                    for n in range(1, 18)}
        self.assertEqual([(ref, note["placement"]) for ref, notes in sections.items()
                          for note in notes], [
            ("1.4", "paragraph"), ("1.4", "paragraph"), ("1.8", "division"),
            ("1.11", "paragraph"), ("1.13", "paragraph"), ("1.15", "paragraph"),
            ("1.17", "division"),
        ])
        self.assertIn("cristiani HS", sections["1.8"][0]["text"])
        closing = sections["1.17"][0]["text"]
        self.assertIn("servabit", closing)
        self.assertIn("d. h. 28. Mai 547", closing)
        self.assertNotIn("servabit", patristics.read_edition(KEY)[2]["1.17"])

    def test_negative_stays_in_its_enclosing_section(self):
        self.assertEqual(patristics.section_footnotes(KEY, "1.14"), [])
        note, = patristics.section_footnotes(KEY, "1.15")
        self.assertIn("<non> corr. Schw.", note["text"])
        sections = patristics.read_edition(KEY)[2]
        self.assertIn("<non> eiciatur", sections["1.14"])
        self.assertNotIn("<non>", sections["1.15"])

    def test_exact_reference_and_type(self):
        for reference in ("1", "1.04", "1.18", None):
            with self.subTest(reference=reference), self.assertRaisesRegex(ValueError, "No section"):
                patristics.section_footnotes(KEY, reference)
        with self.assertRaisesRegex(ValueError, "Unknown edition"):
            patristics.section_footnotes("missing", "1.4")
        # The first Greek note has an irregular type but still counts in XML order.
        notes = patristics.section_footnotes("decrees-grc", "1.4")
        self.assertEqual([note["note"] for note in notes], [2])
