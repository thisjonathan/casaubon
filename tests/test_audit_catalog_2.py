"""Document selectors and excerpt judgments in catalog searches."""

import inspect
import json
import unittest
from dataclasses import replace

from casaubon import catalog
from tests.test_sources import invoke


COMMAND = ("-B", "-m", "casaubon", "catalog")


def cli_ids(*args):
    return [row["id"] for row in json.loads(invoke(*COMMAND, *args, "--json"))]


class CatalogDocumentTests(unittest.TestCase):
    def test_excerpt_closure_scopes(self):
        self.assertIn("excerpt_closure", inspect.signature(catalog.phrase_windows).parameters)
        passages = catalog.load()
        claim = "suffered(word,human)"
        for phrase, question, expected in (
            ("crucifixus", claim, [("leo-cross", "Leo28", "OPEN", "SUPPORTED", "SUPPORTED")]),
            ("ουκ ην", "created(word)", [("arius-before", "Arius", "OPEN", "OPEN", "OPEN"),
                                        ("nicaea-before", "325", "OPEN", "OPEN", "OPPOSED")]),
            ("Deus erat", claim, [("john-word-la", None, "OPEN", "OPEN", None)]),
        ):
            with self.subTest(phrase=phrase):
                opts = dict(question=question, context=0, with_mapping=True)
                result = catalog.phrase_windows(passages, phrase, excerpt_closure=True, **opts)
                rows = []
                for hit in result["hits"]:
                    q = hit["question"]
                    rows.append((hit["id"], q["key"], q["direct"], q.pop("excerpt_closure"),
                                 q["document"]))
                    if hit["id"] == "leo-cross":
                        self.assertEqual(list(hit["mapping"]["grants"]), ["crucified(word,human)"])
                        self.assertTrue(q["grounds"][claim]["origin"].startswith("cross ·"))
                        self.assertEqual(q["grounds"][claim]["premises"], ["crucified(word,human)"])
                self.assertEqual(rows, expected)
                self.assertEqual(result, catalog.phrase_windows(passages, phrase, **opts))

    def test_excerpt_closure_isolated_and_bounded(self):
        self.assertIn("excerpt_closure", inspect.signature(catalog.phrase_windows).parameters)
        leo = next(p for p in catalog.load() if p.id == "leo-cross")
        empty = replace(leo, id="trial-empty", grants=())
        opts = dict(question="!suffered(word,human)", excerpt_closure=True)
        result = catalog.phrase_windows([leo, empty, leo], "crucifixus", limit=2, **opts)
        self.assertTrue(result["truncated"])
        answers = [h["question"] for h in result["hits"]]
        self.assertEqual([(q["excerpt_closure"], q["document"]) for q in answers],
                         [("OPPOSED", "OPPOSED"), ("OPEN", "OPPOSED")])
        for bad in (dict(gap=9), dict(context=51), dict(limit=1001)):
            with self.assertRaises(ValueError):
                catalog.phrase_windows([], "crucifixus", **opts, **bad)
        with self.assertRaisesRegex(ValueError, "requires.*question"):
            catalog.phrase_windows([], "crucifixus", excerpt_closure=True)

    def test_excerpt_closure_cli(self):
        help_text = invoke(*COMMAND, "--help")
        self.assertIn("--excerpt-closure", help_text)
        self.assertIn("python3.12 -B -m casaubon catalog --phrase crucifixus "
                      "--question 'suffered(word,human)' --excerpt-closure", help_text)
        args = (*COMMAND, "--phrase", "crucifixus", "--question", "suffered(word,human)")
        line = "    Excerpt closure · SUPPORTED\n"
        text = invoke(*args, "--excerpt-closure")
        self.assertIn(line, text)
        self.assertEqual(text.replace(line, ""), invoke(*args))
        result = json.loads(invoke(*COMMAND, "--phrase", "ουκ ην", "--question",
                                   "created(word)", "--excerpt-closure", "--json"))
        expected = catalog.phrase_windows(catalog.load(), "ουκ ην", question="created(word)",
                                         excerpt_closure=True)
        self.assertEqual(result, expected)
        self.assertEqual(invoke(*args, "--ex"), invoke(*args, "--expand-iota"))
        self.assertIn("--excerpt-closure requires --question",
                      invoke(*COMMAND, "--phrase", "crucifixus", "--excerpt-closure", ok=False))

    def test_same_passage_filters(self):
        passages = catalog.load()
        for query, language, grant, expected in (
            ("ουκ ην", "grc", "!priorabsence(word)", ["nicaea-before"]),
            ("ουκ ην", "grc", "!created(word)", []),
            ("ουκ ην", "grc", "priorabsence(word)", []),
            ("non factum", "la", "!created(word)", ["nicaea-latin"]),
            ("non factum", "grc", "!created(word)", []),
        ):
            with self.subTest(query=query, language=language, grant=grant):
                self.assertEqual(cli_ids(query, "--document", "seven", "--language", language,
                                         "--grant", grant), expected)
                matches = catalog.search(passages, query, document="seven",
                                         language=language, grant=grant)
                self.assertEqual([p.id for p in matches], expected)

    def test_seven_in_catalog_order(self):
        passages = catalog.load()
        keys = ("325", "381", "431", "451", "553", "681", "787")
        union = {p.id for key in keys for p in catalog.search(passages, document=key)}
        expected = [p.id for p in passages if p.id in union]
        self.assertEqual(cli_ids("--document", "seven"), expected)
        actual = [p.id for p in catalog.search(iter(passages), document="seven")]
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(set(actual)))
        self.assertTrue({"arius-before", "leo-cross", "augustine-principle"}.isdisjoint(actual))

        # Exercise even council keys without catalog excerpts, in reverse order.
        trials = [replace(passages[0], id="trial-" + key, document=key, grants=())
                  for key in reversed(keys)]
        self.assertEqual(list(catalog.search(iter(trials), document="seven")), trials)

    def test_none_and_omission(self):
        passages = catalog.load()
        self.assertTrue(any(p.document is None for p in passages))
        self.assertEqual(tuple(catalog.search(passages)), passages)
        self.assertEqual(cli_ids(), [p.id for p in passages])
        self.assertEqual(cli_ids("--document", "none"), [])
        self.assertEqual(list(catalog.search(passages, document="none")), [])
        with self.assertRaisesRegex(ValueError, "unknown passage"):
            list(catalog.search(passages, document="none", passage_id="missing"))

    def test_unknown_document_on_iteration(self):
        for key in ("unknown", "Seven", "325 381", " seven "):
            with self.subTest(key=key):
                matches = catalog.search([], document=key)
                with self.assertRaisesRegex(ValueError, "unknown document"):
                    next(matches)
        self.assertIn("unknown document", invoke(*COMMAND, "--document", "unknown", ok=False))
