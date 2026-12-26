"""Gregory of Nazianzus, Oration 30, oration-30 §§2, 4–6, 12 (Mason, 1899).

Short forms from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Whitespace collapses. Comparison folds case and accents, preserving source forms.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
from pathlib import Path
import unittest
from unittest.mock import patch

from casaubon import patristics


KEY = "oration-30"
TERM = "κτίζειν"
CAUTION = "Reading text includes quotations and may include editorial prose.\n"


class Oration30VoiceTests(unittest.TestCase):
    def outer_notes(self, term, **options):
        self.assertIn("group_nested", signature(patristics.search_notes).parameters)
        return patristics.search_notes(KEY, term, group_nested=True, **options)

    def test_outer_ordinals_and_truncation(self):
        full = self.outer_notes(TERM, limit=3, width=len(TERM))
        self.assertEqual(full, {"hits": [
            dict(edition=KEY, reference=ref, note=n, form=TERM, context=TERM)
            for ref, n in [("2", 5), ("2", 12), ("12", 5)]
        ], "truncated": False})
        for query in (TERM, "ΚΤΙΖΕΙΝ"):
            self.assertEqual(self.outer_notes(query, limit=2, width=len(TERM)),
                             {"hits": full["hits"][:2], "truncated": True})
        self.assertEqual(self.outer_notes("absentxyzzy"), {"hits": [], "truncated": False})
        separate = patristics.search_notes(KEY, TERM)
        self.assertEqual([h["note"] for h in separate["hits"]], [5, 13, 5])

    def test_physical_locations(self):
        for term, ref, ordinal in [
            ("μάχαιρα", "2", 11), ("plight", "4", 16), ("ἐγκατέλειπες", "6", 1),
        ]:
            with self.subTest(term=term):
                result = self.outer_notes(term)
                self.assertFalse(result["truncated"])
                self.assertEqual([(h["reference"], h["note"], h["form"])
                                  for h in result["hits"]], [(ref, ordinal, term)])
                context = result["hits"][0]["context"]
                self.assertIn(term, context)
                self.assertLessEqual(len(context), 80)
                if term == "μάχαιρα":
                    self.assertIn("cp Jer, xlvii 6 μάχαιρα). 2.ὄρη", context)

    def test_reading_search_and_quoted_forms(self):
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            patristics.main([KEY, "--search", TERM])
        self.assertEqual(out.getvalue(), "De Filio (Orat. 30)\n"
                         "urn:cts:greekLit:tlg2022.tlg010.1st1K-grc1\nNo matching sections.\n")
        self.assertEqual(err.getvalue(),
                         "Reading text includes quotations and may include editorial prose.\n")
        sections = patristics.read_edition(KEY)[2]
        self.assertEqual(sections["2"][53:69], "Κύριος ἔκτισέ με")
        self.assertEqual(sections["5"][1060:1071], "ἐγκατέλιπές")

    def test_search_warns_once_before_quoted_objection(self):
        title, urn, sections = patristics.read_edition(KEY)
        reading = f"{title}\n{urn}\n\n[2] {sections['2']}\n"
        args = [KEY, "--search", "Κύριος ἔκτισέ με"]
        # A shared buffer records the order of writes across both streams.
        with redirect_stdout(StringIO()) as combined, redirect_stderr(combined):
            patristics.main(args)
        self.assertEqual(combined.getvalue(), CAUTION + reading)

        for command, warning in ((args, CAUTION), ([KEY, "2"], "")):
            with self.subTest(command=command):
                with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                    patristics.main(command)
                self.assertEqual(out.getvalue(), reading)
                self.assertEqual(err.getvalue(), warning)

    def test_quoted_objection_concordance_keeps_warning_on_stdout(self):
        phrase = "Κύριος ἔκτισέ με"
        urn = patristics.read_edition(KEY)[1]
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            patristics.main(["--concordance", phrase, "--limit", "1", "--width", "16"])
        self.assertEqual(err.getvalue(), "")
        self.assertEqual(out.getvalue(), CAUTION + f"{KEY} [2] {urn} [53:69] {phrase}\n"
                         "Truncated after 1 matches.\n")

    def test_digest_and_bounds(self):
        with patch.object(Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                self.outer_notes(TERM)
        for options in ({"limit": 0}, {"limit": 1001}, {"width": 0},
                        {"width": 241}, {"width": len(TERM) - 1}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                self.outer_notes(TERM, **options)
        with self.assertRaises(ValueError):
            self.outer_notes("\u0301")
