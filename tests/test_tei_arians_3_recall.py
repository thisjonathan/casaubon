"""Athanasius, Against the Arians III, arians-3 §§25–26, 54 (Bright, 1884).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading text omits notes
and deletions and collapses whitespace. Queries vary accents, case and
punctuation. The short pair crosses a closing quotation mark only in §54.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml

python3.12 -B -m casaubon.patristics arians-3 --phrase 'τεταρακται και' --width 16 --limit 1

Both the folded query and each displayed original span must fit the width
(1–240 code points, default 80). The limit counts hits (1–1000, default 20).
Only a further occurrence triggers the truncation notice.
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import library, patristics


KEY = "arians-3"
PAIR = "τεταρακται και"


class AriansThreeRecallTests(unittest.TestCase):
    def output(self, *args):
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
            patristics.main([KEY, *args])
        return out.getvalue().splitlines()

    def test_john_and_reduced_pair_in_section_26(self):
        _, urn, sections = patristics.read_edition(KEY)
        text = sections["26"]
        self.assertEqual(text[986:1001], "τετάρακται· καὶ")
        verse = library.read_book("wh")["12:27"]
        for query, start, end in [(verse, 971, 1087), (PAIR, 986, 1001)]:
            with self.subTest(query=query):
                self.assertEqual(self.output("26", "--search", query)[-1],
                                 "No matching sections.")
                self.assertEqual(patristics.concordance(
                    query, edition=KEY, reference="26", width=116)["hits"], [])
                self.assertEqual(self.output("26", "--phrase", query, "--width",
                                             str(end - start))[1:],
                                 [f"{KEY} [26] {urn} [{start}:{end}] {text[start:end]}"])
        self.assertIn(f"[26] {text}", self.output("26", "--search", "τεταρακται· και"))

    def test_order_word_edges_adjacency_and_section_boundary(self):
        sections = patristics.read_edition(KEY)[2]
        self.assertTrue(sections["25"].endswith("λεγόμενοι."))
        self.assertTrue(sections["26"].startswith("26. Ἰδοὺ "))
        for query in ("και τεταρακται", "εταρακται και", "τεταρακται τι", "λεγομενοι ιδου"):
            with self.subTest(query=query):
                self.assertEqual(patristics.concordance(query, edition=KEY, whole_words=True),
                                 {"hits": [], "truncated": False})

    def test_original_separators_and_truncation(self):
        result = patristics.concordance("ΤΕΤΑΡΑΚΤΑΙʼΚΑΙ", edition=KEY, whole_words=True,
                                        width=16, limit=2)
        self.assertEqual([(h["reference"], h["start"], h["end"], h["form"])
                          for h in result["hits"]],
                         [("26", 986, 1001, "τετάρακται· καὶ"),
                          ("54", 340, 356, "τετάρακται·” καὶ")])
        self.assertFalse(result["truncated"])
        limited = patristics.concordance(PAIR, edition=KEY, whole_words=True,
                                         width=16, limit=1)
        self.assertEqual(limited, {"hits": result["hits"][:1], "truncated": True})
        self.assertEqual(self.output("--phrase", PAIR, "--width", "16", "--limit", "1")[-1],
                         "Truncated after 1 matches.")

    def test_query_and_original_span_bounds(self):
        for query in ("", "· 26. ”", "α" * 241):
            with self.subTest(query=query), self.assertRaises(ValueError):
                patristics.concordance(query, edition=KEY, whole_words=True, width=240)
        with self.assertRaisesRegex(ValueError, r"arians-3 \[54\] \[340:356\].*--width 16"):
            patristics.concordance(PAIR, edition=KEY, whole_words=True, width=15)
