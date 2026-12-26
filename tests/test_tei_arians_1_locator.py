"""Chapter selection in Athanasius, Against the Arians I (Bright, 1884)."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


class AriansOneLocatorTests(unittest.TestCase):
    def assert_rejected(self, reference, message, *options):
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err), self.assertRaises(SystemExit) as exit_status:
            patristics.main(["arians-1", reference, *options])
        self.assertEqual(exit_status.exception.code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertIn(message, err.getvalue())

    def test_empty_reference_in_each_mode(self):
        for options in ([], ["--search", "λογος"], ["--search", "λογος", "--diagnose"],
                        ["--phrase", "λογος"]):
            with self.subTest(options=options):
                self.assert_rejected("", "No section in arians-1 has an empty reference.", *options)

    def test_omission_and_exact_chapter(self):
        title, urn, sections = patristics.read_edition("arians-1")
        chapters = [str(n) for n in range(1, 65)]
        self.assertEqual(list(sections), chapters)
        for args, refs in (([], chapters), (["12"], ["12"])):
            with self.subTest(args=args):
                with redirect_stdout(StringIO()) as out:
                    patristics.main(["arians-1", *args])
                expected = "".join(f"\n[{ref}] {sections[ref]}\n" for ref in refs)
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{expected}")

    def test_page_65_inside_chapter_62_is_not_a_chapter(self):
        self.assert_rejected("65", "No section 65 in arians-1.")
