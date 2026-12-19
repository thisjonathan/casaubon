"""Phrase windows retain original excerpt positions and existing filters."""

import json
import unittest
from dataclasses import replace

from casaubon import catalog
from tests.test_sources import invoke


def catalog_output(*args):
    return invoke("-B", "-m", "casaubon", "catalog", *args)


class PhraseTests(unittest.TestCase):
    def test_filter_abbreviations_with_phrase_options_registered(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        for full, value in (("--language", "la"), ("--grant", "!created(word)"), ("--case", "01")):
            for mode in ((), ("--frequencies",)):
                with self.subTest(full=full, mode=mode):
                    self.assertEqual(catalog_output(*mode, full[:3], value),
                                     catalog_output(*mode, full, value))
        self.assertEqual(
            catalog_output("--phrase", "προ προ", "--gap", "2", "--context", "0", "--limit", "1"),
            "arius-ages[7:25] πρὸ χρόνων καὶ πρὸ\n  πρὸ χρόνων καὶ πρὸ\n",
        )

    def test_catalog_windows(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))

        def query(*args):
            return json.loads(catalog_output("--json", "--phrase", *args))

        result = query("ουκ ην")
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["id"], h["form"], h["start"], h["end"]) for h in result["hits"]],
                         [("arius-before", "οὐκ ἦν", 51, 57), ("nicaea-before", "οὐκ ἦν", 16, 22)])
        filters = ("--language", "la", "--case", "01", "--document", "325",
                   "--grant", "!created(word)")
        (hit,) = query("FACTUM unius", "--context", "1", *filters)["hits"]
        self.assertEqual((hit["id"], hit["start"], hit["end"], hit["form"]),
                         ("nicaea-latin", 10, 23, "factum, unius"))
        self.assertEqual(hit["context"], "non factum, unius substantiae")
        self.assertEqual(query("fact unius", *filters)["hits"], [])
        self.assertEqual(query("born not made", *filters)["hits"], [])
        self.assertEqual(query("προ προ", "--gap", "1")["hits"], [])
        (hit,) = query("προ προ", "--gap", "2")["hits"]
        self.assertEqual(hit["form"], "πρὸ χρόνων καὶ πρὸ")
        self.assertEqual(hit["context"], "ὑπέστη πρὸ χρόνων καὶ πρὸ αἰώνων")
        self.assertEqual((hit["context_start"], hit["context_end"]), (0, 32))
        self.assertEqual([t["start"] for t in hit["tokens"]], [7, 22])

    def test_elision_marks_and_clipping(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        for apostrophe in ("’", "'", "᾽", "ʼ"):
            excerpt = f"Σο\u0301ς δ{apostrophe}ἐν, σοσ δ{apostrophe}ἐν!"
            p = replace(catalog.load()[0], excerpt=excerpt)
            hits = catalog.phrase_windows([p], "ΣΟΣ δ’ ἐν", context=0)["hits"]
            self.assertEqual([h["form"] for h in hits],
                             [f"Σο\u0301ς δ{apostrophe}ἐν", f"σοσ δ{apostrophe}ἐν"])
            for h in hits:
                self.assertEqual(h["context"], h["form"])
                self.assertEqual(excerpt[h["context_start"]:h["context_end"]], h["context"])
                for span in [h, *h["tokens"]]:
                    self.assertEqual(excerpt[span["start"]:span["end"]], span["form"])

    def test_overlaps_total_gap_and_truncation(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        p = replace(catalog.load()[0], excerpt="a a a a")
        result = catalog.phrase_windows([p], "a a a", gap=1, limit=4)
        self.assertEqual([[t["start"] for t in h["tokens"]] for h in result["hits"]],
                         [[0, 2, 4], [0, 2, 6], [0, 4, 6], [2, 4, 6]])
        self.assertFalse(result["truncated"])
        short = catalog.phrase_windows([p], "a a a", gap=1, limit=2)
        self.assertTrue(short["truncated"])
        self.assertEqual(short["hits"], result["hits"][:2])
        p = replace(p, excerpt="a b a b a")
        self.assertEqual(catalog.phrase_windows([p], "a a a", gap=1)["hits"], [])
        self.assertEqual(catalog.phrase_windows([p, p], "a a", gap=0)["hits"], [])

    def test_invalid_options(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        for args in (("--phrase", "…"), ("--gap", "0"), ("--word", "non", "--context", "2"),
                     ("--phrase", "et", "--gap", "-1"), ("--phrase", "et", "--limit", "0"),
                     ("--phrase", "et", "--frequencies"), ("--phrase", "et", "--context", "51"),
                     ("--phrase", "a " * 9), ("--phrase", "a", "--gap", "9"),
                     ("--phrase", "a", "--limit", "1001")):
            with self.subTest(args=args):
                error = invoke("-B", "-m", "casaubon", "catalog", *args, ok=False)
                self.assertTrue(error.strip())
                self.assertNotIn("Traceback", error)
