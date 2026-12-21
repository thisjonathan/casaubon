"""Gregory of Nazianzus, Oration 29, §§16–17 and 21 (Mason, 1899).

Short forms from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Queries vary case and accents. Expected note text collapses whitespace.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg009/tlg2022.tlg009.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics
from casaubon.matching import fold


KEY = "oration-29"
URN = "urn:cts:greekLit:tlg2022.tlg009.1st1K-grc1"


class Oration29VoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "lookup_notes"))

    def test_note_and_paragraph_search(self):
        xml = ET.parse(patristics.ROOT / patristics.editions()[KEY]["file"])
        note = xml.find(".//{*}div[@n='17']").findall(".//{*}note")[8]
        text = " ".join("".join(note.itertext()).split())
        self.assertIn("μονογενὴς θεός", text)
        expected = dict(edition=KEY, urn=URN, reference="17", note=9, text=text)
        for term, hits, reading in [
            ("ΜΟΝΟΓΕΝΗΣ ΘΕΟΣ", [expected], False),
            ("absentxyzzy", [], False),
            ("μονογενὴς υἱός", [], True),
        ]:
            with self.subTest(term=term):
                result = patristics.lookup_notes(KEY, term, reference="17")
                self.assertEqual(result, {"hits": hits, "truncated": False})
                with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
                    patristics.main([KEY, "17", "--search", term])
                self.assertEqual("[17]" in out.getvalue(), reading)
                self.assertEqual("No matching sections." in out.getvalue(), not reading)

    def test_shared_word(self):
        term = "ἑτεροούσιον"
        hits = patristics.lookup_notes(KEY, term, reference="16")["hits"]
        self.assertEqual([(h["reference"], h["note"]) for h in hits], [("16", 8)])
        self.assertIn(term, hits[0]["text"])
        paragraph = patristics.read_edition(KEY)[2]["16"]
        self.assertEqual(fold(paragraph).count(fold(term)), 1)

    def test_division_note_and_excluded_regions(self):
        hits = patristics.lookup_notes(KEY, "Εὐνομιανοί")["hits"]
        self.assertEqual([(h["reference"], h["note"]) for h in hits], [("21", 20)])
        for term in ("De Filio", "ΠΕΡΙ ΥΙΟΥ"):
            self.assertEqual(patristics.lookup_notes(KEY, term), {"hits": [], "truncated": False})
        self.assertEqual(patristics.lookup_notes(KEY, "Εὐνομιανοί", reference="17")["hits"], [])

    def test_limit_counts_distinct_notes_in_section_order(self):
        full = patristics.lookup_notes(KEY, "the", reference="17", limit=5)
        self.assertEqual([h["note"] for h in full["hits"]], [3, 6, 7, 8, 9])
        self.assertFalse(full["truncated"])
        short = patristics.lookup_notes(KEY, "the", reference="17", limit=4)
        self.assertEqual(short, {"hits": full["hits"][:4], "truncated": True})

    def test_digest_reference_and_bounds(self):
        with patch.object(Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                patristics.lookup_notes(KEY, "the", reference="17")
        with self.assertRaisesRegex(ValueError, "No section"):
            patristics.lookup_notes(KEY, "the", reference="22")
        for term, limit in [("the", 0), ("the", 1001), ("\u0301", 1), ("a" * 241, 1)]:
            with self.subTest(limit=limit, term=term), self.assertRaises(ValueError):
                patristics.lookup_notes(KEY, term, limit=limit)
