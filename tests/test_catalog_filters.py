"""Field filters on the same passage stream used by every catalog mode."""

import inspect
import json
import subprocess
import sys
import unittest
from dataclasses import replace

from casaubon import catalog
from casaubon.registry import ROOT
from tests.test_sources import invoke


class CatalogFilterTests(unittest.TestCase):
    def test_expand_iota_phrase_mapping(self):
        command = ("-B", "-m", "casaubon", "catalog")
        self.assertIn("--expand-iota", invoke(*command, "--help"))
        args = ("--phrase", "ὉΜΟΟΎΣΙΟΝ ΤΩ͂Ι ΠΑΤΡῚ", "--with-mapping", "--json")
        self.assertEqual(json.loads(invoke(*command, *args)), {"hits": [], "truncated": False})
        result = json.loads(invoke(*command, "--expand-iota", *args))
        self.assertFalse(result["truncated"])
        self.assertEqual(len(result["hits"]), 1)
        hit = result["hits"][0]
        self.assertEqual((hit["id"], hit["start"], hit["end"], hit["form"]),
                         ("nicaea-son", 25, 43, "ὁμοούσιον τῷ πατρὶ"))
        self.assertEqual(hit["mapping"]["document"], "325")
        self.assertEqual(hit["mapping"]["grants"], {
            "!created(word)": "Profession §1",
            "sameessence(word,father)": "Profession §1",
        })

    def test_expand_iota_substring_word_and_frequencies(self):
        command = ("-B", "-m", "casaubon", "catalog", "--json")
        self.assertIn("--expand-iota", invoke(*command, "--help"))
        expanded = (*command, "--expand-iota")
        mixed = "γεννηθη ἤτοι ΚΤΙΣΘΗΙ"
        self.assertEqual(json.loads(invoke(*command, mixed)), [])
        matches = json.loads(invoke(*expanded, mixed, "--ca", "01", "--e", "Urkunde 1"))
        self.assertEqual([p["id"] for p in matches], ["arius-before"])
        self.assertEqual(matches[0]["excerpt"][9:28], "γεννηθῇ ἤτοι κτισθῇ")
        self.assertEqual(json.loads(invoke(*expanded, mixed, "--document", "325")), [])

        word = ("--word", "ΤΩ͂Ι")
        self.assertEqual(json.loads(invoke(*command, *word)), [])
        self.assertEqual(json.loads(invoke(*expanded, *word, "--linked", "--g", "!created(word)")), [
            {"word": "τω", "count": 1, "occurrences": [
                {"id": "nicaea-son", "start": 35, "end": 37, "form": "τῷ"}
            ]}
        ])
        self.assertEqual(json.loads(invoke(*expanded, *word, "--unlinked")), [])
        self.assertEqual(invoke(*expanded, "--frequencies"), invoke(*command, "--frequencies"))
        self.assertEqual(invoke(*command, "--ca", "01", "--e", "Urkunde 24"),
                         invoke(*command, "--case", "01", "--edition", "Urkunde 24"))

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

    def test_invisible_field_selectors(self):
        passages = catalog.load()
        for field, match in (("edition", "Urkunde 24"), ("locator", "anathemas")):
            for value in ("\u200b", "\ufeff", " \u200b\t\u0301\ufeff ",
                          "\u200d", " \u2060\t\u0301\u200d "):
                for rows in (passages, ()):
                    with self.subTest(field=field, value=value, size=len(rows)):
                        with self.assertRaisesRegex(ValueError, f"--{field} expects nonblank text"):
                            list(catalog.search(rows, **{field: value}))
                with self.subTest(field=field, literal=value):
                    self.assertEqual(list(catalog.search(passages, **{field: value + match})), [])

    def test_invisible_cli_selector_before_valid_abbreviation(self):
        command = ("-B", "-m", "casaubon", "catalog", "--json")
        for field, short, match in (
            ("--edition", "--e", "Urkunde 24"),
            ("--locator", "--lo", "anathemas"),
        ):
            for value in ("\u200b", "\ufeff", "\u200d"):
                for suffix in ((), (short, match)):
                    with self.subTest(field=field, value=value, suffix=suffix):
                        result = subprocess.run(
                            [sys.executable, *command, field, value, *suffix],
                            cwd=ROOT, capture_output=True, encoding="utf-8",
                        )
                        self.assertEqual(result.returncode, 1)
                        self.assertEqual(result.stdout, "")
                        self.assertEqual(result.stderr, f"{field} expects nonblank text\n")
                        self.assertNotIn("Traceback", result.stderr)

        rows = json.loads(invoke(*command, "--edition", "Urkunde 24", "--locator", "anathemas",
                                 "--linked", "--id", "nicaea-before"))
        self.assertEqual([row["id"] for row in rows], ["nicaea-before"])
        punctuation = json.loads(invoke(*command, "--edition", "·", "--locator", ",",
                                        "--linked", "--id", "nicaea-before"))
        self.assertEqual(punctuation, rows)

    def test_blank_field_in_either_position(self):
        for field, short in (("--edition", "--e"), ("--locator", "--lo")):
            valid = (field + "=zzz",)
            for blank in ((field + "=",), (field, " "), (short + "=",), (short, "\u0301")):
                for args in (blank + valid, valid + blank):
                    with self.subTest(args=args):
                        result = subprocess.run(
                            [sys.executable, "-B", "-m", "casaubon", "catalog", *args, "--json"],
                            cwd=ROOT, capture_output=True, encoding="utf-8",
                        )
                        self.assertNotEqual(result.returncode, 0)
                        self.assertEqual(result.stdout, "")
                        self.assertIn(f"{field} expects nonblank text", result.stderr)

    def test_last_valid_field_wins(self):
        command = ("-B", "-m", "casaubon", "catalog", "--json")
        for field, short, match, ids in (
            ("--edition", "--e", "Urkunde 24", ["nicaea-son", "nicaea-before"]),
            ("--locator", "--lo", "anathemas", ["nicaea-before"]),
        ):
            with self.subTest(field=field):
                self.assertEqual(json.loads(invoke(*command, field, "zzz")), [])
                self.assertEqual(json.loads(invoke(*command, field, match, short, "zzz")), [])
                rows = json.loads(invoke(*command, short, "zzz", field, match))
                self.assertEqual([row["id"] for row in rows], ids)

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
