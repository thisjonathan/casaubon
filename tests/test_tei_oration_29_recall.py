"""Gregory of Nazianzus, Oration 29 §§16–18 (Mason, 1899), oration-29.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. The reading view omits
marked notes and collapses whitespace. Short queries simplify accents and
punctuation. The displayed slice preserves the spelling and comma.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg009/tlg2022.tlg009.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
import inspect
from io import StringIO
import unittest

from casaubon import library, patristics


class Oration29RecallTests(unittest.TestCase):
    def setUp(self):
        self.verse = library.read_book("wh")["1:1"]
        self.title, self.urn, self.sections = patristics.read_edition("oration-29")

    def output(self, *args):
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
            patristics.main(["oration-29", *args])
        return out.getvalue()

    def test_john_with_and_without_the_commas(self):
        self.assertIn("whole_words", inspect.signature(patristics.concordance).parameters)
        text = self.sections["17"]
        self.assertEqual(len(self.verse.split()), 17)
        self.assertEqual(text[173:242].count(","), 2)
        self.assertEqual(text[217:226], "θεόν, καὶ")
        self.assertEqual(self.output("17", "--search", "θεον, και"),
                         f"{self.title}\n{self.urn}\n\n[17] {text}\n")
        for term, start, end in [(self.verse, 173, 242), ("θεον και", 217, 226)]:
            with self.subTest(term=term):
                self.assertEqual(self.output("17", "--search", term),
                                 f"{self.title}\n{self.urn}\nNo matching sections.\n")
                self.assertEqual(patristics.concordance(term, edition="oration-29",
                                                        reference="17")["hits"], [])
                result = patristics.concordance(term, edition="oration-29", reference="17",
                                                whole_words=True)
                self.assertEqual([(h["start"], h["end"], h["form"]) for h in result["hits"]],
                                 [(start, end, text[start:end])])
                expected = f"oration-29 [17] {self.urn} [{start}:{end}] {text[start:end]}"
                self.assertEqual(self.output("17", "--phrase", term, "--width",
                                             str(end - start), "--limit", "1").splitlines()[1:],
                                 [expected])

    def test_phrase_requires_a_word_even_when_folding_removes_the_query(self):
        self.assertIn("whole_words", inspect.signature(patristics.concordance).parameters)
        for term in ("", "   ", "\u0301", "...", "17"):
            with self.subTest(term=term):
                with self.assertRaisesRegex(ValueError, "at least one word"):
                    patristics.concordance(term, edition="oration-29", reference="17",
                                           whole_words=True)
                with redirect_stderr(StringIO()) as err, self.assertRaises(SystemExit) as status:
                    patristics.main(["oration-29", "17", "--phrase", term])
                self.assertEqual(status.exception.code, 2)
                self.assertIn("at least one word", err.getvalue())

    def test_width_error_identifies_the_original_span_and_required_width(self):
        for term, span, width in [(self.verse, "173:242", 69), ("θεον και", "217:226", 9)]:
            with self.subTest(term=term):
                with redirect_stderr(StringIO()) as err, self.assertRaises(SystemExit) as status:
                    patristics.main(["oration-29", "17", "--phrase", term, "--width", str(len(term))])
                self.assertEqual(status.exception.code, 2)
                self.assertIn(f"oration-29 [17] [{span}]", err.getvalue())
                self.assertIn(f"--width {width}", err.getvalue())

    def test_substitution_word_edges_section_break_and_note(self):
        opening = self.verse.split()[:5]
        self.assertIn("[173:191]", self.output("17", "--phrase", " ".join(opening)))
        self.assertTrue(self.sections["16"].endswith("ἡμᾶς."))
        self.assertTrue(self.sections["17"].startswith("Ἡμεῖς "))
        notes = patristics.lookup_notes("oration-29", "Hort", reference="17")
        self.assertEqual([hit["note"] for hit in notes["hits"]], [9])
        for term in (" ".join(opening[:4] + ["θεος"]), "εον και", "θεον κα",
                     "ημας ημεις", "Hort"):
            with self.subTest(term=term):
                self.assertEqual(self.output("--phrase", term).splitlines()[1:], ["No matches."])

    def test_only_a_further_hit_truncates(self):
        args = ("--phrase", "θεον και", "--width", "9", "--limit")
        both = self.output(*args, "2").splitlines()[1:]
        self.assertEqual(len(both), 2)
        self.assertIn("[17] " + self.urn + " [217:226]", both[0])
        self.assertIn("[18] " + self.urn + " [773:781]", both[1])
        self.assertEqual(self.output(*args, "1").splitlines()[1:],
                         [both[0], "Truncated after 1 matches."])
