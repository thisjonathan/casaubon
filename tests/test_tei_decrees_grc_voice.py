"""De decretis, decrees-grc §§1.1, 1.4, 1.17, 2.1 and 2.3.

Short forms from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Whitespace collapses. Queries fold accents and case, retaining source spellings in hits.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml

The same credits and normalization apply to Gregory of Nazianzus,
Oration 30, oration-30 §2 (Mason, 1899).
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
from pathlib import Path
import unittest
from unittest.mock import patch

from casaubon import patristics
from casaubon.matching import fold


KEY = "decrees-grc"


class DecreesGreekVoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "search_notes"))

    def test_variants_and_paragraphs(self):
        sections = patristics.read_edition(KEY)[2]
        for query, form, expected in (
            ("ΠΑΤΡΟΣ ΘΕΟΥ", "πατρὸς θεοῦ", []),
            ("ΣΩΤΗΡΟΣ ΘΕΟΥ", "σωτῆρος θεοῦ", [("2.1", 2)]),
        ):
            with self.subTest(query=query):
                result = patristics.search_notes(KEY, query, width=len(form))
                self.assertEqual(result, {"hits": [
                    dict(edition=KEY, reference="2.3", note=2, form=form, context=form)
                ], "truncated": False})
                reading = patristics.concordance(query, limit=1000)
                self.assertFalse(reading["truncated"])
                locations = []
                for hit in reading["hits"]:
                    if hit["edition"] == KEY:
                        ref = hit["reference"]
                        text = sections[ref]
                        self.assertEqual(text[hit["start"]:hit["end"]], form)
                        locations.append((ref, 1 + text.count("\n", 0, hit["start"])))
                self.assertEqual(locations, expected)
        self.assertNotIn(fold("πατρὸς θεοῦ"), fold("\n".join(sections.values())))
        for ref in ("2.1", "2.3"):
            self.assertEqual(patristics.quotation_spans(KEY, ref), [])
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
            patristics.main([KEY, "--search", "πατρὸς θεοῦ"])
        self.assertEqual(out.getvalue().splitlines()[-1], "No matching sections.")

    def test_repeated_form_in_one_note(self):
        self.assertIn("include_offsets", signature(patristics.search_notes).parameters)
        full = patristics.search_notes(KEY, "θεου", width=4, limit=3, include_offsets=True)
        self.assertEqual(full, {"hits": [
            dict(edition=KEY, reference="2.3", note=2, form="θεοῦ", context="θεοῦ",
                 start=i, end=i + 4) for i in (108, 132, 145)
        ], "truncated": False})
        note = patristics.lookup_notes(KEY, "θεου", reference="2.3")["hits"][0]["text"]
        for hit in full["hits"]:
            self.assertEqual(note[hit["start"]:hit["end"]], hit["form"])
        short = patristics.search_notes(KEY, "θεου", width=4, limit=2, include_offsets=True)
        self.assertEqual(short, {"hits": full["hits"][:2], "truncated": True})

    def test_inline_and_irregular_notes(self):
        for term, ref, ordinal in (
            ("Nachr", "1.1", 1), ("Paris. Lat.", "1.1", 2),
            ("διαφυλάξαι (so!)", "1.1", 3),
            ("A1H V1P3 M2P1P2 Β", "1.4", 1),  # type="Τfootnote"
        ):
            with self.subTest(term=term):
                result = patristics.search_notes(KEY, term)
                self.assertFalse(result["truncated"])
                self.assertEqual([(h["reference"], h["note"], h["form"])
                                  for h in result["hits"]], [(ref, ordinal, term)])

    def test_order_and_bounds(self):
        term = "ἀδελφοὶ ἀγαπητοί"
        full = patristics.search_notes(KEY, term, limit=2)
        self.assertFalse(full["truncated"])
        self.assertEqual([(h["reference"], h["note"]) for h in full["hits"]],
                         [("1.17", 2), ("2.3", 2)])
        self.assertEqual(patristics.search_notes(KEY, term, limit=1),
                         {"hits": full["hits"][:1], "truncated": True})
        self.assertEqual(patristics.search_notes(KEY, "ὁμοούσιον"),
                         {"hits": [], "truncated": False})
        for options in ({"limit": 0}, {"limit": 1001}, {"width": 0}, {"width": 241}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                patristics.search_notes(KEY, term, **options)


class GroupedNoteLookupTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "lookup_notes"))
        self.assertIn("group_nested", signature(patristics.lookup_notes).parameters)

    def test_reopen_grouped_offsets(self):
        key = "oration-30"
        word = "μάχαιρα"
        crossing = "cp Jer, xlvii 6 μάχαιρα). 2.ὄρη"
        separate = patristics.lookup_notes(key, word, reference="2")
        self.assertEqual([(h["note"], h["text"]) for h in separate["hits"]],
                         [(12, "Jer, xlvii 6 μάχαιρα).")])
        self.assertEqual(patristics.lookup_notes(key, crossing, reference="2"),
                         {"hits": [], "truncated": False})
        for term, start, end in [(word, 41, 48), (crossing, 25, 56)]:
            with self.subTest(term=term):
                hit, = patristics.search_notes(key, term, group_nested=True,
                                               include_offsets=True)["hits"]
                self.assertEqual((hit["reference"], hit["note"], hit["start"], hit["end"]),
                                 ("2", 11, start, end))
                result = patristics.lookup_notes(key, term, reference=hit["reference"],
                                                 group_nested=True, limit=1)
                self.assertFalse(result["truncated"])
                note, = result["hits"]
                self.assertEqual((note["reference"], note["note"]), ("2", 11))
                self.assertEqual(note["text"][start:end], hit["form"])
                self.assertEqual(hit["form"], term)

    def test_grouped_limits_and_digest(self):
        key = "oration-30"
        options = dict(reference="2", group_nested=True)
        full = patristics.lookup_notes(key, "the", limit=7, **options)
        self.assertEqual([h["note"] for h in full["hits"]], [3, 4, 5, 7, 12, 13, 16])
        self.assertFalse(full["truncated"])
        self.assertEqual(patristics.lookup_notes(key, "the", limit=6, **options),
                         {"hits": full["hits"][:6], "truncated": True})
        for term, limit in [("the", 0), ("the", 1001), ("\u0301", 1), ("a" * 241, 1)]:
            with self.subTest(term=term, limit=limit), self.assertRaises(ValueError):
                patristics.lookup_notes(key, term, limit=limit, **options)
        with patch.object(Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                patristics.lookup_notes(key, "the", **options)
