"""Section selection in Gregory of Nazianzus, Oration 29 (Mason, 1899)."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


class Oration29LocatorTests(unittest.TestCase):
    def test_empty_and_missing_sections_are_rejected(self):
        for reference, message in (
            ("", "No section in oration-29 has an empty reference."),
            ("22", "No section 22 in oration-29."),
        ):
            for options in ([], ["--search", "Hort"], ["--search", "Hort", "--diagnose"],
                            ["--phrase", "Hort"]):
                with self.subTest(reference=reference, options=options):
                    out, err = StringIO(), StringIO()
                    with redirect_stdout(out), redirect_stderr(err), self.assertRaises(SystemExit) as exit_status:
                        patristics.main(["oration-29", reference, *options])
                    self.assertEqual(exit_status.exception.code, 2)
                    self.assertEqual(out.getvalue(), "")
                    self.assertIn(message, err.getvalue())

    def test_omitted_reference_reads_all_sections(self):
        title, urn, sections = patristics.read_edition("oration-29")
        self.assertEqual(list(sections), [str(n) for n in range(1, 22)])
        out = StringIO()
        with redirect_stdout(out):
            patristics.main(["oration-29"])
        body = "".join(f"\n[{ref}] {text}\n" for ref, text in sections.items())
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{body}")

    def test_hort_occurs_only_in_notes_within_the_selected_scope(self):
        title, urn, _ = patristics.read_edition("oration-29")
        for args, expected in (
            ([], ["No matching sections."]),
            (["--diagnose"], ["[1] Footnote 7", "[17] Footnote 9"]),
            (["17", "--diagnose"], ["[17] Footnote 9"]),
        ):
            with self.subTest(args=args):
                out = StringIO()
                with redirect_stdout(out), redirect_stderr(StringIO()):
                    patristics.main(["oration-29", *args, "--search", "Hort"])
                self.assertEqual(out.getvalue().splitlines(), [title, urn, *expected])
