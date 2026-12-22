"""CLI section selection for Gregory of Nazianzus, Oration 27 (Mason, 1899).

The numeral in §9 is unchanged. Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg007/tlg2022.tlg007.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
import io
import unittest

from casaubon import patristics


class Oration27LocatorTests(unittest.TestCase):
    def rejected(self, reference, *options):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err), self.assertRaises(SystemExit) as exit_status:
            patristics.main(["oration-27", reference, *options])
        self.assertEqual(exit_status.exception.code, 2)
        self.assertEqual(out.getvalue(), "")
        return err.getvalue().splitlines()[-1]

    def test_empty_reference_is_identified_in_each_mode(self):
        for options in ([], ["--search", "10."], ["--search", "10.", "--diagnose"],
                        ["--phrase", "doubtful"]):
            with self.subTest(options=options):
                error = self.rejected("", *options)
                self.assertIn("No section in oration-27 has an empty reference.", error)

    def test_omission_and_exact_chapter(self):
        title, urn, sections = patristics.read_edition("oration-27")
        chapters = [str(n) for n in range(1, 10)]
        self.assertEqual(list(sections), chapters)
        self.assertEqual(len(sections["9"].splitlines()), 2)
        for args, refs in (([], chapters), (["9"], ["9"])):
            with self.subTest(args=args):
                out = io.StringIO()
                with redirect_stdout(out):
                    patristics.main(["oration-27", *args])
                expected = "".join(f"\n[{ref}] {sections[ref]}\n" for ref in refs)
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{expected}")

    def test_diagnostic_locations_for_exact_chapter_and_omission(self):
        title, urn, _ = patristics.read_edition("oration-27")
        chapter_notes = [f"[9] Footnote {n}" for n in (5, 29, 35, 43, 66)]
        earlier_notes = [
            "[2] Footnote 12", "[2] Footnote 19", "[3] Footnote 17", "[3] Footnote 20",
            "[5] Footnote 27", "[5] Footnote 38", "[6] Footnote 9", "[7] Footnote 14",
            "[7] Footnote 25", "[8] Footnote 11",
        ]
        for args, notes in ((["9"], chapter_notes), ([], earlier_notes + chapter_notes)):
            with self.subTest(args=args):
                out = io.StringIO()
                with redirect_stdout(out), redirect_stderr(io.StringIO()):
                    patristics.main(["oration-27", *args, "--search", "10.", "--diagnose"])
                self.assertEqual(out.getvalue().splitlines(),
                                 [title, urn, "[9] Reading text", *notes])

    def test_paragraph_and_inline_numeral_are_not_sections(self):
        self.assertIn("No section 9.2 in oration-27.", self.rejected("9.2"))
        self.assertIn("No section 10 in oration-27. “10.” appears inline in the second "
                      "paragraph of section 9.", self.rejected("10"))
