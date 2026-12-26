"""Section selection in Gregory of Nazianzus, Oration 30 (Mason, 1899).

Unchanged search term from §4, footnote 16, Open Greek and Latin,
First1KGreek, CC BY-SA 4.0.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


class Oration30LocatorTests(unittest.TestCase):
    def test_invalid_references_fail_without_reading_output(self):
        for reference in ("", "22", " "):
            for options in ([], ["--search", "plight"], ["--search", "plight", "--diagnose"],
                            ["--phrase", "plight"]):
                with self.subTest(reference=reference, options=options):
                    out, err = StringIO(), StringIO()
                    with redirect_stdout(out), redirect_stderr(err), self.assertRaises(SystemExit) as exit_status:
                        patristics.main(["oration-30", reference, *options])
                    self.assertEqual(exit_status.exception.code, 2)
                    self.assertEqual(out.getvalue(), "")
                    self.assertIn("No section", err.getvalue())
                    self.assertIn("oration-30", err.getvalue())
                    if reference == "":
                        self.assertIn("empty reference", err.getvalue())

    def test_omitted_and_exact_chapter(self):
        title, urn, sections = patristics.read_edition("oration-30")
        chapters = [str(n) for n in range(1, 22)]
        self.assertEqual(list(sections), chapters)
        for args, refs in [([], chapters), (["9"], ["9"])]:
            with self.subTest(args=args), redirect_stdout(StringIO()) as out:
                patristics.main(["oration-30", *args])
                body = "".join(f"\n[{ref}] {sections[ref]}\n" for ref in refs)
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{body}")

    def test_diagnosis_respects_the_chapter_containing_the_note(self):
        title, urn, _ = patristics.read_edition("oration-30")
        for args, result in [
            ([], "No matching sections."),
            (["--diagnose"], "[4] Footnote 16"),
            (["4", "--diagnose"], "[4] Footnote 16"),
            (["9", "--diagnose"], "No occurrence in reading text or notes."),
        ]:
            with self.subTest(args=args):
                with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
                    patristics.main(["oration-30", *args, "--search", "plight"])
                self.assertEqual(out.getvalue().splitlines(), [title, urn, result])
