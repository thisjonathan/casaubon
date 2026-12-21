"""Athanasius, Against the Arians I, arians-1 §§5–6, 57 (Bright, 1884).

Short forms unchanged from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


CAUTION = "Reading text includes reported speech. A match alone cannot identify the speaker.\n"


class AriansOneVoiceTests(unittest.TestCase):
    def test_search_help_explains_reading_text(self):
        with redirect_stdout(StringIO()) as out, self.assertRaises(SystemExit) as exit_info:
            patristics.main(["--help"])
        self.assertEqual(exit_info.exception.code, 0)
        self.assertIn(
            "--search SEARCH Find a substring, ignoring case and accents. "
            "The reading text includes embedded speech and omits marked notes "
            "and deletions. A match does not identify the speaker.",
            " ".join(out.getvalue().split()),
        )

    def test_search_warns_once_for_unmarked_reported_speech(self):
        title, urn, sections = patristics.read_edition("arians-1")
        term = "ἀπεσχοινισμέναι"
        self.assertEqual(sections["6"][987:1002], term)
        self.assertEqual(patristics.quotation_spans("arians-1", "6"), [])
        expected = f"{title}\n{urn}\n\n[6] {sections['6']}\n"
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            patristics.main(["arians-1", "--search", term])
        self.assertEqual(out.getvalue(), expected)
        self.assertEqual(err.getvalue(), CAUTION)

        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            patristics.main(["arians-1", "6"])
        self.assertEqual(out.getvalue(), expected)
        self.assertEqual(err.getvalue(), "")

    def test_embedded_speech_and_marginal_note(self):
        title, urn, sections = patristics.read_edition("arians-1")
        note = "Nicene Anathema"
        notes = patristics.lookup_notes("arians-1", note, reference="5")
        self.assertEqual([hit["note"] for hit in notes["hits"]], [6])

        self.assertEqual(sections["57"][326:335], "συγκρίνοι")
        for query, result in [("συγκρίνοι", f"\n[57] {sections['57']}"), (note, "No matching sections.")]:
            with self.subTest(query=query):
                with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                    patristics.main(["arians-1", "--search", query])
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n{result}\n")
                self.assertEqual(err.getvalue(), CAUTION)
