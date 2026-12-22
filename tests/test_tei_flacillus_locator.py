"""Reference scope in the First1KGreek reader for Eusebius' Letter to Flacillus."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


class FlacillusLocatorTests(unittest.TestCase):
    def test_invalid_references_produce_no_reading(self):
        for reference in ("", "1.1"):
            for options in ([], ["--search", "Klostermann"],
                            ["--search", "Klostermann", "--diagnose"],
                            ["--phrase", "Klostermann"]):
                args = ["flacillus", reference, *options]
                with self.subTest(args=args):
                    out = StringIO()
                    err = StringIO()
                    with redirect_stdout(out), redirect_stderr(err):
                        with self.assertRaises(SystemExit) as error:
                            patristics.main(args)
                    self.assertEqual(error.exception.code, 2)
                    self.assertIn("No section", err.getvalue())
                    self.assertEqual(out.getvalue(), "")

    def test_header_is_only_in_whole_edition_diagnostics(self):
        for selector, expected in [([], "TEI header"),
                                   (["1"], "No occurrence in reading text or notes.")]:
            with self.subTest(selector=selector):
                out = StringIO()
                with redirect_stdout(out), redirect_stderr(StringIO()):
                    patristics.main(["flacillus", *selector, "--search", "Klostermann",
                                     "--diagnose"])
                self.assertEqual(out.getvalue().splitlines()[2:], [expected])

    def test_exact_reference_prints_the_complete_letter(self):
        title, urn, sections = patristics.read_edition("flacillus")
        out = StringIO()
        with redirect_stdout(out):
            patristics.main(["flacillus", "1"])
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\n\n[1] {sections['1']}\n")

    def test_omitted_reference_prints_the_complete_edition(self):
        title, urn, sections = patristics.read_edition("flacillus")
        out = StringIO()
        with redirect_stdout(out):
            patristics.main(["flacillus"])
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\n\n[1] {sections['1']}\n")
