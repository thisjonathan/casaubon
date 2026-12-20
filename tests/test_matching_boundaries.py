"""Comparison keys and original spellings at the catalog boundary."""

import json
import inspect
import unittest
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory

from casaubon import catalog
from casaubon.registry import SOURCES
from tests.test_sources import invoke


class MatchingBoundaryTests(unittest.TestCase):
    def test_phrase_question_scopes_and_selection(self):
        self.assertIn("question", inspect.signature(catalog.phrase_windows).parameters)
        passages = catalog.load()
        claim = "created(word)"
        result = catalog.phrase_windows(passages, "ουκ ην", question=claim)
        self.assertEqual(result, json.loads(invoke(
            "-B", "-m", "casaubon", "catalog", "--phrase", "ουκ ην", "--question", claim, "--json")))
        self.assertEqual([(h["id"], h["start"], h["end"]) for h in result["hits"]],
                         [("arius-before", 51, 57), ("nicaea-before", 16, 22)])
        first, second = [h.pop("question") for h in result["hits"]]
        self.assertEqual(result, catalog.phrase_windows(passages, "ουκ ην"))
        self.assertEqual(first, dict(claim=claim, direct="OPEN", key="Arius",
                                     document="OPEN", grounds={}))
        self.assertEqual(second, dict(claim=claim, direct="OPEN", key="325", document="OPPOSED",
                                      grounds={"!created(word)": {
                                          "origin": "325 · Profession §1", "premises": []}}))
        options = dict(context=0, limit=1, with_mapping=True)
        short = catalog.phrase_windows(passages, "ουκ ην", question="!priorabsence(word)", **options)
        self.assertTrue(short["truncated"])
        answer = short["hits"][0].pop("question")
        self.assertEqual((answer["direct"], answer["document"]), ("OPPOSED", "OPPOSED"))
        self.assertEqual(short, catalog.phrase_windows(passages, "ουκ ην", **options))

    def test_phrase_question_uses_grants_outside_zero_context(self):
        self.assertIn("question", inspect.signature(catalog.phrase_windows).parameters)
        passages = catalog.load()
        phrase = "ομοουσιον"
        plain = catalog.phrase_windows(passages, phrase, context=0)
        (hit,) = plain["hits"]
        self.assertEqual((hit["id"], hit["form"], hit["start"], hit["end"]),
                         ("nicaea-son", "ὁμοούσιον", 25, 34))
        self.assertEqual((hit["context"], hit["context_start"], hit["context_end"]),
                         ("ὁμοούσιον", 25, 34))

        # The excerpt maps the earlier οὐ ποιηθέντα to !created(word).
        for claim, expected in (("!created(word)", "SUPPORTED"), ("created(word)", "OPPOSED")):
            with self.subTest(claim=claim):
                result = catalog.phrase_windows(passages, phrase, context=0, question=claim)
                answer = result["hits"][0].pop("question")
                self.assertEqual((answer["direct"], answer["document"]), (expected, expected))
                self.assertEqual(result, plain)

    def test_phrase_question_inference_and_missing_document(self):
        self.assertIn("question", inspect.signature(catalog.phrase_windows).parameters)
        claim = "suffered(word,human)"
        args = ("-B", "-m", "casaubon", "catalog", "--question", claim, "--with-mapping", "--phrase")
        (leo,) = catalog.phrase_windows(catalog.load(), "crucifixus", question=claim,
                                        with_mapping=True)["hits"]
        self.assertEqual(leo["id"], "leo-cross")
        self.assertEqual(list(leo["mapping"]["grants"]), ["crucified(word,human)"])
        q = leo["question"]
        self.assertEqual((q["direct"], q["document"]), ("OPEN", "SUPPORTED"))
        self.assertEqual(q["grounds"][claim]["premises"], ["crucified(word,human)"])
        self.assertTrue(q["grounds"][claim]["origin"].startswith("cross ·"))
        text = invoke(*args, "crucifixus")
        for label in ("Direct grant · crucified(word,human)", "Document [Leo28] · SUPPORTED",
                      "Inference · suffered(word,human)  ←  cross"):
            self.assertIn(label, text)
        (john,) = json.loads(invoke(*args, "Deus erat", "--json"))["hits"]
        self.assertEqual(john["id"], "john-word-la")
        self.assertEqual(john["question"], dict(claim=claim, direct="OPEN", key=None,
                                                document=None, grounds={}))
        self.assertIn("No document judgment available", invoke(*args, "Deus erat"))

    def test_phrase_question_validation(self):
        self.assertIn("question", inspect.signature(catalog.phrase_windows).parameters)
        for invalid in ("", "mind(icon)", "Created(word)", "one will"):
            with self.assertRaises(ValueError):
                catalog.phrase_windows([], "absent", question=invalid)
        for mode in ((), ("Deus",), ("--word", "Deus"), ("--frequencies",)):
            error = invoke("-B", "-m", "casaubon", "catalog", *mode, "--question", "union", ok=False)
            self.assertIn("--question requires --phrase", error)

    def test_edition_url_validation_and_spelling(self):
        rows = json.loads((SOURCES / "catalog.json").read_text(encoding="utf-8"))
        self.assertEqual([(p.id, p.url) for p in catalog.load()],
                         [(row["id"], row["url"]) for row in rows])
        with TemporaryDirectory() as folder:
            path = Path(folder) / "trial.json"
            for url in ("https://a..example/x", "https://example.org:/x",
                        "https://127.1/x", r"https://example.org/x\y"):
                with self.subTest(url=url):
                    path.write_text(json.dumps([rows[0], {**rows[1], "url": url}]),
                                    encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, r"trial\.json.*entry 2\b.*HTTPS edition URL"):
                        catalog.load(path)

            url = "HTTPS://ExAmPle.org:443/θέλημα?q=%2f#Part"
            path.write_text(json.dumps([{**rows[0], "url": url}]), encoding="utf-8")
            self.assertEqual(catalog.load(path)[0].url, url)

    def test_shared_lookup_key(self):
        self.assertTrue(Path(catalog.__file__).with_name("matching.py").is_file())
        from casaubon import matching

        self.assertTrue(hasattr(matching, "fold"))
        self.assertIs(catalog.fold, matching.fold)
        for form, key in (
            ("φύσις", "φυσισ"), ("ΦΥΣΙΣ", "φυσισ"),
            ("τῷ", "τω"), ("ΤΩΙ", "τωι"),
            ("DÉUS", "deus"), ("De\u0301us", "deus"),
        ):
            with self.subTest(form=form):
                self.assertEqual(matching.fold(form), key)

    def test_original_spans_after_folding(self):
        passage = replace(catalog.load()[0], excerpt="De\u0301us, τῷ τωι")
        (hit,) = catalog.phrase_windows([passage], "DEUS ΤΩΙ", caseless=True)["hits"]
        self.assertEqual(hit["tokens"], [
            {"start": 0, "end": 5, "form": "De\u0301us"},
            {"start": 7, "end": 9, "form": "τῷ"},
        ])
        self.assertEqual(hit["context"], passage.excerpt)
        rows = catalog.concordance([passage], "τω", caseless=True)
        self.assertEqual(rows, [{"word": "τω", "count": 1, "occurrences": [
            {"id": passage.id, "start": 7, "end": 9, "form": "τῷ"},
        ]}])
