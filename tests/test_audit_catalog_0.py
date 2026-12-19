"""Opt-in lookup for Greek iota subscripts expanded by case conversion."""

import inspect
import unicodedata
import unittest
from dataclasses import replace

from casaubon import catalog


class CaselessLookupTests(unittest.TestCase):
    def test_mixed_subscript_substrings(self):
        passages = catalog.load()
        original = "γεννηθῇ ἤτοι κτισθῇ"
        mixed = "γεννηθη ἤτοι ΚΤΙΣΘΗΙ"
        self.assertEqual(list(catalog.search(passages, mixed)), [])
        for query in (mixed, "γεννηθη ἤτοι κτισθη", original.upper(), original):
            with self.subTest(query=query):
                matches = list(catalog.search(passages, query, caseless=True))
                self.assertEqual([p.id for p in matches], ["arius-before"])
                (hit,) = catalog.phrase_windows(passages, query, caseless=True)["hits"]
                self.assertEqual((hit["id"], hit["start"], hit["end"], hit["form"]),
                                 ("arius-before", 9, 28, original))
                self.assertEqual(matches[0].excerpt[9:28], original)

        # Partial words are allowed, but intervening characters must match.
        self.assertEqual([p.id for p in catalog.search(passages, mixed[6:], caseless=True)],
                         ["arius-before"])
        for query in ("γεννηθη  ΚΤΙΣΘΗΙ", "γεννηθη, ἤτοι ΚΤΙΣΘΗΙ", "γεννηθη  ἤτοι ΚΤΙΣΘΗΙ"):
            self.assertEqual(list(catalog.search(passages, query, caseless=True)), [])

        # Exercise both directions within a single word, including a written iota.
        for text, query in (("ῳῳχ", "ωιωχ"), ("ωιωχ", "ῳῳχ")):
            passage = replace(passages[0], excerpt=text, gloss=text)
            self.assertEqual(list(catalog.search([passage], query, caseless=True)), [passage])
        written = replace(passages[0], excerpt="ωιωχ")
        self.assertEqual(list(catalog.search([written], "ωωχ", caseless=True)), [])

    def test_subscript_words_and_mapping(self):
        for lookup in (catalog.search, catalog.concordance, catalog.phrase_windows):
            self.assertIn("caseless", inspect.signature(lookup).parameters)
        passages = catalog.load()
        for word, key, pid, start, end in (
            ("τῷ", "τω", "nicaea-son", 35, 37),
            ("γεννηθῇ", "γεννηθη", "arius-before", 9, 16),
            ("κτισθῇ", "κτισθη", "arius-before", 22, 28),
            ("ὁρισθῇ", "ορισθη", "arius-before", 31, 37),
            ("θεμελιωθῇ", "θεμελιωθη", "arius-before", 40, 49),
            ("υἱῷ", "υιω", "constantinople-spirit", 49, 52),
        ):
            occurrence = dict(id=pid, start=start, end=end, form=word)
            rows = [dict(word=key, count=1, occurrences=[occurrence])]
            self.assertIn(rows[0], catalog.concordance(passages))
            self.assertEqual(catalog.concordance(passages, word.upper()), [])
            expected = catalog.phrase_windows(passages, word, context=0, with_mapping=True)
            (hit,) = expected["hits"]
            self.assertEqual({k: hit[k] for k in occurrence}, occurrence)
            self.assertFalse(expected["truncated"])
            if pid == "nicaea-son":
                self.assertEqual(hit["mapping"]["document"], "325")
                self.assertEqual(hit["mapping"]["grants"], {
                    "!created(word)": "Profession §1",
                    "sameessence(word,father)": "Profession §1",
                })
            for query in (word, unicodedata.normalize("NFD", word), word.upper(),
                          word.casefold(), key):
                with self.subTest(query=query):
                    ids = [p.id for p in catalog.search(passages, query, caseless=True)]
                    self.assertEqual(ids.count(pid), 1)
                    self.assertEqual(catalog.concordance(passages, query, caseless=True), rows)
                    self.assertEqual(catalog.phrase_windows(
                        passages, query, context=0, with_mapping=True, caseless=True
                    ), expected)

    def test_phrase_and_limit(self):
        for lookup in (catalog.search, catalog.phrase_windows):
            self.assertIn("caseless", inspect.signature(lookup).parameters)
        passages = catalog.load()
        phrase = "ὁμοούσιον τῷ πατρὶ"
        expected = catalog.phrase_windows(passages, phrase)
        (hit,) = expected["hits"]
        self.assertEqual((hit["id"], hit["start"], hit["end"], hit["form"]),
                         ("nicaea-son", 25, 43, phrase))
        self.assertEqual(catalog.phrase_windows(passages, phrase.upper())["hits"], [])
        self.assertEqual(list(catalog.search(passages, phrase.upper())), [])
        for query in (phrase, phrase.upper(), phrase.casefold()):
            self.assertEqual([p.id for p in catalog.search(passages, query, caseless=True)],
                             ["nicaea-son"])
            self.assertEqual(catalog.phrase_windows(passages, query, limit=1, caseless=True),
                             expected)
        result = catalog.phrase_windows(passages * 2, phrase.upper(), limit=1, caseless=True)
        self.assertEqual(result, {**expected, "truncated": True})

    def test_written_iota_and_sigma(self):
        for lookup in (catalog.search, catalog.concordance, catalog.phrase_windows):
            self.assertIn("caseless", inspect.signature(lookup).parameters)
        passages = [replace(catalog.load()[0], excerpt="τω σοσ σος")]
        self.assertEqual(list(catalog.search(passages, "τωι", caseless=True)), [])
        self.assertEqual(catalog.concordance(passages, "τωι", caseless=True), [])
        self.assertEqual(catalog.phrase_windows(passages, "τωι", caseless=True)["hits"], [])
        self.assertEqual(catalog.concordance(passages, caseless=True),
                         catalog.concordance(passages))
        (row,) = catalog.concordance(passages, "ΣΟΣ", caseless=True)
        self.assertEqual((row["word"], row["count"]), ("σοσ", 2))
        self.assertEqual(catalog.phrase_windows(passages, "ΣΟΣ", caseless=True),
                         catalog.phrase_windows(passages, "σος"))

        mixed = [replace(passages[0], excerpt="τω τῷ τωι")]
        self.assertEqual(catalog.concordance(mixed, caseless=True), catalog.concordance(mixed))
        rows = catalog.concordance(mixed, "τωι", caseless=True)
        self.assertEqual([(r["word"], r["count"]) for r in rows], [("τω", 1), ("τωι", 1)])
        for query, starts in (("τω", [0, 3]), ("τωι", [3, 6]), ("τῷ", [0, 3, 6])):
            hits = catalog.phrase_windows(mixed, query, caseless=True)["hits"]
            self.assertEqual([h["start"] for h in hits], starts)
