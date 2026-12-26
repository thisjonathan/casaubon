"""Athanasius, On the Incarnation §§15.5, 18.2–3, 42.1 (Robertson, 1893).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. The reading view
collapses whitespace. Search controls vary accents, order and punctuation.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml

The same credits and normalization apply to De decretis, decrees-grc §1.2
(Loeschke and Heinemann, 1918). The query omits the greater-than sign.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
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

    def test_phrase_help_examples_and_token_output(self):
        with redirect_stdout(StringIO()) as out, self.assertRaises(SystemExit) as status:
            patristics.main(["--help"])
        self.assertEqual(status.exception.code, 0)
        for key, ref, term, width, span, positions in (
            ("decrees-grc", "1.2", "ο του", "6", (9, 15), "[9:10] [12:15]"),
            ("incarnation", "18.2", "γινωσκητε οτι", "14", (303, 317), "[303:312] [314:317]"),
        ):
            with self.subTest(key=key):
                example = f"python3.12 -B -m casaubon.patristics {key} {ref} --phrase '{term}' --width {width} --tokens"
                self.assertIn(example, out.getvalue().splitlines())
                _, urn, sections = patristics.read_edition(key)
                a, b = span
                line = f"{key} [{ref}] {urn} [{a}:{b}] {sections[ref][a:b]}"
                for flags, suffix in (([], ""), (["--tokens"], f"  tokens {positions}")):
                    with redirect_stdout(StringIO()) as result:
                        patristics.main([key, ref, "--phrase", term, "--width", width, *flags])
                    self.assertEqual(result.getvalue().splitlines(), [
                        "Reading text includes quotations and may include editorial prose.",
                        line + suffix])

    def test_original_tokens_across_separators(self):
        self.assertIn("include_tokens", signature(patristics.concordance).parameters)
        for key, ref, term, width, spans, separator, region in (
            ("decrees-grc", "1.2", "ο του", 6, [(9, 10), (12, 15)], " >", "outside"),
            ("incarnation", "18.2", "γινωσκητε οτι", 14, [(303, 312), (314, 317)], ", ", "quote"),
        ):
            with self.subTest(key=key):
                text = patristics.read_edition(key)[2][ref]
                options = dict(edition=key, reference=ref, width=width, whole_words=True,
                               include_region=True, limit=1)
                plain = patristics.concordance(term, **options)
                hit, = plain["hits"]
                self.assertNotIn("tokens", hit)
                self.assertEqual(hit["region"], region)
                self.assertEqual(text[spans[0][1]:spans[1][0]], separator)
                tokens = [dict(start=a, end=b, form=text[a:b]) for a, b in spans]
                self.assertEqual(patristics.concordance(term, include_tokens=True, **options),
                                 {"hits": [dict(hit, tokens=tokens)], "truncated": False})
        with self.assertRaises(ValueError):
            patristics.concordance("οτι", include_tokens=True)
        with self.assertRaises(SystemExit) as error:
            self.output("--search", "οτι", "--tokens")
        self.assertEqual(error.exception.code, 2)

    def test_catalog_opening_in_both_sections(self):
        passage = next(p for p in catalog.load() if p.id == "cyril-cross")
        opening = " ".join(passage.excerpt.split()[:4])
        expected = [f"incarnation [{ref}] {self.urn} [{start}:{end}] {opening}"
                    for ref, start, end in [("15.5", 119, 137), ("42.1", 300, 318)]]
        self.assertEqual(self.output("--phrase", opening, "--width", "18").splitlines()[1:],
                         expected)
