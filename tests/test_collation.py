"""Passage links and lossless, same-language word comparisons."""

import importlib.util
import inspect
import json
import os
import subprocess
import sys
import unittest
from dataclasses import replace
from itertools import combinations
from unittest.mock import patch

from casaubon import catalog
from casaubon.registry import ROOT
from tests.test_sources import invoke


class CollationTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.collation"),
                             "missing offline collation report")
        from casaubon import collation
        self.collate = collation.collate

    def test_cli_preserves_greek_with_ascii_stdout(self):
        ids = ["arius-before", "nicaea-before"]
        report = self.collate(ids)
        command = [sys.executable, "-B", "-m", "casaubon.collation"]
        env = dict(os.environ, PYTHONIOENCODING="ascii")
        for flags in ([], ["--json"]):
            with self.subTest(flags=flags):
                result = subprocess.run(command + ids + flags, cwd=ROOT, env=env,
                                        capture_output=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                output = result.stdout.decode("utf-8")
                for passage in report["passages"]:
                    self.assertIn(passage["excerpt"], output)
                if flags:
                    self.assertEqual(json.loads(output), report)

        invalid = subprocess.run(command + ["arius-before", "missing"], cwd=ROOT,
                                 env=env, capture_output=True)
        self.assertEqual(invalid.returncode, 2)
        self.assertEqual(invalid.stdout, b"")
        self.assertIn(b"unknown passage", invalid.stderr)

    def test_selection_requires_an_iterable_of_passage_ids(self):
        for ids in ("nicaea-son", None, b"nicaea-son", bytearray(b"a"), memoryview(b"a"), 325):
            with self.subTest(ids=ids):
                with self.assertRaisesRegex(ValueError, "iterable of passage IDs") as error:
                    self.collate(ids)
                self.assertNotIn("unknown passage", str(error.exception))

    def test_cli_invalid_selection_writes_no_report(self):
        command = [sys.executable, "-B", "-m", "casaubon.collation"]
        ids = ["nicaea-son", "nicaea-latin"]
        for flags in ([], ["--json"]):
            for extra, message in [
                ([ids[0], "missing"], "duplicate passage 'nicaea-son'"),
                (["missing", ids[0]], "unknown passage 'missing'"),
            ]:
                with self.subTest(flags=flags, extra=extra):
                    result = subprocess.run(command + flags + ids + extra, cwd=ROOT,
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    self.assertIn(message, result.stderr)
                    self.assertNotIn("Traceback", result.stderr)

    def test_passage_id_validation_and_recovery(self):
        ids = ["nicaea-son", "nicaea-latin"]
        for selection, position in [
            ([{}], 1), ([[]], 1), ([None], 1),
            ([ids[0], {"id": ids[1]}, "missing"], 2), ([*ids, None], 3),
        ]:
            with self.subTest(selection=selection):
                with self.assertRaisesRegex(ValueError, f"item {position}: passage ID must be a string"):
                    self.collate(selection)

        def stop_at_error():
            yield ids[0]
            yield None
            self.fail("consumed the selection after an invalid ID")

        with self.assertRaisesRegex(ValueError, "item 2"):
            self.collate(stop_at_error())

        for selection, message in [
            (["nicaea-son", "missing", "nicaea-son", {}], "unknown passage 'missing'"),
            (["nicaea-son", "nicaea-son", "missing", {}], "duplicate passage 'nicaea-son'"),
        ]:
            with self.subTest(selection=selection), self.assertRaisesRegex(ValueError, message):
                self.collate(selection)

        report = self.collate(iter(ids))
        self.assertEqual(report["alignments"], [])
        self.assertEqual(report["shared"], {
            grant: {"325": {"locator": "Profession §1", "ids": ids}}
            for grant in ("!created(word)", "sameessence(word,father)")
        })

    def test_bilingual_clause_is_one_mapping_without_word_pairs(self):
        from casaubon import collation

        ids = ["nicaea-son", "nicaea-latin"]
        with patch.object(collation, "_words", wraps=collation._words) as scans:
            report = self.collate(ids)
            scans.assert_not_called()
        self.assertEqual(report["alignments"], [])
        self.assertEqual(report["shared"], {
            grant: {"325": {"locator": "Profession §1", "ids": ids}}
            for grant in ("!created(word)", "sameessence(word,father)")
        })
        text = invoke("-B", "-m", "casaubon.collation", *ids)
        self.assertIn("no word alignment or translation", text)
        self.assertIn("!created(word)", text)
        for p in catalog.load():
            if p.id in ids:
                for value in (p.excerpt, p.gloss, p.reading, p.locator, p.url):
                    self.assertIn(value, text)
        self.assertEqual(json.loads(invoke("-B", "-m", "casaubon.collation", *ids, "--json")),
                         report)

    def test_repeated_phrase_with_insertion(self):
        # Synthetic punctuation and insertion in a repeated catalog phrase.
        original = next(p for p in catalog.load() if p.id == "quicumque-spirit")
        a = replace(original, id="first", excerpt="nec creatus, nec genitus.")
        b = replace(original, id="second", excerpt="Nec creatus, sed nec genitus!")
        with patch.object(catalog, "load", return_value=(a, b)):
            pair, = self.collate([a.id, b.id])["alignments"]
        rows = pair["rows"]
        self.assertEqual([r for r in rows if all(r)], [
            ["nec", "Nec"], ["creatus", "creatus"], ["nec", "nec"], ["genitus", "genitus"]
        ])
        self.assertIn([None, "sed"], rows)
        for i, p in enumerate((a, b)):
            self.assertEqual("".join(row[i] or "" for row in rows), p.excerpt)

    def test_mixed_selection_preserves_origins_and_excludes_inference(self):
        report = self.collate(["cyril-cross", "leo-cross", "gregory-passion"])
        self.assertEqual(list(report["shared"]["crucified(word,human)"]), ["Cyril12", "Leo28"])
        self.assertEqual(list(report["shared"]["suffered(word,human)"]), ["Cyril12", "Gregory101"])
        pair, = report["alignments"]
        self.assertEqual((pair["left"], pair["right"]), ("cyril-cross", "gregory-passion"))
        self.assertIn(["σαρκὶ", "σαρκί"], pair["rows"])
        self.assertIn(["σαρκὶ", None], pair["rows"])

    def test_word_scans_are_local_to_each_report(self):
        from casaubon import collation

        ids = ["cyril-cross", "gregory-passion", "nicaea-before"]
        mixed = [*ids, "leo-cross"]
        excerpts = [p.excerpt for p in catalog.load() if p.id in ids]
        for multiplicity in (False, True):
            expected = [
                self.collate(pair, multiplicity=multiplicity)["alignments"][0]
                for pair in combinations(ids, 2)
            ]
            with patch.object(collation, "_words", wraps=collation._words) as scans:
                for selection in (ids, mixed, ids):
                    scans.reset_mock()
                    with self.subTest(multiplicity=multiplicity, selection=selection):
                        report = self.collate(selection, multiplicity=multiplicity)
                        self.assertEqual(report["alignments"], expected)
                        self.assertEqual(scans.call_count, 3)
                        self.assertCountEqual([c.args[0] for c in scans.call_args_list], excerpts)

                scans.reset_mock()
                with self.subTest(multiplicity=multiplicity, output="text"):
                    lines = list(collation._report(collation._select(mixed), multiplicity=multiplicity))
                    self.assertEqual(sum(" · Left " in line for line in lines), 3)
                    self.assertCountEqual([c.args[0] for c in scans.call_args_list], excerpts)

    def test_reuse_preserves_ordered_report_in_both_directions(self):
        from casaubon import collation

        pair = ["cyril-cross", "gregory-passion"]
        for order in (pair, pair[::-1]):
            ids = [*order, "nicaea-before"]
            with self.subTest(ids=ids), patch.object(collation, "_words", wraps=collation._words) as scans:
                with patch.object(collation, "cache", lambda tokenize: tokenize):
                    baseline = self.collate(ids, multiplicity=True)
                self.assertEqual(scans.call_count, 6)
                scans.reset_mock()
                report = self.collate(ids, multiplicity=True)
                self.assertEqual(scans.call_count, 3)
                self.assertEqual([p["multiple_optima"] for p in report["alignments"]],
                                 [True, False, False])
                # Serialization also checks document order within shared links and locators.
                self.assertEqual(json.dumps(report), json.dumps(baseline))

    def test_reuse_keys_on_exact_excerpt_without_merging_ids(self):
        from casaubon import collation

        original = next(p for p in catalog.load() if p.id == "john-spirit")
        copy = replace(original, id="copy")
        variant = replace(original, id="variant", excerpt=original.excerpt.upper())
        ids = [original.id, copy.id, variant.id]
        with patch.object(catalog, "load", return_value=(original, copy, variant)), \
                patch.object(collation, "_words", wraps=collation._words) as scans:
            report = self.collate(ids)
        self.assertCountEqual([c.args[0] for c in scans.call_args_list],
                              [original.excerpt, variant.excerpt])
        self.assertEqual(report["shared"]["proceeds(spirit,father)"]["John1526"]["ids"], ids)
        self.assertEqual([(p["left"], p["right"]) for p in report["alignments"]],
                         list(combinations(ids, 2)))
        for pair in report["alignments"][1:]:
            self.assertEqual("".join(right or "" for _, right in pair["rows"]), variant.excerpt)

    def test_punctuation_distinguishes_cached_excerpts_in_each_report(self):
        from casaubon import collation

        latin = next(p for p in catalog.load() if p.language == "la")
        first = replace(latin, id="first", document=None, grants=(), excerpt="Ūnus, duo.")
        variant = replace(first, id="variant", excerpt="Ūnus: duo!")
        copy = replace(first, id="copy", excerpt=" ".join(["Ūnus,", "duo."]))
        passages = (first, variant, copy)
        ids = [p.id for p in passages]
        with patch.object(catalog, "load", return_value=passages), \
                patch.object(collation, "_words", wraps=collation._words) as scans:
            for multiplicity in (False, True):
                for run in (1, 2):
                    with self.subTest(multiplicity=multiplicity, run=run):
                        scans.reset_mock()
                        pairs = self.collate(ids, multiplicity=multiplicity)["alignments"]
                        self.assertEqual(scans.call_count, 2)
                        self.assertCountEqual([c.args[0] for c in scans.call_args_list],
                                              [first.excerpt, variant.excerpt])
                        self.assertEqual([(p["left"], p["right"]) for p in pairs],
                                         list(combinations(ids, 2)))
                        for pair, originals in zip(pairs, combinations(passages, 2)):
                            for side, passage in enumerate(originals):
                                text = "".join(row[side] or "" for row in pair["rows"])
                                self.assertEqual(text, passage.excerpt)

    def test_optimal_occurrence_pairs(self):
        self.assertIn("multiplicity", inspect.signature(self.collate).parameters)
        for first, second, multiple in [
            ("cyril-cross", "gregory-passion", True),
            ("arius-before", "nicaea-before", False),
            ("john-spirit", "quicumque-spirit", False),
        ]:
            for ids in ([first, second], [second, first]):
                with self.subTest(ids=ids):
                    baseline = self.collate(ids)
                    report = self.collate(ids, multiplicity=True)
                    pair, = report["alignments"]
                    self.assertIs(pair.pop("multiple_optima"), multiple)
                    self.assertEqual(report, baseline)
                    if multiple:
                        side = ids.index("cyril-cross")
                        rows = pair["rows"]
                        match, = [i for i, row in enumerate(rows) if all(row)]
                        self.assertEqual(sum(row[side] == "σαρκὶ" for row in rows[:match]),
                                         1 if side == 0 else 0)

        ids = ["cyril-cross", "gregory-passion"]
        args = ["-B", "-m", "casaubon.collation", *ids, "--multiplicity"]
        self.assertIn("Optimal occurrence pairings: multiple", invoke(*args))
        self.assertEqual(json.loads(invoke(*args, "--json")), self.collate(ids, multiplicity=True))

    def test_gap_orders_and_repeated_matches(self):
        self.assertIn("multiplicity", inspect.signature(self.collate).parameters)
        a, b = catalog.load()[:2]
        for left, right, multiple in [
            ("a", "b", False),
            ("a x b", "c x d", False),
            ("x x", "x x", False),
            ("x y y", "x y", True),
            ("x y", "y x", True),
            ("x " * 249, "x " * 399, True),
        ]:
            passages = (replace(a, excerpt=left), replace(b, excerpt=right))
            with self.subTest(left=left, right=right), patch.object(catalog, "load", return_value=passages):
                pair, = self.collate([a.id, b.id], multiplicity=True)["alignments"]
                self.assertIs(pair["multiple_optima"], multiple)
        longer = replace(b, excerpt="x " * 400)
        with patch.object(catalog, "load", return_value=(replace(a, excerpt="x " * 249), longer)):
            with self.assertRaisesRegex(ValueError, "100000"):
                self.collate([a.id, b.id], multiplicity=True)

    def test_opposite_signs_and_invalid_ids(self):
        report = self.collate(["arius-before", "nicaea-before"])
        self.assertEqual(report["shared"], {})
        pair, = report["alignments"]
        self.assertEqual([a for a, b in pair["rows"] if a and b], ["πρὶν", "οὐκ", "ἦν"])
        for ids in (["arius-before"], ["arius-before"] * 2, ["arius-before", "nicaea"]):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                self.collate(ids)
        error = invoke("-B", "-m", "casaubon.collation", "nicaea-son", "missing", ok=False)
        self.assertIn("unknown passage", error)
        self.assertNotIn("Traceback", error)

    def test_unlinked_repetitions_and_table_limit(self):
        a, b = catalog.load()[:2]
        a = replace(a, document=None, grants=(), excerpt="πρὸ " * 249)
        b = replace(b, excerpt="πρὸ " * 399)
        with patch.object(catalog, "load", return_value=(a, b)):
            report = self.collate([a.id, b.id])
        self.assertEqual(report["shared"], {})
        self.assertEqual(report["passages"][0]["locators"], {})
        pair, = report["alignments"]
        self.assertEqual(pair["rows"].count(["πρὸ", "πρὸ"]), 249)
        self.assertEqual(pair["rows"].count([None, "πρὸ"]), 150)
        longer = replace(b, excerpt=b.excerpt + "πρὸ")
        with patch.object(catalog, "load", return_value=(a, longer)):
            with self.assertRaisesRegex(ValueError, "100000"):
                self.collate([a.id, b.id])
