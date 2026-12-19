"""Whole-word lookup and the excerpt frequency index."""

import json
import unittest
from dataclasses import replace

from casaubon import catalog
from tests.test_sources import invoke


def records(*args):
    return json.loads(invoke("-m", "casaubon", "catalog", "--json", *args))


class ConcordanceTests(unittest.TestCase):
    def test_original_spans_and_word_boundaries(self):
        self.assertTrue(hasattr(catalog, "concordance"))
        excerpt = "Σο\u0301ς,σοσ·σοσσ σος\u0301!"
        passage = replace(catalog.load()[0], excerpt=excerpt, gloss="solus")
        (row,) = catalog.concordance([passage], "ΣΌΣ")
        self.assertEqual(row["word"], "σοσ")
        self.assertEqual(row["count"], 3)
        self.assertEqual(
            [(h["start"], h["end"], h["form"]) for h in row["occurrences"]],
            [(0, 4, "Σο\u0301ς"), (5, 8, "σοσ"), (14, 18, "σος\u0301")],
        )
        self.assertEqual(catalog.concordance([passage], "solus"), [])
        self.assertEqual(catalog.concordance([passage], "σο"), [])

    def test_filters_and_repeated_words(self):
        filters = ("--case", "01", "--document", "325", "--language", "la",
                   "--grant", "!created(word)")
        self.assertEqual(records("--word", "NON", *filters), [
            {"word": "non", "count": 1, "occurrences": [
                {"id": "nicaea-latin", "start": 6, "end": 9, "form": "non"}
            ]}
        ])
        self.assertEqual(records("--word", "non", "--case", "04"), [])
        self.assertEqual(records("--word", "suffered"), [])
        self.assertEqual(records("--word", "fact", *filters), [])
        self.assertEqual(records("--word", "non", "--document", "325",
                                 "--grant", "created(word)"), [])
        self.assertEqual(records("--frequencies", "--case", "13", "--language", "grc"), [])
        self.assertEqual(invoke("-m", "casaubon", "catalog", "--word", "absent"),
                         "No matching words.\n")

    def test_frequency_order_references_and_text(self):
        index = records("--frequencies")
        self.assertEqual(index, sorted(index, key=lambda r: (-r["count"], r["word"])))
        excerpts = {p.id: p.excerpt for p in catalog.load()}
        for row in index:
            self.assertEqual(row["count"], len(row["occurrences"]))
            for hit in row["occurrences"]:
                self.assertEqual(excerpts[hit["id"]][hit["start"]:hit["end"]], hit["form"])
                self.assertEqual(catalog.fold(hit["form"]), row["word"])
        (flesh,) = records("--word", "ΣΑΡΚΙ")
        self.assertIn(flesh, index)
        self.assertEqual(
            [(h["id"], h["form"]) for h in flesh["occurrences"]],
            [("cyril-cross", "σαρκὶ"), ("cyril-cross", "σαρκὶ"), ("gregory-passion", "σαρκί")],
        )
        (pro,) = records("--word", "προ\u0301")
        self.assertIn(pro, index)
        self.assertEqual(pro["count"], 2)
        self.assertEqual(invoke("-m", "casaubon", "catalog", "--word", "ΠΡΟ"),
                         "προ  2\n  arius-ages[7:10] πρὸ\n  arius-ages[22:25] πρὸ\n")
        text = invoke("-m", "casaubon", "catalog", "--frequencies", "--document", "Arius")
        self.assertIn("προ  2\n  arius-ages[7:10] πρὸ", text)

    def test_invalid_queries(self):
        for args in (("--word", ""), ("--word", "\u0301"), ("--word", "non est"),
                     ("--word", "est,"), ("--word", "est", "--frequencies"),
                     ("gloss", "--frequencies"), ("gloss", "--word", "est")):
            with self.subTest(args=args):
                error = invoke("-m", "casaubon", "catalog", *args, ok=False)
                self.assertTrue(error.strip())
                self.assertNotIn("Traceback", error)
