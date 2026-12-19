"""Field filters on the same passage stream used by every catalog mode."""

import inspect
import json
import unittest
from dataclasses import replace

from casaubon import catalog
from tests.test_sources import invoke


class CatalogFilterTests(unittest.TestCase):
    def test_field_intersection_and_link_partition(self):
        for name in ("edition", "locator", "linked", "passage_id"):
            self.assertIn(name, inspect.signature(catalog.search).parameters)
        passages = catalog.load()
        self.assertEqual(tuple(catalog.search(passages)), passages)
        for linked in (True, False):
            expected = [p for p in passages if (p.document is not None) == linked]
            self.assertEqual(list(catalog.search(iter(passages), linked=linked)), expected)
        no_grants = replace(passages[0], grants=())
        self.assertEqual(list(catalog.search([no_grants], linked=True)), [no_grants])

        selected = list(catalog.search(
            passages, "ουκ ην", edition="URKUNDE 24", locator="ánathemas",
            linked=True, case="01", document="325", language="grc",
            grant="!priorabsence(word)", passage_id="nicaea-before",
        ))
        self.assertEqual([p.id for p in selected], ["nicaea-before"])
        self.assertEqual(list(catalog.search(passages, edition="anathemas")), [])
        self.assertEqual(list(catalog.search(passages, locator="Urkunde")), [])

    def test_invalid_selectors_even_on_empty_input(self):
        self.assertIn("passage_id", inspect.signature(catalog.search).parameters)
        for field, value in (("edition", " "), ("locator", "\u0301"), ("edition", 5),
                             ("linked", 1), ("linked", "false"), ("passage_id", ""),
                             ("passage_id", "missing")):
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                list(catalog.search([], **{field: value}))

    def test_cli_modes_and_empty_vs_invalid(self):
        command = ("-B", "-m", "casaubon", "catalog")
        self.assertIn("--locator", invoke(*command, "--help"))
        filters = ("--unlinked", "--edition", "nova vulgata", "--locator", "1:1,")
        for mode in ((), ("--word", "Deus"), ("--frequencies",), ("--phrase", "Deus erat")):
            with self.subTest(mode=mode):
                actual = invoke(*command, *mode, *filters, "--json")
                self.assertEqual(actual, invoke(*command, *mode, "--id", "john-word-la", "--json"))
                self.assertIn("john-word-la", actual)
        args = ("--p", "ουκ ην", "--li", "1", "--linked", "--id", "nicaea-before")
        result = json.loads(invoke(*command, *args, "--json"))
        self.assertEqual([h["id"] for h in result["hits"]], ["nicaea-before"])
        self.assertFalse(result["truncated"])
        self.assertEqual(invoke(*command, "--id", "john-spirit", "--unlinked", "--json"), "[]\n")
        self.assertEqual(invoke(*command, "--locator", "Urkunde"), "No matching excerpts.\n")
        for invalid in (("--id", "john"), ("--id", "JOHN-SPIRIT"), ("--edition", " "),
                        ("--linked", "--unlinked")):
            error = invoke(*command, *invalid, ok=False)
            self.assertTrue(error.strip())
            self.assertNotIn("Traceback", error)
