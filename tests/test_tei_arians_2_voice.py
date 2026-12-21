"""Athanasius, Against the Arians II, arians-2 §§8, 22, 32, 34, 68 (Bright, 1884).

Short excerpts from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Whitespace collapsed, spelling and punctuation unchanged.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg131/tlg2035.tlg131.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


KEY = "arians-2"


class AriansTwoVoiceTests(unittest.TestCase):
    def test_objections_in_xml_order(self):
        self.assertTrue(hasattr(patristics, "marginal_notes"))
        notes = patristics.marginal_notes(KEY, "68")
        self.assertEqual([(n["placement"], n["text"]) for n in notes], [
            ("division", "Arian obj."),
            ("paragraph", "Cp.de Incarn. 44."),
            ("paragraph", "Heb. ix. 26. John xviii. 5."),
            ("paragraph", "Matt. xx. 28."),
            ("paragraph", "iii. 33."),
            ("division", "Cp. c. 56."),
        ])
        self.assertIn(dict(note=4, placement="paragraph", text="Arian obj.", deleted=()),
                      patristics.marginal_notes(KEY, "34"))
        self.assertEqual(patristics.marginal_notes(KEY, "32")[-1]["text"], "Arian. obj.")
        self.assertEqual(patristics.marginal_notes("decrees-lat", "1.4"), [])
        with self.assertRaises(ValueError):
            patristics.marginal_notes(KEY, "83")

    def test_deleted_suggestions(self):
        self.assertTrue(hasattr(patristics, "marginal_notes"))
        sections = patristics.read_edition(KEY)[2]
        for ref, ordinal, suggestion, form in [
            ("8", 1, "Qu. λειτουργίᾳ.", "λειτουργίᾳ"),
            ("22", 9, "Qu. κτίσμασιν εὐρεθ. ὥσπερ καὶ τὰ βλεπ. πρὸς ἐ. διαφ, δείκν.",
             "κτίσμασιν εὐρεθ."),
        ]:
            with self.subTest(reference=ref):
                notes = patristics.marginal_notes(KEY, ref)
                self.assertEqual([(n["note"], n["text"], n["deleted"])
                                  for n in notes if n["deleted"]], [(ordinal, "", (suggestion,))])
                self.assertNotIn(form, sections[ref])
        self.assertIn("λειτουργείᾳ", sections["8"])

    def test_reading_search_and_quotation_markup(self):
        title, urn, _ = patristics.read_edition(KEY)
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
            patristics.main([KEY, "--search", "Arian obj."])
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\nNo matching sections.\n")
        self.assertEqual(patristics.quotation_spans(KEY, "68"), [])
