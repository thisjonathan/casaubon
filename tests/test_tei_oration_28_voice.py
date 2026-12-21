"""Gregory of Nazianzus, Oration 28, oration-28 §§7–9, 11, 28–29 (Mason, 1899).

Short forms from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Lookup folds accents and case. The displayed forms retain the edition's spelling.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg008/tlg2022.tlg008.1st1K-grc1.xml
"""

from pathlib import Path
import unittest
from unittest.mock import patch

from casaubon import patristics


KEY = "oration-28"


def reading_hits(term):
    result = patristics.concordance(term, limit=1000)
    return [(h["reference"], h["start"], h["end"], h["form"])
            for h in result["hits"] if h["edition"] == KEY]


class Oration28VoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "search_notes"))

    def test_variant_and_reading(self):
        for term, locations, reading in (
            ("ἀγένητον", [("9", 1)], []),
            ("ἀγέννητον", [("8", 23), ("9", 1)], [("9", 259, 268, "ἀγέννητον")]),
        ):
            with self.subTest(term=term):
                result = patristics.search_notes(KEY, term, width=len(term))
                self.assertFalse(result["truncated"])
                self.assertEqual(result["hits"], [
                    dict(edition=KEY, reference=ref, note=n, form=term, context=term)
                    for ref, n in locations
                ])
                self.assertEqual(reading_hits(term), reading)

    def test_division_note_and_exact_limit(self):
        full = patristics.search_notes(KEY, "Eunomian", limit=6, width=24)
        self.assertFalse(full["truncated"])
        self.assertEqual([(h["reference"], h["note"]) for h in full["hits"]], [
            ("7", 7), ("7", 10), ("11", 12), ("11", 13), ("11", 14), ("11", 17),
        ])
        for hit in full["hits"]:
            self.assertIn("Eunomian", hit["context"])
            self.assertLessEqual(len(hit["context"]), 24)
        short = patristics.search_notes(KEY, "eunomian", limit=5, width=24)
        self.assertEqual(short, {"hits": full["hits"][:5], "truncated": True})

    def test_physical_location_and_metadata(self):
        result = patristics.search_notes(KEY, "κλείσῃ")
        self.assertEqual([(h["reference"], h["note"], h["form"]) for h in result["hits"]],
                         [("29", 3, "κλείση")])
        self.assertEqual(reading_hits("κλείσῃ"), [("28", 1415, 1421, "κλείσῃ")])
        self.assertEqual(patristics.search_notes(KEY, "Mason"), {"hits": [], "truncated": False})

    def test_digest_and_bounds(self):
        with patch.object(Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                patristics.search_notes(KEY, "Eunomian")
        for options in ({"limit": 0}, {"limit": 1001}, {"width": 7}, {"width": 241}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                patristics.search_notes(KEY, "Eunomian", **options)
        with self.assertRaises(ValueError):
            patristics.search_notes(KEY, "\u0301")
