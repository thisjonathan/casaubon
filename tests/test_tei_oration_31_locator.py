"""Section selection in Gregory of Nazianzus, Oration 31 (Mason, 1899).

Unchanged search term from §8, footnote 10, Open Greek and Latin,
First1KGreek, CC BY-SA 4.0.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


class Oration31LocatorTests(unittest.TestCase):
    def test_empty_and_missing_sections_are_rejected(self):
        for reference, message in (
            ("", "No section in oration-31 has an empty reference."),
            ("34", "No section 34 in oration-31."),
        ):
            for options in ([], ["--search", "John"], ["--search", "John", "--diagnose"],
                            ["--phrase", "John"]):
                with self.subTest(reference=reference, options=options):
                    out, err = StringIO(), StringIO()
                    with redirect_stdout(out), redirect_stderr(err), self.assertRaises(SystemExit) as status:
                        patristics.main(["oration-31", reference, *options])
                    self.assertEqual(status.exception.code, 2)
                    self.assertIn(message, err.getvalue())
                    self.assertEqual(out.getvalue(), "")

    def test_omitted_reference_reads_all_sections_and_eight_reads_one(self):
        title, urn, sections = patristics.read_edition("oration-31")
        chapters = [str(n) for n in range(1, 34)]
        self.assertEqual(list(sections), chapters)
        for args, refs in (([], chapters), (["8"], ["8"])):
            with self.subTest(args=args):
                with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                    patristics.main(["oration-31", *args])
                body = "".join(f"\n[{ref}] {sections[ref]}\n" for ref in refs)
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{body}")
                self.assertEqual(err.getvalue(), "")

    def test_john_in_section_eight_occurs_only_in_a_footnote(self):
        title, urn, _ = patristics.read_edition("oration-31")
        for options, result in (([], "No matching sections."), (["--diagnose"], "[8] Footnote 10")):
            with self.subTest(options=options):
                with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                    patristics.main(["oration-31", "8", "--search", "John", *options])
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{result}\n")
                self.assertEqual(err.getvalue(), "Reading text includes quotations and may include editorial prose.\n")
