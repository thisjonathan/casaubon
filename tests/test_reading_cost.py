import inspect
import json
import subprocess
import sys
import unittest
from itertools import combinations

from casaubon import dialogue, readings
from casaubon.registry import ROOT


class ReadingCostCliTests(unittest.TestCase):
    def cli(self, *args, status=0, diagnostic=None):
        result = subprocess.run([sys.executable, "-B", "-m", "casaubon.readings", *args],
                                cwd=ROOT, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, status, result.stderr)
        if status:
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)
            if diagnostic:
                self.assertIn(diagnostic, result.stderr)
        return result.stdout

    def test_survive_loss_cli(self):
        self.assertIn("survive_loss", inspect.signature(readings.reading_cost).parameters)
        flag = "--survive-loss"
        self.cli("one nature", "553", flag, status=2, diagnostic=flag + " requires --cost")
        self.cli("--batch", "553", flag, status=2, diagnostic="without a phrase or table")
        keys = ["553", "681", "2014"]
        for paired, docs, budget, label in [
            (False, keys, 8, "Minimum  553, 681, 2014"),
            (True, keys, 6, "TRUNCATED  Enumeration incomplete"),
            (True, keys, 4, "TRUNCATED  Minimum unknown"),
            (False, keys[:2], 0, "INFEASIBLE"),
        ]:
            args = ["one nature", *docs, "--cost", flag, "--all-minima",
                    "--max-checks", str(budget)]
            if paired:
                args.append("--paired")
            self.assertEqual(json.loads(self.cli(*args, "--json")), readings.reading_cost(
                "one nature", docs, paired=paired, survive_loss=True, all_minima=True,
                max_checks=budget))
            report = self.cli(*args)
            self.assertIn(label, report)
            if label == "INFEASIBLE":
                self.assertNotIn("TRUNCATED", report)

    def test_paired_cost_diagnostics_and_recovery(self):
        args = ("one nature", "553", "681")
        self.cli(*args, "--paired", "--json", status=2, diagnostic="--paired requires --cost")
        self.cli(*args, "--cost", "--direct", status=2,
                 diagnostic="--cost cannot be combined with --direct")
        self.cli(*args, "--cost", "--paired", "--direct", "--json", status=2,
                 diagnostic="--cost cannot be combined with --direct")
        self.cli("--batch", "553", "--paired", status=2, diagnostic="without a phrase or table")
        result = json.loads(self.cli(*args, "--cost", "--paired", "--json"))
        self.assertEqual(result["minimum"], ["553"])
        self.assertEqual(result["rows"][2]["vector"], [
            {"direct_verdict": "open", "verdict": "opposed"},
            {"direct_verdict": "open", "verdict": "opposed"},
        ])
        report = self.cli(*args, "--cost", "--paired")
        self.assertIn("553 direct OPPOSED  closure OPPOSED", report)
        self.assertIn("553 direct OPEN  closure OPPOSED", report)
        self.assertIn("Minimum  553", report)

    def test_paired_cli_matches_api_across_enumeration_cutoffs(self):
        self.assertIn("paired", inspect.signature(readings.reading_cost).parameters)
        keys = ["553", "681", "2014"]
        # The third check tries 681, leaving the second winner just outside the budget.
        for budget, minima, bounds, truncated in [
            (0, [], (0, 3), True),
            (3, [["553"]], (1, 1), True),
            (4, [["553"], ["2014"]], (1, 1), False),
        ]:
            with self.subTest(budget=budget):
                report = json.loads(self.cli("one nature", *keys, "--cost", "--paired",
                                             "--all-minima", "--max-checks", str(budget), "--json"))
                self.assertEqual(report, readings.reading_cost(
                    "one nature", keys, paired=True, all_minima=True, max_checks=budget))
                self.assertEqual(report["checked"], budget)
                self.assertEqual(report["minima"], minima)
                self.assertEqual((report["lower_bound"], report["upper_bound"]), bounds)
                self.assertEqual(report["truncated"], truncated)

    def test_cost_json_and_cutoff(self):
        args = ("one nature", "553", "681", "--cost", "--json")
        full = json.loads(self.cli(*args))
        self.assertEqual(full, readings.reading_cost("one nature", ["553", "681"]))
        self.assertEqual(full["minimum"], ["553", "681"])
        self.assertEqual(full["checked"], 4)
        limited = json.loads(self.cli(*args, "--max-checks", "2"))
        self.assertTrue(limited["truncated"])
        self.assertIsNone(limited["minimum"])
        self.assertEqual(limited["checked"], 2)
        self.assertEqual([limited["lower_bound"], limited["upper_bound"]], [1, 2])
        self.assertEqual(limited["rows"], full["rows"])

    def test_cost_text_and_ties(self):
        args = ("one nature", "553", "--cost")
        self.assertIn("Tied verdicts  fusion, number", self.cli(*args))
        self.assertEqual(json.loads(self.cli(*args, "--json"))["indistinguishable"],
                         [["fusion", "number"]])
        expanded = ("one nature", "553", "681", "2014", "--cost")
        self.assertEqual(json.loads(self.cli(*expanded, "--json"))["minimum"], ["2014"])
        self.assertIn("Minimum  2014", self.cli(*expanded))
        limited = self.cli("one nature", "553", "681", "--cost", "--max-checks", "2")
        for fragment in ("TRUNCATED", "[1, 2]", "count(natures,one)", "681 OPEN"):
            self.assertIn(fragment, limited)
        self.assertIn("Minimum  (empty set)", self.cli("one will", "553", "--cost"))

    def test_all_minima_cli(self):
        args = ("one will", "2014", "681", "--cost")
        default = json.loads(self.cli(*args, "--json"))
        self.assertNotIn("minima", default)
        self.assertEqual((default["minimum"], default["checked"]), (["2014"], 2))
        for budget, minima, truncated in [(0, [], True), (2, [["2014"]], True),
                                          (3, [["2014"], ["681"]], False)]:
            result = json.loads(self.cli(*args, "--all-minima", "--json",
                                         "--max-checks", str(budget)))
            self.assertEqual(result["minima"], minima)
            self.assertEqual(result["checked"], budget)
            self.assertEqual(result["truncated"], truncated)
        partial = self.cli(*args, "--all-minima", "--max-checks", "2")
        for fragment in ("Minimum size  1", "Minimum  2014", "TRUNCATED", "incomplete"):
            self.assertIn(fragment, partial)
        self.assertNotIn("Minimum unknown", partial)
        tied = json.loads(self.cli("one will", "553", "--cost", "--all-minima",
                                   "--max-checks", "1", "--json"))
        self.assertEqual(tied["minima"], [[]])
        self.assertFalse(tied["truncated"])
        self.cli("one will", "681", "--all-minima", status=2)

    def test_modes_and_errors(self):
        registry = self.cli("--cost", "!one will", "--json", "--max-checks", "0")
        self.assertEqual(json.loads(registry), readings.reading_cost("!one will", max_checks=0))
        table = self.cli("one nature", "553", "--reading", "union", "--c", "--json")
        self.assertEqual(json.loads(table), readings.reading_table(
            "one nature", "553", reading="union", credits=True))
        for opts in [("--cost", "--reading", "union"), ("--cost", "--with-passages"),
                     ("--cost", "--credits"), ("--max-checks", "0"),
                     ("--cost", "--max-checks", "-1"), ("--cost", "--max-checks", "1.5")]:
            with self.subTest(opts=opts):
                self.cli("one nature", "553", "--json", *opts, status=2)


