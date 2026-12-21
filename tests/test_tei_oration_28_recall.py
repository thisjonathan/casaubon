"""Gregory of Nazianzus, Oration 28, oration-28 §§1–2 (Mason, 1899).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. The reading view
collapses whitespace and omits notes. Queries simplify accents and
punctuation. The short matched excerpts retain the edition's spelling.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg008/tlg2022.tlg008.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
import io
import unittest

from casaubon import patristics


class Oration28RecallTests(unittest.TestCase):
    def setUp(self):
        parameters = signature(patristics.concordance).parameters
        self.assertIn("whole_words", parameters)
        self.assertIn("edition", parameters)
        self.assertIn("reference", parameters)

    def phrase(self, term, reference="1", **options):
        return patristics.concordance(term, edition="oration-28", reference=reference,
                                      whole_words=True, **options)

    def test_original_forms_and_section_offsets(self):
        _, urn, sections = patristics.read_edition("oration-28")
        for term, start, end, form in (
            ("λογος και", 242, 252, "λόγος· καὶ"),
            ("ο λογος και", 240, 252, "ὁ λόγος· καὶ"),
            ("το πνευμα το αγιον", 656, 674, "τὸ πνεῦμα τὸ ἅγιον"),
        ):
            with self.subTest(term=term):
                self.assertEqual(sections["1"][start:end], form)
                self.assertEqual(self.phrase(term, limit=1, width=end - start), {
                    "hits": [dict(edition="oration-28", urn=urn, reference="1",
                                  start=start, end=end, form=form, context=form)],
                    "truncated": False,
                })

    def test_words_sections_and_apparatus(self):
        notes = patristics.lookup_notes("oration-28", "favourite expression")
        self.assertEqual([(h["reference"], h["note"]) for h in notes["hits"]], [("1", 11)])
        sections = patristics.read_edition("oration-28")[2]
        self.assertTrue(sections["1"].endswith("παράδοξον."))
        self.assertTrue(sections["2"].startswith("Ἀνιόντι "))
        for term in ("το πνευμα της αληθειας", "ογος και", "λογος κα",
                     "λογος οταν", "favourite expression", "παραδοξον ανιοντι"):
            with self.subTest(term=term):
                self.assertEqual(self.phrase(term, reference=None),
                                 {"hits": [], "truncated": False})

    def test_scope_precedes_limit(self):
        result = self.phrase("λογος και", reference=None, limit=4)
        self.assertEqual([h["reference"] for h in result["hits"]], ["1", "13", "16", "24"])
        self.assertFalse(result["truncated"])
        self.assertEqual(self.phrase("λογος και", reference=None, limit=3),
                         {"hits": result["hits"][:3], "truncated": True})
        self.assertEqual(self.phrase("λογος και", reference="24", limit=1),
                         {"hits": result["hits"][3:], "truncated": False})
        for options in (dict(limit=0), dict(limit=1001), dict(reference="32"), dict(width=9)):
            with self.subTest(options=options), self.assertRaises(ValueError):
                self.phrase("λογος και", **options)
        with self.assertRaises(ValueError):
            patristics.concordance("λογος και", reference="1", whole_words=True)

    def test_phrase_help_explains_punctuation(self):
        out = io.StringIO()
        with redirect_stdout(out), self.assertRaises(SystemExit) as exit_status:
            patristics.main(["--help"])
        self.assertEqual(exit_status.exception.code, 0)
        help_text = " ".join(out.getvalue().split())
        self.assertIn("--phrase TERM", help_text)
        self.assertIn("within one section", help_text)
        self.assertIn("may cross a clause boundary", help_text)

    def test_phrase_and_literal_cli(self):
        def output(*args):
            out = io.StringIO()
            with redirect_stdout(out), redirect_stderr(io.StringIO()):
                patristics.main(["oration-28", *args])
            return out.getvalue()

        title, urn, sections = patristics.read_edition("oration-28")
        self.assertEqual(output("1", "--search", "λογος και"),
                         f"{title}\n{urn}\nNo matching sections.\n")
        self.assertEqual(output("1", "--search", "ο λογος και"),
                         f"{title}\n{urn}\nNo matching sections.\n")
        for term in ("ο λογος και", "Ὁ ΛΌΓΟΣ ΚΑΊ"):
            with self.subTest(term=term):
                self.assertTrue(output("1", "--phrase", term, "--width", "12").endswith(
                    f"oration-28 [1] {urn} [240:252] {sections['1'][240:252]}\n"))
        self.assertEqual(output("1", "--search", "ογος· κα"),
                         f"{title}\n{urn}\n\n[1] {sections['1']}\n")
        hit = f"oration-28 [1] {urn} [242:252] λόγος· καὶ\n"
        args = ("--phrase", "λογος και", "--limit", "1", "--width", "10")
        self.assertTrue(output("1", *args).endswith(hit))
        self.assertTrue(output(*args).endswith(hit + "Truncated after 1 matches.\n"))
        for args in (("--phrase", "..."), ("--phrase", "λογος", "--diagnose"),
                     ("--search", "λογος", "--phrase", "και")):
            with self.subTest(args=args), self.assertRaises(SystemExit) as error:
                output(*args)
            self.assertEqual(error.exception.code, 2)
