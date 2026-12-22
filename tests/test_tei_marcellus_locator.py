"""Page breaks in the pinned reading text of Against Marcellus."""

from contextlib import redirect_stdout
import inspect
import io
import unittest
from unittest.mock import patch

from casaubon import patristics


class MarcellusLocatorTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "marcellus_locator"))

    def test_facsimile_changes_inside_one_quotation(self):
        left = ("eusebiuswerke04euse_0080",)
        right = ("eusebiuswerke04euse_0081",)
        text = patristics.read_edition("marcellus")[2]["2.2.41"]
        self.assertEqual((len(text), text[164]), (557, " "))
        for start, end, facs in [(163, 164, left), (165, 166, right),
                                 (163, 166, left + right), (163, 165, left),
                                 (164, 166, right)]:
            with self.subTest(start=start, end=end):
                self.assertEqual(patristics.marcellus_locator("2.2.41", start, end),
                                 {"facs": facs, "n": ("43v",)})
                self.assertEqual(patristics.marcellus_structure("2.2.41", start, end),
                                 dict(region="quote", quote_span=(36, 489), brackets="outside"))

    def test_independent_series_skip_missing_folio(self):
        self.assertEqual(patristics.marcellus_locator("1.1.2", 0, 589), {
            "facs": ("eusebiuswerke04euse_0037", "eusebiuswerke04euse_0038"),
            "n": ("29r", "30r"),
        })
        self.assertEqual(patristics.marcellus_locator("1.1.2", 567, 570),
                         {"facs": ("eusebiuswerke04euse_0038",), "n": ("29r", "30r")})

    def test_division_break_and_terminal_marker(self):
        sections = patristics.read_edition("marcellus")[2]
        self.assertEqual(patristics.marcellus_locator("2.2.26", 0, len(sections["2.2.26"]))["facs"],
                         ("eusebiuswerke04euse_0075",))
        self.assertEqual(patristics.marcellus_locator("2.2.27", 0, 1),
                         {"facs": ("eusebiuswerke04euse_0078",), "n": ("42v",)})
        self.assertEqual(patristics.marcellus_locator("2.4.31", 0, len(sections["2.4.31"])),
                         {"facs": ("eusebiuswerke04euse_0096",), "n": ("48r",)})

    def test_exact_section_and_nonblank_bounds(self):
        for ref in ("2.2.45", "2.2", "2-2.41", "0081", "43v"):
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                patristics.marcellus_locator(ref, 0, 1)
        for start, end in [(164, 165), (-1, 1), (556, 558), (1, 1), (2, 1),
                           (False, 1), (0, 1.0)]:
            with self.subTest(start=start, end=end), self.assertRaises(ValueError):
                patristics.marcellus_locator("2.2.41", start, end)

    def test_digest_is_checked(self):
        entry = dict(patristics.editions()["marcellus"], sha256="0" * 64)
        with patch.object(patristics, "editions", return_value={"marcellus": entry}):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                patristics.marcellus_locator("2.2.41", 163, 164)


class MarcellusPairedLocatorTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "marcellus_locator"))
        self.assertIn("paired", inspect.signature(patristics.marcellus_locator).parameters)

    def test_pairs_inside_one_quotation(self):
        left = ("eusebiuswerke04euse_0080", "43v")
        right = ("eusebiuswerke04euse_0081", "43v")
        for start, end, expected in [(163, 164, (left,)), (165, 166, (right,)),
                                     (163, 166, (left, right)), (163, 165, (left,)),
                                     (164, 166, (right,))]:
            with self.subTest(start=start, end=end):
                self.assertEqual(patristics.marcellus_locator("2.2.41", start, end, paired=True),
                                 expected)
        title, urn, sections = patristics.read_edition("marcellus")
        self.assertEqual(patristics.quotation_spans("marcellus", "2.2.41", include_rend=True),
                         [(36, 489, "blockquote")])
        output = io.StringIO()
        with redirect_stdout(output):
            patristics.main(["marcellus", "2.2.41"])
        self.assertEqual(output.getvalue(), f"{title}\n{urn}\n\n[2.2.41] {sections['2.2.41']}\n")

    def test_facsimile_changes_before_folio(self):
        self.assertEqual(patristics.marcellus_locator("1.1.2", 0, 589, paired=True), (
            ("eusebiuswerke04euse_0037", "29r"),
            ("eusebiuswerke04euse_0038", "29r"),
            ("eusebiuswerke04euse_0038", "30r"),
        ))

    def test_inheritance_and_terminal_break(self):
        sections = patristics.read_edition("marcellus")[2]
        self.assertEqual(sections["1.Pin.1"][9], "\n")
        for ref, start, end, facs, n in [
            ("1.Pin.1", 8, 11, "eusebiuswerke04euse_0037", "29r"),
            ("2.2.27", 0, 1, "eusebiuswerke04euse_0078", "42v"),
            ("2.4.31", 0, len(sections["2.4.31"]), "eusebiuswerke04euse_0096", "48r"),
        ]:
            with self.subTest(ref=ref):
                self.assertEqual(patristics.marcellus_locator(ref, start, end, paired=True),
                                 ((facs, n),))

    def test_paired_span_validation(self):
        for ref, start, end in [("2.2.45", 0, 1), ("1.Pin.1", 9, 10), ("2.2.41", 164, 165),
                                ("2.2.41", -1, 1), ("2.2.41", 556, 558), ("2.2.41", 1, 1)]:
            with self.subTest(ref=ref, start=start, end=end), self.assertRaises(ValueError):
                patristics.marcellus_locator(ref, start, end, paired=True)
