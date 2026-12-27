"""Chapter selection in Athanasius, Against the Arians III (Bright, 1884)."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


class AriansThreeLocatorTests(unittest.TestCase):
    def assert_rejected(self, reference, message, *options):
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err), self.assertRaises(SystemExit) as status:
            patristics.main(["arians-3", reference, *options])
        self.assertEqual(status.exception.code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertIn(message, err.getvalue())
        self.assertNotIn("TEI header", err.getvalue())

    def test_empty_reference_in_each_mode(self):
        for options in ([], ["--search", "Bright"], ["--search", "Bright", "--diagnose"],
                        ["--phrase", "Bright"]):
            with self.subTest(options=options):
                self.assert_rejected("", "No section in arians-3 has an empty reference.", *options)

    def test_header_search_requires_omitted_reference(self):
        for selection, expected in (([], "TEI header"), (["62"], "No occurrence in reading text or notes.")):
            with self.subTest(selection=selection):
                with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
                    patristics.main(["arians-3", *selection, "--search", "Bright", "--diagnose"])
                self.assertEqual(out.getvalue().splitlines()[2:], [expected])

    def test_omission_and_exact_chapter(self):
        title, urn, sections = patristics.read_edition("arians-3")
        chapters = [str(n) for n in range(1, 68)]
        self.assertEqual(list(sections), chapters)
        for selection, refs in (([], chapters), (["62"], ["62"])):
            with self.subTest(selection=selection):
                with redirect_stdout(StringIO()) as out:
                    patristics.main(["arians-3", *selection])
                rows = "".join(f"\n[{ref}] {sections[ref]}\n" for ref in refs)
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{rows}")
        self.assert_rejected("62.1", "No section 62.1 in arians-3.")
