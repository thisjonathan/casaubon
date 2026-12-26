"""Printed pages and section offsets in the Latin De decretis excerpts."""

from contextlib import redirect_stderr
from io import StringIO
import unittest

from casaubon import patristics


class DecreesLatinPageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(patristics, "decrees_lat_page", None)))

    def test_leading_break_and_alternate_folio(self):
        page = patristics.decrees_lat_page(195)
        self.assertEqual(page, [
            ("1.6", 243, 324), ("1.7", 0, 391), ("1.8", 0, 482),
        ])
        self.assertNotIn("1.9", [ref for ref, _, _ in page])
        # The altpage1 milestone in 1.10 does not interrupt printed page 196.
        self.assertEqual(patristics.decrees_lat_page(196), [
            ("1.9", 0, 540), ("1.10", 0, 218), ("1.11", 0, 84),
        ])

    def test_first_marker_and_footnotes_before_second_break(self):
        first = patristics.decrees_lat_page(193)
        second = patristics.decrees_lat_page(194)
        self.assertEqual(first[0], ("1.1", 280, 576))
        self.assertEqual(first[-1], ("1.4", 0, 48))
        self.assertEqual(second[0], ("1.4", 49, 272))
        reading = patristics.read_edition("decrees-lat")[2]["1.4"]
        self.assertEqual(len(reading), second[0][2])
        notes = patristics.section_footnotes("decrees-lat", "1.4")
        self.assertEqual(len(notes), 2)
        for note in notes:
            self.assertNotIn(note["text"], reading)

    def test_last_page_and_bounds(self):
        self.assertEqual(patristics.decrees_lat_page(199)[-1], ("1.17", 0, 590))
        for page in (192, 200, "195", 195.0, True, None):
            with self.subTest(page=page), self.assertRaises(ValueError):
                patristics.decrees_lat_page(page)


class DecreesLatinSectionTests(unittest.TestCase):
    def test_printed_pages_by_section(self):
        self.assertTrue(callable(getattr(patristics, "decrees_lat_page_spans", None)))
        locate = patristics.decrees_lat_page_spans
        # From the Latin XML's paragraph text and pb markers, excluding notes.
        expected = {
            "1.1": [(None, 0, 279), ("193", 280, 576)],
            "1.2": [("193", 0, 439)],
            "1.3": [("193", 0, 308)],
            "1.4": [("193", 0, 48), ("194", 49, 272)],
            "1.5": [("194", 0, 463)],
            "1.6": [("194", 0, 242), ("195", 243, 324)],
            "1.7": [("195", 0, 391)],
            "1.8": [("195", 0, 482)],
            "1.9": [("196", 0, 540)],
            "1.10": [("196", 0, 218)],
            "1.11": [("196", 0, 84), ("197", 85, 484)],
            "1.12": [("197", 0, 329)],
            "1.13": [("197", 0, 150), ("198", 151, 450)],
            "1.14": [("198", 0, 606)],
            "1.15": [("198", 0, 68), ("199", 69, 268)],
            "1.16": [("199", 0, 295)],
            "1.17": [("199", 0, 590)],
        }
        sections = patristics.read_edition("decrees-lat")[2]
        self.assertEqual(list(sections), list(expected))
        for ref, text in sections.items():
            with self.subTest(reference=ref):
                spans = locate(ref)
                self.assertEqual(spans, expected[ref])
                self.assertEqual(" ".join(text[a:b] for _, a, b in spans), text)
        for ref in ("195", "1", "1.18", "1.6 "):
            with self.subTest(reference=ref), self.assertRaises(ValueError):
                locate(ref)

    def test_page_is_not_a_section(self):
        with redirect_stderr(StringIO()) as err, self.assertRaises(SystemExit) as error:
            patristics.main(["decrees-lat", "195"])
        self.assertEqual(error.exception.code, 2)
        self.assertIn("No section 195 in decrees-lat.", err.getvalue())
