"""Gregory of Nazianzus, Oration 27, oration-27 §§2, 7–8 (Mason, 1899).

Short excerpts from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
The reading view omits notes and collapses whitespace. Queries vary order,
case and accents. The matched slice retains the edition's spelling.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg007/tlg2022.tlg007.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
import io
import unittest
from unittest.mock import patch

from casaubon import patristics


class Oration27RecallTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(patristics, "adjacent_pair", None)))

    def test_john_order_and_reading_order(self):
        _, urn, sections = patristics.read_edition("oration-27")
        self.assertEqual(sections["8"][129:141], "πολλαὶ μοναὶ")
        for query, reverse in [("μοναι πολλαι", True), ("πολλαι μοναι", False)]:
            with self.subTest(query=query):
                result = patristics.adjacent_pair("oration-27", query, limit=1)
                self.assertEqual(result, {"hits": [
                    dict(edition="oration-27", urn=urn, reference="8", start=129,
                         end=141, form=sections["8"][129:141], reversed=reverse)
                ], "truncated": False})

    def test_search_keeps_order_and_accepts_partial_words(self):
        title, urn, sections = patristics.read_edition("oration-27")
        missing = "No matching sections.\n"
        section = f"\n[8] {sections['8']}\n"
        for query, expected in (("μοναι πολλαι", missing), ("πολλαι μοναι", section),
                                ("λλαι μον", section), ("John xiv 2", missing)):
            with self.subTest(query=query):
                out, err = io.StringIO(), io.StringIO()
                with redirect_stdout(out), redirect_stderr(err):
                    patristics.main(["oration-27", "--search", query])
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{expected}")
                self.assertEqual(err.getvalue(),
                                 "Reading text includes quotations and may include editorial prose.\n")
        self.assertEqual(patristics.adjacent_pair("oration-27", "λλαι μον"),
                         {"hits": [], "truncated": False})

    def test_equal_folded_words_count_once(self):
        result = patristics.adjacent_pair("oration-27", "ΚΑΙ καὶ", limit=1)
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["reference"], h["start"], h["end"], h["reversed"])
                          for h in result["hits"]], [("2", 320, 327, False)])

    def test_note_gap_partial_word_and_section_break(self):
        notes = patristics.lookup_notes("oration-27", "John xiv 2")
        self.assertEqual([(h["reference"], h["note"]) for h in notes["hits"]], [("8", 10)])
        self.assertFalse(notes["truncated"])
        for query in ("John xiv", "μοναι θεω", "πολλα μοναι", "παρρησιαν καιτοιγε"):
            with self.subTest(query=query):
                self.assertEqual(patristics.adjacent_pair("oration-27", query),
                                 {"hits": [], "truncated": False})

    def test_overlap_in_reading_order_and_one_more_hit(self):
        reading = ("Test", "urn:test", {"1": "B, a\u0301 b"})
        with patch.object(patristics, "read_edition", return_value=reading):
            result = patristics.adjacent_pair("test", "a b", limit=2)
            self.assertFalse(result["truncated"])
            self.assertEqual([(h["start"], h["end"], h["form"], h["reversed"])
                              for h in result["hits"]],
                             [(0, 5, "B, a\u0301", True), (3, 7, "a\u0301 b", False)])
            self.assertEqual(patristics.adjacent_pair("test", "a b", limit=1),
                             {"hits": result["hits"][:1], "truncated": True})

    def test_pair_and_limit_bounds(self):
        for query in ("...", "one", "one two three"):
            with self.subTest(query=query), self.assertRaises(ValueError):
                patristics.adjacent_pair("oration-27", query)
        for limit in (0, True, 1001):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                patristics.adjacent_pair("oration-27", "μοναι πολλαι", limit=limit)
