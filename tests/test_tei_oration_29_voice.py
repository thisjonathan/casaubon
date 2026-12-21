"""Gregory of Nazianzus, Oration 29, §§16–17 and 21 (Mason, 1899).

The note tail control uses local oration-30 §9 in the same edition.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml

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

    def search(self, *args):
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            patristics.main(list(args))
        self.assertEqual(err.getvalue(),
                         "Reading text includes quotations and may include editorial prose.\n")
        return out.getvalue()

    def require_diagnostic(self):
        with redirect_stdout(StringIO()) as help_text, self.assertRaises(SystemExit):
            patristics.main(["--help"])
        self.assertIn("--diagnose", help_text.getvalue())

    def test_search_diagnostic_and_ordinary_output(self):
        self.require_diagnostic()
        prefix = f"De Filio (Orat. 29)\n{URN}\n"
        sections = patristics.read_edition(KEY)[2]
        for ref, term, reading, locations in [
            ("17", "μονογενὴς θεός", False, "[17] Footnote 9"),
            ("17", "μονογενὴς υἱός", True, "[17] Reading text"),
            ("17", "absentxyzzy", False, "No occurrence in reading text or notes."),
            ("16", "ἑτεροούσιον", True, "[16] Reading text\n[16] Footnote 8"),
        ]:
            with self.subTest(term=term):
                args = [KEY, ref, "--search", term]
                ordinary = f"\n[{ref}] {sections[ref]}" if reading else "No matching sections."
                self.assertEqual(self.search(*args), prefix + ordinary + "\n")
                self.assertEqual(self.search(*args, "--diagnose"), prefix + locations + "\n")

    def test_diagnostic_regions_and_limits(self):
        self.require_diagnostic()
        for term, location in [("De Filio", "TEI header"), ("ΠΕΡΙ ΥΙΟΥ", "Heading 2"),
                               ("Εὐνομιανοί", "[21] Footnote 20"),
                               ("ΜΟΝΟΓΕΝΗΣ ΘΕΟΣ", "[17] Footnote 9")]:
            with self.subTest(term=term):
                out = self.search(KEY, "--search", term, "--diagnose")
                self.assertEqual(out.splitlines()[2:], [location])
        tail = self.search("oration-30", "9", "--search", "not however in virtue", "--diagnose")
        self.assertEqual(tail.splitlines()[2:], ["[9] Reading text"])
        restricted = self.search(KEY, "17", "--search", "Εὐνομιανοί", "--diagnose")
        self.assertEqual(restricted.splitlines()[2:], ["No occurrence in reading text or notes."])
        common = self.search(KEY, "--search", "α", "--diagnose")
        self.assertEqual(common.count("] Reading text"), 20)
        self.assertIn("Truncated after 20 reading sections.", common)
        self.assertEqual(common.count("] Footnote "), 20)
        self.assertIn("Truncated after 20 notes.", common)
        with redirect_stderr(StringIO()) as err, self.assertRaises(SystemExit):
            patristics.main([KEY, "--diagnose"])
        self.assertIn("--diagnose requires --search", err.getvalue())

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
