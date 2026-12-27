"""Phrase windows retain original excerpt positions and existing filters."""

import json
import unittest
from dataclasses import replace
from unittest.mock import patch

from casaubon import catalog
from tests.test_sources import invoke


def catalog_output(*args):
    return invoke("-B", "-m", "casaubon", "catalog", *args)


class PhraseTests(unittest.TestCase):
    def test_phrase_argument_types(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        for phrase in (None, [], ["τωι"]):
            with self.subTest(phrase=phrase):
                with self.assertRaises(Exception) as error:
                    catalog.phrase_windows([], phrase)
                self.assertIsInstance(error.exception, ValueError)
                self.assertIn("phrase", str(error.exception))
        for name in ("caseless", "with_mapping", "excerpt_closure"):
            with self.subTest(name=name):
                with self.assertRaisesRegex(ValueError, name):
                    catalog.phrase_windows([], "τωι", question="created(word)", **{name: "false"})

    def test_phrase_types_checked_before_tokenization_or_iteration(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        self.assertTrue(hasattr(catalog, "_phrase_spans"))

        class UnreadablePassages:
            def __iter__(self):
                raise AssertionError("passages iterated before validation")

        passages = UnreadablePassages()
        with patch.object(catalog, "_phrase_spans",
                          side_effect=AssertionError("phrase tokenized before validation")):
            for phrase in (None, [], ["τωι"]):
                with self.subTest(phrase=phrase):
                    with self.assertRaisesRegex(ValueError, "phrase"):
                        catalog.phrase_windows(passages, phrase)
            for name in ("caseless", "with_mapping", "excerpt_closure"):
                for phrase in ("τωι", "…"):
                    with self.subTest(name=name, phrase=phrase):
                        with self.assertRaisesRegex(ValueError, name):
                            catalog.phrase_windows(passages, phrase, question="created(word)",
                                                   **{name: "false"})

    def test_nicaea_phrase_switches_and_recovery(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        passages = [p for p in catalog.load() if p.id == "nicaea-son"]
        windows = catalog.phrase_windows
        self.assertEqual(windows(passages, "τωι", caseless=False)["hits"], [])
        baseline = windows(passages, "τωι", caseless=True)
        (hit,) = baseline["hits"]
        self.assertEqual((hit["form"], hit["start"], hit["end"]), ("τῷ", 35, 37))
        self.assertNotIn("mapping", hit)
        (mapped,) = windows(passages, "τωι", caseless=True, with_mapping=True)["hits"]
        self.assertEqual(mapped.pop("mapping")["document"], "325")
        self.assertEqual(mapped, hit)
        question = "created(word)"
        (plain,) = windows(passages, "τωι", caseless=True, question=question)["hits"]
        self.assertNotIn("excerpt_closure", plain["question"])
        self.assertEqual(windows(passages, "τωι", caseless=True, question=question,
                                 with_mapping=False, excerpt_closure=False)["hits"], [plain])
        (closed,) = windows(passages, "τωι", caseless=True, question=question,
                            excerpt_closure=True)["hits"]
        self.assertEqual(closed["question"].pop("excerpt_closure"), "OPPOSED")
        self.assertEqual(closed, plain)

        with self.assertRaisesRegex(ValueError, "caseless"):
            windows(passages, "τωι", caseless="false")
        with self.assertRaisesRegex(ValueError, "gap"):
            windows(passages, None, gap=9)
        with self.assertRaisesRegex(ValueError, "phrase"):
            windows(passages, None, gap=0)
        self.assertEqual(windows(passages, "τωι", caseless=True), baseline)

    def test_phrase_errors_preserve_iterator_for_retry(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        passages = (p for p in catalog.load() if p.id == "nicaea-son")
        question = "created(word)"
        for field, phrase, options in (
            ("gap", None, {"gap": 9}),
            ("phrase", None, {}),
            ("caseless", "τωι", {"caseless": "false"}),
            ("with_mapping", "τωι", {"with_mapping": "false"}),
            ("excerpt_closure", "τωι", {"excerpt_closure": "false"}),
        ):
            with self.subTest(field=field):
                with self.assertRaisesRegex(ValueError, field):
                    catalog.phrase_windows(passages, phrase, question=question, **options)

        recovered = catalog.phrase_windows(
            passages, "τωι", caseless=True, question=question,
            with_mapping=True, excerpt_closure=True,
        )
        (hit,) = recovered["hits"]
        self.assertEqual(hit["mapping"]["document"], "325")
        self.assertEqual(hit["question"]["excerpt_closure"], "OPPOSED")
        cli = catalog_output("--id", "nicaea-son", "--phrase", "τωι", "--expand-iota",
                             "--question", question, "--with-mapping", "--excerpt-closure", "--json")
        self.assertEqual(json.loads(cli), recovered)

    def test_phrase_mapping(self):
        self.assertIn("--with-mapping", catalog_output("--help"))
        args = ("--phrase", "ουκ ην")
        plain = json.loads(catalog_output(*args, "--json"))
        mapped = json.loads(catalog_output(*args, "--with-mapping", "--json"))
        text = catalog_output(*args, "--with-mapping")
        passages = {p.id: p for p in catalog.load()}
        self.assertEqual([(h["id"], h["start"], h["end"]) for h in mapped["hits"]],
                         [("arius-before", 51, 57), ("nicaea-before", 16, 22)])
        expected = [
            ("Arius", "priorabsence(word)", "Church History I.4, close of letter"),
            ("325", "!priorabsence(word)", "Closing anathemas §2"),
        ]
        for hit, (key, claim, locator) in zip(mapped["hits"], expected):
            p = passages[hit["id"]]
            self.assertEqual(hit.pop("mapping"), {
                "document": key, "locator": p.locator, "url": p.url,
                "reading": p.reading, "grants": {claim: locator},
            })
            for field in (f"[{key}]", p.locator, p.url, p.reading, f"{claim}  ←  {locator}"):
                self.assertIn(field, text)
        self.assertEqual(mapped, plain)
        (latin,) = json.loads(catalog_output(
            "--phrase", "Deus erat", "--with-mapping", "--json"))["hits"]
        self.assertEqual(latin["id"], "john-word-la")
        self.assertIsNone(latin["mapping"]["document"])
        self.assertEqual(latin["mapping"]["grants"], {})

    def test_mapping_is_phrase_only_and_preserves_selection(self):
        self.assertIn("--with-mapping", catalog_output("--help"))
        self.assertEqual(catalog_output("--w", "Deus"), catalog_output("--word", "Deus"))
        for mode in ((), ("Deus",), ("--word", "Deus"), ("--frequencies",)):
            error = invoke("-B", "-m", "casaubon", "catalog", *mode, "--with-mapping", ok=False)
            self.assertIn("--with-mapping requires --phrase", error)
        args = ("--phrase", "ουκ ην", "--case", "01", "--limit", "1", "--context", "0")
        result = json.loads(catalog_output(*args, "--with-mapping", "--json"))
        self.assertTrue(result["truncated"])
        self.assertEqual(result["hits"][0].pop("mapping")["document"], "Arius")
        self.assertEqual(result, json.loads(catalog_output(*args, "--json")))
        (hit,) = json.loads(catalog_output(
            *args, "--with-mapping", "--grant", "!priorabsence(word)", "--json"))["hits"]
        self.assertEqual(hit["id"], "nicaea-before")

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
