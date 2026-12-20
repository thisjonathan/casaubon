"""Dialogue document selectors in catalog searches."""

import json
import unittest
from dataclasses import replace

from casaubon import catalog
from tests.test_sources import invoke


COMMAND = ("-B", "-m", "casaubon", "catalog")


def cli_ids(*args):
    return [row["id"] for row in json.loads(invoke(*COMMAND, *args, "--json"))]


class CatalogDocumentTests(unittest.TestCase):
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
