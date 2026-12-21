"""Athanasius, Against the Arians III, arians-3 §§9, 14, 20, 35, 57 (Bright, 1884).

Short forms from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Whitespace collapsed and queries varied in case and accents.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml
The paragraph deletion control is from arians-1 §22, same edition and license.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics
from casaubon.matching import fold


KEY = "arians-3"


class AriansThreeVoiceTests(unittest.TestCase):
    def test_alternative_and_reading(self):
        self.assertTrue(hasattr(patristics, "search_apparatus"))
        term = "ἀποστελλόμενα"
        result = patristics.search_apparatus(KEY, "ΑΠΟΣΤΕΛΛΟΜΕΝΑ", limit=1)
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["reference"], h["region"], h["form"]) for h in result["hits"]],
                         [("14", "deletion", term)])
        self.assertEqual(patristics.search_notes(KEY, term)["hits"], [])
        title, urn, sections = patristics.read_edition(KEY)
        self.assertFalse(any(fold(term) in fold(s) for s in sections.values()))
        self.assertEqual(sections["14"][561:575], "ἀποστελλόμενοι")
        self.assertEqual(patristics.quotation_spans(KEY, "14"), [])
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            patristics.main([KEY, "--search", term])
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\nNo matching sections.\n")
        self.assertEqual(err.getvalue(),
                         "Reading text includes quotations and may include editorial prose.\n")

    def test_regions_and_tails(self):
        self.assertTrue(hasattr(patristics, "search_apparatus"))
        for term, ref, region, context in [
            ("John xvii. 3; xiv. 6.", "9", "marginal", "John xvii. 3; xiv. 6."),
            ("De Incarn.29", "57", "marginal", "De Incarn.29 ."),
            ("οῦποτε", "35", "deletion", "Al. οῦποτε"),
        ]:
            with self.subTest(term=term):
                result = patristics.search_apparatus(KEY, term)
                self.assertEqual(result, dict(truncated=False, hits=[
                    dict(edition=KEY, reference=ref, region=region, form=term, context=context)
                ]))
        for term in ("Bright", "ἀποστελλόμενοι", "θάνατον ὑπομένειν"):
            self.assertEqual(patristics.search_apparatus(KEY, term)["hits"], [])
        sections = patristics.read_edition(KEY)[2]
        self.assertIn("θάνατον ὑπομένειν", sections["57"])
        self.assertEqual([(ref, fold(s).count(fold("οῦποτε"))) for ref, s in sections.items()
                          if fold("οῦποτε") in fold(s)], [("20", 1)])
        self.assertIn("οὔποτε", sections["20"])
        bare = patristics.search_apparatus("arians-1", "Benedd.")
        self.assertEqual([(h["reference"], h["region"]) for h in bare["hits"]],
                         [("22", "deletion")])

    def test_order_and_bounds(self):
        self.assertTrue(hasattr(patristics, "search_apparatus"))
        search = patristics.search_apparatus
        result = search(KEY, "al.", limit=3, width=3)
        self.assertTrue(result["truncated"])
        self.assertEqual([(h["reference"], h["region"], h["context"]) for h in result["hits"]],
                         [("14", "deletion", "Al."), ("31", "marginal", "al."),
                          ("33", "marginal", "al.")])
        complete = search(KEY, "al.", limit=7, width=3)
        self.assertEqual(len(complete["hits"]), 7)
        self.assertFalse(complete["truncated"])
        self.assertEqual(result["hits"], complete["hits"][:3])
        for opts in (dict(limit=0), dict(limit=1001), dict(limit=True),
                     dict(width=2), dict(width=241)):
            with self.assertRaises(ValueError):
                search(KEY, "al.", **opts)
        with self.assertRaises(ValueError):
            search(KEY, " \u0301 ")