class ReadingCostTests(unittest.TestCase):
    def test_cyril_edit_crossed_with_rule_and_document_loss(self):
        params = inspect.signature(readings.reading_cost).parameters
        self.assertIn("survive_omissions", params)
        self.assertEqual(params["survive_omissions"].kind, inspect.Parameter.KEYWORD_ONLY)
        keys = ["Cyril12", "Gregory101"]
        edit = [("Cyril12", "suffered(word,human)")]
        for paired in (False, True):
            options = dict(paired=paired, survive_loss=True, all_minima=True)
            baseline = readings.reading_cost("God suffered", keys, survive_rules=["cross"], **options)
            self.assertTrue(baseline["feasible"])
            self.assertEqual(baseline["minima"], [keys])
            self.assertNotIn("survive_omissions", baseline)
            self.assertEqual(baseline, readings.reading_cost(
                "God suffered", keys, survive_rules=["cross"], survive_omissions=[], **options))
            edited = readings.reading_cost("God suffered", keys, survive_omissions=edit, **options)
            self.assertTrue(edited["feasible"])
            self.assertEqual(edited["minima"], [keys])
            failed = readings.reading_cost("God suffered", keys, survive_omissions=edit,
                                           survive_rules=["cross"], max_checks=0, **options)
            self.assertEqual(failed["rows"], baseline["rows"])
            self.assertFalse(failed["feasible"])
            self.assertFalse(failed["truncated"])
            self.assertEqual((failed["checked"], failed["minimum"], failed["minima"]), (0, None, []))
            self.assertEqual((failed["lower_bound"], failed["upper_bound"]), (None, None))

    def test_gregory_simultaneous_omissions(self):
        self.assertIn("survive_omissions", inspect.signature(readings.reading_cost).parameters)
        keys = ["Cyril12", "Gregory101"]
        original = {key: dict(dialogue.DOCS[key].claims) for key in keys}
        event = ("Gregory101", "suffered(word,human)")
        denial = ("Gregory101", "!suffered(word,divine)")
        for paired in (False, True):
            for grant in (event, denial):
                result = readings.reading_cost("God suffered", keys, paired=paired,
                                               survive_loss=True, survive_omissions=[grant])
                self.assertEqual(result["minimum"], keys)
            both = readings.reading_cost("God suffered", keys, paired=paired, survive_loss=True,
                                         survive_omissions=iter([event, denial, event]))
            self.assertEqual(both["survive_omissions"], [denial, event])
            self.assertFalse(both["feasible"])
            self.assertEqual(both["checked"], 0)
            alone = readings.reading_cost("God suffered", "Gregory101", paired=paired,
                                          survive_omissions=[denial, event])
            self.assertFalse(alone["feasible"])
            self.assertEqual(alone["indistinguishable"], [])
        self.assertEqual(original, {key: dialogue.DOCS[key].claims for key in keys})

    def test_edited_subset_budget_and_validation(self):
        self.assertIn("survive_omissions", inspect.signature(readings.reading_cost).parameters)
        keys = ["Cyril12", "Gregory101", "431"]
        edit = [("Cyril12", "suffered(word,human)"), ("Gregory101", "suffered(word,human)")]
        for budget, minima in [(0, []), (3, [["Gregory101"]]), (4, [["Gregory101"], ["431"]])]:
            result = readings.reading_cost("!God suffered", keys, survive_omissions=edit,
                                           survive_rules=["cross", "passion"], max_checks=budget,
                                           all_minima=True)
            self.assertTrue(result["feasible"])
            self.assertEqual(result["minima"], minima)
            self.assertEqual(result["checked"], budget)
            self.assertEqual(result["truncated"], budget < 4)
        for invalid in (None, "Cyril12", [("Cyril12",)], [(None, "x")],
                        [("Gregory101", "suffered(word,human)")],
                        [("Cyril12", "!suffered(word,human)")],
                        [("Leo28", "suffered(word,human)")]):
            with self.assertRaises(ValueError):
                readings.reading_cost("God suffered", ["Cyril12", "Leo28"],
                                      survive_omissions=invalid, max_checks=0)

    def test_shared_rule_dependency_and_document_loss(self):
        self.assertIn("survive_rules", inspect.signature(readings.reading_cost).parameters)
        keys = ["Leo28", "553"]
        for paired in (False, True):
            ordinary = readings.reading_cost("God suffered", keys, paired=paired, survive_loss=True)
            self.assertEqual(ordinary["minimum"], keys)
            self.assertNotIn("survive_rules", ordinary)
            self.assertEqual(ordinary, readings.reading_cost(
                "God suffered", keys, paired=paired, survive_loss=True, survive_rules=[]))
            trial = dict(paired=paired, survive_rules=["cross"], all_minima=True)
            failed = readings.reading_cost("God suffered", keys, max_checks=0, **trial)
            self.assertEqual(failed["rows"], ordinary["rows"])
            self.assertEqual(failed["indistinguishable"], [])
            self.assertFalse(failed["feasible"])
            self.assertFalse(failed["truncated"])
            self.assertEqual((failed["checked"], failed["minimum"], failed["minima"]), (0, None, []))
            self.assertEqual((failed["lower_bound"], failed["upper_bound"]), (None, None))
            three = keys + ["Cyril12"]
            single = readings.reading_cost("God suffered", three, **trial)
            self.assertEqual(single["minima"], [["Cyril12"]])
            repeated = readings.reading_cost("God suffered", three * 2, survive_loss=True, **trial)
            self.assertFalse(repeated["feasible"])
            both = readings.reading_cost("God suffered", three + ["431"], survive_loss=True, **trial)
            self.assertEqual(both["minima"], [["Cyril12", "431"]])
            self.assertFalse(both["truncated"])

    def test_individual_omissions_keep_baseline_pairs(self):
        self.assertIn("survive_rules", inspect.signature(readings.reading_cost).parameters)
        # In 553, dropping both rules together would tie union with number.
        labels = ["united", "naturesTwoExcludesOne", "united"]
        result = readings.reading_cost("one nature", "553", survive_rules=iter(labels))
        self.assertEqual(result["survive_rules"], sorted(set(labels)))
        self.assertEqual(result["indistinguishable"], [["fusion", "number"]])
        self.assertEqual(result["minimum"], ["553"])
        # The baseline tie breaks without the count rule. Only paired observations
        # can separate fusion from number in 553 under the baseline as well.
        for paired, winner in [(False, ["553", "681"]), (True, ["553"])]:
            result = readings.reading_cost("one nature", ["553", "681"], paired=paired,
                                           survive_rules=labels)
            self.assertEqual(result["minimum"], winner)
        for bad in (["cross", "missing"], [None], "cross"):
            with self.assertRaisesRegex(ValueError, "rule"):
                readings.reading_cost("God suffered", "553", survive_rules=bad, max_checks=0)

    def test_rule_withdrawal_enumeration_budget(self):
        self.assertIn("survive_rules", inspect.signature(readings.reading_cost).parameters)
        keys = ["Leo28", "Cyril12", "431"]
        for budget, minima in [(0, []), (3, [["Cyril12"]]), (4, [["Cyril12"], ["431"]])]:
            result = readings.reading_cost("!God suffered", keys, survive_rules=["cross", "passion"],
                                           max_checks=budget, all_minima=True)
            self.assertTrue(result["feasible"])
            self.assertEqual(result["checked"], budget)
            self.assertEqual(result["truncated"], budget < 4)
            self.assertEqual(result["minima"], minima)
            self.assertEqual((result["lower_bound"], result["upper_bound"]),
                             (1, 1) if minima else (0, 3))

    def test_survive_loss_against_actual_deletions(self):
        self.assertIn("survive_loss", inspect.signature(readings.reading_cost).parameters)
        keys = ["553", "681", "2014"]
        for paired, winner in [(False, keys), (True, ["553", "2014"])]:
            ordinary = readings.reading_cost("one nature", keys, paired=paired)
            self.assertNotIn("survive_loss", ordinary)
            self.assertNotIn("feasible", ordinary)
            self.assertEqual(ordinary["minimum"], ["553"] if paired else ["2014"])
            result = readings.reading_cost("one nature", keys, paired=paired,
                                           survive_loss=True, all_minima=True)
            self.assertTrue(result["survive_loss"])
            self.assertTrue(result["feasible"])
            self.assertEqual(result["rows"], ordinary["rows"])
            self.assertEqual(result["minima"], [winner])
            self.assertFalse(result["truncated"])
            self.assertEqual(result["checked"], 7 if paired else 8)
            # Rebuild the table after each loss and compare with the original partition.
            def distinct_rows(docs):
                rows = readings.reading_table("one nature", docs, direct=paired)["rows"]
                return {tuple((cell.get("direct_verdict"), cell["verdict"])
                              for cell in row["cells"]) for row in rows}

            self.assertEqual(len(distinct_rows(keys)), 3)
            for lost in result["minimum"]:
                remaining = [key for key in result["minimum"] if key != lost]
                self.assertEqual(len(distinct_rows(remaining)), 3)

    def test_survive_loss_infeasible_and_tied(self):
        self.assertIn("survive_loss", inspect.signature(readings.reading_cost).parameters)
        for paired in (False, True):
            for keys in (["553", "681"], ["553", "681"] * 2, ["553", "553"]):
                result = readings.reading_cost("one nature", keys, paired=paired,
                                               survive_loss=True, all_minima=True, max_checks=0)
                self.assertFalse(result["feasible"])
                self.assertFalse(result["truncated"])
                self.assertEqual(result["checked"], 0)
                self.assertEqual((result["minimum"], result["minima"]), (None, []))
                self.assertEqual((result["lower_bound"], result["upper_bound"]), (None, None))
            tied = readings.reading_cost("one will", "553", paired=paired, survive_loss=True,
                                         all_minima=True, max_checks=1)
            self.assertTrue(tied["feasible"])
            self.assertEqual((tied["minimum"], tied["minima"]), ([], [[]]))
            self.assertFalse(tied["truncated"])

    def test_survive_loss_cutoffs_and_order(self):
        self.assertIn("survive_loss", inspect.signature(readings.reading_cost).parameters)
        keys = ["553", "681", "2014"]
        winner = ["553", "2014"]
        for budget, minima, bounds in [(0, [], (0, 3)), (5, [], (2, 3)),
                                       (6, [winner], (2, 2)), (7, [winner], (2, 2))]:
            result = readings.reading_cost("one nature", iter(keys + ["553"]), paired=True,
                                           survive_loss=True, all_minima=True, max_checks=budget)
            self.assertTrue(result["feasible"])
            self.assertEqual(result["documents"], keys)
            self.assertEqual(result["checked"], budget)
            self.assertEqual(result["truncated"], budget < 7)
            self.assertEqual(result["minima"], minima)
            self.assertEqual(result["minimum"], winner if minima else None)
            self.assertEqual((result["lower_bound"], result["upper_bound"]), bounds)
        keys = ["2014", "553", "451"]
        result = readings.reading_cost("one nature", keys, paired=True, survive_loss=True,
                                       all_minima=True)
        self.assertEqual(result["minima"], [list(pair) for pair in combinations(keys, 2)])
        first = readings.reading_cost("one nature", keys, paired=True, survive_loss=True)
        self.assertEqual((first["minimum"], first["checked"]), (keys[:2], 5))

    def test_paired_grants_separate_equal_conclusions(self):
        self.assertIn("paired", inspect.signature(readings.reading_cost).parameters)
        keys = ["553", "681"]
        self.assertEqual(readings.reading_cost("one nature", keys)["minimum"], keys)
        result = readings.reading_cost("one nature", keys, paired=True)
        self.assertEqual((result["minimum"], result["checked"]), (["553"], 2))
        self.assertEqual(result["indistinguishable"], [])
        self.assertEqual((result["lower_bound"], result["upper_bound"]), (1, 1))
        self.assertFalse(result["truncated"])
        default = readings.reading_cost("one nature", "553")
        self.assertEqual(default["indistinguishable"], [["fusion", "number"]])
        single = readings.reading_cost("one nature", "553", paired=True)
        self.assertEqual(single["indistinguishable"], [])
        self.assertEqual([r["sense"] for r in single["rows"]], ["union", "fusion", "number"])
        self.assertEqual({r["sense"]: r["vector"] for r in single["rows"]}, {
            "union": [{"direct_verdict": "open", "verdict": "supported"}],
            "fusion": [{"direct_verdict": "opposed", "verdict": "opposed"}],
            "number": [{"direct_verdict": "open", "verdict": "opposed"}],
        })

    def test_paired_all_minima_and_budget(self):
        self.assertIn("paired", inspect.signature(readings.reading_cost).parameters)
        keys = ["553", "681", "2014"]
        full = readings.reading_cost("one nature", keys, paired=True, all_minima=True)
        self.assertEqual(full["minima"], [["553"], ["2014"]])
        self.assertEqual(full["checked"], 4)
        self.assertFalse(full["truncated"])
        reverse = readings.reading_cost("one nature", reversed(keys), paired=True, all_minima=True)
        self.assertEqual(reverse["minima"], [["2014"], ["553"]])
        self.assertEqual(reverse["minimum"], ["2014"])
        for budget, minima in [(0, []), (2, [["553"]]), (4, [["553"], ["2014"]])]:
            with self.subTest(budget=budget):
                result = readings.reading_cost("one nature", iter(keys + ["553"]), paired=True,
                                               all_minima=True, max_checks=budget)
                self.assertEqual(result["documents"], keys)
                self.assertEqual(result["rows"], full["rows"])
                self.assertEqual(result["rows"][1]["vector"][0],
                                 {"direct_verdict": "opposed", "verdict": "opposed"})
                self.assertEqual(result["checked"], budget)
                self.assertEqual(result["truncated"], budget < 4)
                self.assertEqual(result["minima"], minima)
                self.assertEqual(result["minimum"], ["553"] if minima else None)
                self.assertEqual((result["lower_bound"], result["upper_bound"]),
                                 (1, 1) if minima else (0, 3))
        tied = readings.reading_cost("one will", "553", paired=True, max_checks=0)
        self.assertEqual(tied["indistinguishable"], [["natural", "personal"]])

    def test_all_minima_in_input_order_and_cutoffs(self):
        self.assertIn("all_minima", inspect.signature(readings.reading_cost).parameters)
        for first, second in [("681", "2014"), ("2014", "681")]:
            keys = [first, second, first]
            default = readings.reading_cost("one will", keys)
            self.assertEqual((default["minimum"], default["checked"]), ([first], 2))
            self.assertNotIn("minima", default)
            for budget in range(5):
                with self.subTest(first=first, budget=budget):
                    result = readings.reading_cost("one will", iter(keys), all_minima=True,
                                                   max_checks=budget)
                    self.assertEqual(result["checked"], min(budget, 3))
                    self.assertEqual(result["truncated"], budget < 3)
                    self.assertEqual(result["minima"], [[first], [second]][:max(0, budget - 1)])
                    self.assertEqual(result["minimum"], [first] if budget >= 2 else None)
                    self.assertEqual((result["lower_bound"], result["upper_bound"]),
                                     (1, 1) if budget >= 2 else (budget, 2))
                    self.assertEqual(result["rows"], default["rows"])

    def test_all_minima_nonconsecutive_winning_pairs(self):
        keys = ["553", "681", "451"]
        first = ["553", "681"]
        second = ["681", "451"]
        # The sixth check pairs 553 with 451, leaving fusion and number tied.
        for budget, minima, bounds, checked, truncated in [
            (4, [], (2, 3), 4, True),
            (5, [first], (2, 2), 5, True),
            (6, [first], (2, 2), 6, True),
            (7, [first, second], (2, 2), 7, False),
            (8, [first, second], (2, 2), 7, False),
        ]:
            with self.subTest(budget=budget):
                result = readings.reading_cost("one nature", keys, all_minima=True,
                                               max_checks=budget)
                self.assertEqual(result["minimum"], first if minima else None)
                self.assertEqual(result["minima"], minima)
                self.assertEqual((result["lower_bound"], result["upper_bound"]), bounds)
                self.assertEqual(result["checked"], checked)
                self.assertEqual(result["truncated"], truncated)

    def test_all_minima_when_every_reading_ties(self):
        self.assertIn("all_minima", inspect.signature(readings.reading_cost).parameters)
        result = readings.reading_cost("one will", "553", all_minima=True, max_checks=1)
        self.assertEqual(result["indistinguishable"], [["natural", "personal"]])
        self.assertEqual((result["minimum"], result["minima"]), ([], [[]]))
        self.assertEqual(result["checked"], 1)
        self.assertFalse(result["truncated"])

    def test_two_documents_and_exact_budget(self):
        self.assertTrue(hasattr(readings, "reading_cost"))
        keys = ["553", "681", "553"]
        result = readings.reading_cost(" One  Nature ", iter(keys), max_checks=4)
        self.assertEqual(result["documents"], ["553", "681"])
        self.assertEqual(result["minimum"], ["553", "681"])
        self.assertEqual(result["indistinguishable"], [])
        self.assertEqual(result["checked"], 4)
        self.assertFalse(result["truncated"])
        self.assertEqual((result["lower_bound"], result["upper_bound"]), (2, 2))
        self.assertEqual([row["vector"] for row in result["rows"]],
                         [["supported", "open"], ["opposed", "open"], ["opposed", "opposed"]])
        limited = readings.reading_cost("one nature", keys, max_checks=2)
        self.assertTrue(limited["truncated"])
        self.assertIsNone(limited["minimum"])
        self.assertEqual(limited["checked"], 2)
        self.assertEqual((limited["lower_bound"], limited["upper_bound"]), (1, 2))
        self.assertEqual(limited["rows"], result["rows"])
        self.assertEqual(limited["indistinguishable"], [])

    def test_full_vector_ties_and_empty_minimum(self):
        self.assertTrue(hasattr(readings, "reading_cost"))
        partial = readings.reading_cost("one nature", "553")
        self.assertEqual(partial["indistinguishable"], [["fusion", "number"]])
        self.assertEqual(partial["minimum"], ["553"])
        tied = readings.reading_cost("one will", "553", max_checks=1)
        self.assertEqual(tied["indistinguishable"], [["natural", "personal"]])
        self.assertEqual(tied["minimum"], [])
        self.assertFalse(tied["truncated"])
        self.assertEqual(readings.reading_cost("one will", ["2014", "681"])["minimum"],
                         ["2014"])
        self.assertEqual(readings.reading_cost("one will")["documents"], list(dialogue.DOCS))

    def test_signed_tables_against_pairwise_reference(self):
        self.assertTrue(hasattr(readings, "reading_cost"))
        keys = ["325", "553", "681", "2014", "Leo28"]
        for phrase in dialogue.PHRASES:
            for query in (phrase, "!" + phrase):
                with self.subTest(query=query):
                    table = readings.reading_table(query, keys)
                    result = readings.reading_cost(query, keys)
                    rows = [{"sense": row["sense"], "claim": row["claim"],
                             "vector": [cell["verdict"] for cell in row["cells"]]}
                            for row in table["rows"]]
                    self.assertEqual(result["rows"], rows)
                    # Each unequal pair requires a hit on some differing document.
                    differences = [{i for i, (a, b) in enumerate(zip(x["vector"], y["vector"]))
                                    if a != b}
                                   for j, x in enumerate(rows) for y in rows[:j]]
                    subsets = [[i for i in range(len(keys)) if mask & (1 << i)]
                               for mask in range(1 << len(keys))]
                    best = min((s for s in subsets if all(d.intersection(s) for d in differences if d)),
                               key=lambda s: (len(s), s))
                    self.assertEqual(result["minimum"], [keys[i] for i in best])

    def test_zero_budget_and_invalid_inputs(self):
        self.assertTrue(hasattr(readings, "reading_cost"))
        result = readings.reading_cost("one will", "681", max_checks=0)
        self.assertTrue(result["truncated"])
        self.assertIsNone(result["minimum"])
        self.assertEqual(result["checked"], 0)
        for limit in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                readings.reading_cost("one will", "681", max_checks=limit)
        for phrase, keys in [("one will", []), ("one will", "missing"), ("fusion", "553")]:
            with self.assertRaises(ValueError):
                readings.reading_cost(phrase, keys, max_checks=0)
