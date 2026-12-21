"""Gregory of Nazianzus, Oration 27, oration-27 §§1, 6, 8, 9 (Mason, 1899).

Short excerpts from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Reading text omits notes and collapses whitespace. Search folds case and accents.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg007/tlg2022.tlg007.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
import io
import unittest

from casaubon import patristics


CAUTION = "Reading text includes quotations and may include editorial prose.\n"


class Oration27VoiceTests(unittest.TestCase):
    def capture(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            patristics.main(list(args))
        return out.getvalue(), err.getvalue()

    def test_editorial_prose_search_warns_on_stderr(self):
        plain, plain_err = self.capture("oration-27", "9")
        self.assertEqual(plain_err, "")
        out, err = self.capture("oration-27", "--search", "doubtful whether")
        self.assertEqual(out, plain)
        self.assertIn("\n[9] ", out)
        self.assertIn("doubtful whether", out)
        self.assertEqual(err, CAUTION)

    def test_search_warns_once_across_matching_sections(self):
        title, urn, sections = patristics.read_edition("oration-27")
        out, err = self.capture("oration-27", "--search", "Παῦλος")
        self.assertEqual(err, CAUTION)
        self.assertEqual(out, f"{title}\n{urn}\n\n[1] {sections['1']}\n\n[8] {sections['8']}\n")

    def test_quotation_note_and_continuation(self):
        title, urn, sections = patristics.read_edition("oration-27")
        for term, ref, phrase in (
            ("ἀπόστολοι", "8", "Μῆ πάντες ἀπόστολοι ; μὴ πάντες προφῆται ;"),
            ("Παῦλος καλεῖ", "1", "Παῦλος καλεῖ"),
        ):
            with self.subTest(term=term):
                out, err = self.capture("oration-27", "--search", term)
                self.assertEqual(out, f"{title}\n{urn}\n\n[{ref}] {sections[ref]}\n")
                self.assertIn(phrase, out)
                self.assertEqual(err, CAUTION)
        out, err = self.capture("oration-27", "--search", "ἐξ οὐκ ὄντων")
        self.assertEqual(out, f"{title}\n{urn}\nNo matching sections.\n")
        self.assertEqual(err, CAUTION)

    def test_concordance_keeps_caution_on_stdout(self):
        out, err = self.capture("--concordance", "doubtful whether")
        self.assertEqual(err, "")
        self.assertTrue(out.startswith(CAUTION + "oration-27 [9] "))
        self.assertIn("[534:550]", out)
