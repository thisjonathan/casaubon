"""Athanasius, On the Incarnation §§15.5, 18.2–3, 42.1 (Robertson, 1893).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. The reading view
collapses whitespace. Search controls vary accents, order and punctuation.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import catalog, library, patristics


class IncarnationRecallTests(unittest.TestCase):
    def setUp(self):
        self.title, self.urn, self.sections = patristics.read_edition("incarnation")

    def output(self, *args):
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
            patristics.main(["incarnation", *args])
        return out.getvalue()

    def test_john_suffix_and_pair_across_comma(self):
        suffix = library.read_book("wh")["10:38"].split()[-13:]
        self.assertEqual(len(suffix), 13)
        self.assertEqual(suffix[3:5], ["γινωσκητε", "οτι"])
        text = self.sections["18.2"]
        self.assertEqual(text[303:317], "γινώσκητε, ὅτι")
        for term, start, end in [(" ".join(suffix), 289, 350), ("γινωσκητε οτι", 303, 317)]:
            with self.subTest(term=term):
                lines = self.output("18.2", "--phrase", term).splitlines()[1:]
                self.assertEqual(len(lines), 1)
                self.assertTrue(lines[0].startswith(f"incarnation [18.2] {self.urn} [{start}:{end}] "))
                self.assertIn(text[start:end], lines[0])
                self.assertEqual(self.output("18.2", "--search", term),
                                 f"{self.title}\n{self.urn}\nNo matching sections.\n")
        self.assertEqual(self.output("18.2", "--search", "γινωσκητε, οτι"),
                         f"{self.title}\n{self.urn}\n\n[18.2] {text}\n")

    def test_order_adjacency_and_boundaries(self):
        for term in ("οτι γινωσκητε", "γινωσκητε εν", "ινωσκητε οτι", "γινωσκητε οτ"):
            with self.subTest(term=term):
                self.assertEqual(self.output("18.2", "--phrase", term).splitlines()[1:],
                                 ["No matches."])
        self.assertTrue(self.sections["18.2"].endswith("Πατρί."))
        self.assertTrue(self.sections["18.3"].startswith("Ὡς "))
        self.assertEqual(self.output("--phrase", "πατρι ως").splitlines()[1:], ["No matches."])

    def test_phrase_bounds(self):
        for args in [("",), ("...",), ("α" * 241, "--width", "240"),
                     ("γινωσκητε οτι", "--width", "13"), ("οτι", "--limit", "1001")]:
            with self.subTest(args=args), self.assertRaises(SystemExit) as error:
                self.output("18.2", "--phrase", *args)
            self.assertEqual(error.exception.code, 2)
        with redirect_stdout(StringIO()) as out, self.assertRaises(SystemExit) as status:
            patristics.main(["--help"])
        self.assertEqual(status.exception.code, 0)
        help_text = " ".join(out.getvalue().split())
        self.assertIn("1–1000, default 20", help_text)
        self.assertIn("1–240, default 80", help_text)

    def test_catalog_opening_in_both_sections(self):
        passage = next(p for p in catalog.load() if p.id == "cyril-cross")
        opening = " ".join(passage.excerpt.split()[:4])
        expected = [f"incarnation [{ref}] {self.urn} [{start}:{end}] {opening}"
                    for ref, start, end in [("15.5", 119, 137), ("42.1", 300, 318)]]
        self.assertEqual(self.output("--phrase", opening, "--width", "18").splitlines()[1:],
                         expected)
