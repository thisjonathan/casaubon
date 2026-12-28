"""Document and finer repairs checked against independently rebuilt closures."""
from collections import UserDict
from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
from itertools import combinations
import json
import unittest
from unittest.mock import patch

from casaubon import conflicts
from casaubon.corpus import RULES
from casaubon.dialogue import clashes, close
from casaubon.provenance import build_graph
from casaubon.registry import DOCS


class PreservingRepairTests(unittest.TestCase):
    docs = ("Cyril12", "Gregory101")
    trials = (("H", "!suffered(word,human)"), ("D", "suffered(word,divine)"))
    title = "theotokos(mary)"

    def search(self, **changes):
        options = dict(docs=self.docs, assumptions=self.trials, preserve=[self.title],
                       unit="grant", rules=["cross"])
        return conflicts.preserving_repairs(**(options | changes))

    def exhaustive(self, unit, rules, omissions=()):
        # Compute closure afresh for every assignment, even supersets of repairs.
        grants = [(p, (d, p if unit == "grant" else locator))
                  for d in self.docs for p, locator in DOCS[d].claims.items()
                  if (d, p) not in omissions]
        domain = sorted({key for _, key in grants}) + list(rules)
        valid = set()
        checked = 0
        for size in range(len(domain) + 1):
            for subset in combinations(domain, size):
                checked += 1
                drop = frozenset(subset)
                known = {p for _, p in self.trials} | {p for p, key in grants if key not in drop}
                before = -1
                while len(known) != before:
                    before = len(known)
                    for name, rule in RULES.items():
                        if name not in drop and known.issuperset(rule.premises):
                            known.add(rule.conclusion)
                if self.title in known and not any("!" + p in known for p in known):
                    valid.add(drop)
        return checked, {s for s in valid if not any(t < s for t in valid)}

    def test_edited_passages_and_grants(self):
        self.assertIn("omissions", signature(conflicts.preserving_repairs).parameters)
        human = "suffered(word,human)"
        divine = "suffered(word,divine)"
        gregory = (("Gregory101", human), ("Gregory101", "!" + divine))
        shorter = gregory + (("Cyril12", human),)
        passage = ((("Cyril12", "Twelve Anathemas, 12"),), ())
        readings = (
            ((), 256, ()),
            (gregory, 64, (passage,)),
            (shorter, 32, (passage, ((), ("cross",)))),
        )
        for unit, budget in (("grant", (13, 5)), ("passage", (12, 0))):
            original = self.search(unit=unit)
            self.assertEqual(self.search(unit=unit, omissions=[]), original)
            self.assertEqual((original["requirement_checks"], original["combination_checks"]), budget)
            for omitted, grant_count, expected_passages in readings:
                with self.subTest(unit=unit, omitted=omitted):
                    report = self.search(unit=unit, omissions=omitted)
                    self.assertFalse(report["truncated"])
                    self.assertEqual(report["baseline"], [human] if omitted else [divine, human])
                    if unit == "passage":
                        self.assertCountEqual(report["repairs"], expected_passages)
                    actual = [frozenset(e + r) for e, r in report["repairs"]]
                    checked, minimal = self.exhaustive(unit, ("cross",), omitted)
                    self.assertEqual(checked, grant_count if unit == "grant" else 16)
                    self.assertCountEqual(actual, minimal)
                    for limit, counter in (("max_requirements", "requirement_checks"),
                                           ("max_combinations", "combination_checks")):
                        if report[counter] == 0:
                            # Title fixes Gregory's passage. No possible withdrawal
                            # can clear the clash, even at a zero search budget.
                            self.assertEqual((unit, omitted, counter),
                                             ("passage", (), "combination_checks"))
                            self.assertEqual(self.search(unit=unit, max_combinations=0),
                                             dict(report, max_combinations=0))
                            continue
                        short = self.search(unit=unit, omissions=omitted,
                                            **{limit: report[counter] - 1})
                        self.assertTrue(short["truncated"])
                        self.assertIsNone(short["repairs"])
                        self.assertEqual(short["baseline"], report["baseline"])

    def test_omissions_only_remove_selected_documentary_proofs(self):
        self.assertIn("omissions", signature(conflicts.preserving_repairs).parameters)
        for invalid in (("681", self.title), ("Gregory101", "suffered(word,divine)"),
                        ("Cyril12", "Twelve Anathemas, 12"), ("Cyril12",)):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.search(omissions=[invalid])
        title = ("Gregory101", self.title)
        for unit in ("grant", "passage"):
            with self.subTest(unit=unit):
                absent = self.search(unit=unit, omissions=[title], assumptions=[])
                self.assertEqual(absent["repairs"], ())
                fixed = self.search(unit=unit, omissions=iter([title, title]),
                                    assumptions=[("T", self.title)])
                self.assertEqual(fixed["omissions"], [title])
                self.assertEqual(fixed["repairs"], (((), ()),))
                # Losing the last premise also removes the derived clash.
                empty = self.search(unit=unit, docs=["Cyril12"], preserve=[],
                                    omissions=[("Cyril12", p) for p in DOCS["Cyril12"].claims])
                self.assertEqual(empty["baseline"], [])
                self.assertEqual(empty["repairs"], (((), ()),))

    def test_passion_and_marian_title(self):
        self.assertTrue(hasattr(conflicts, "preserving_repairs"))
        common = frozenset({("Gregory101", "suffered(word,human)"),
                            ("Gregory101", "!suffered(word,divine)"),
                            ("Cyril12", "suffered(word,human)")})
        fixed = common | {("Cyril12", "crucified(word,human)")}
        for unit, rules, count, expected in (
                ("grant", ("cross",), 256, {fixed, common | {"cross"}}),
                ("passage", ("cross",), 16, set()),
                ("grant", (), 128, {fixed})):
            with self.subTest(unit=unit, rules=rules):
                report = self.search(unit=unit, rules=rules)
                self.assertFalse(report["truncated"])
                self.assertEqual(report["baseline"], ["suffered(word,divine)", "suffered(word,human)"])
                actual = [frozenset(e + r) for e, r in report["repairs"]]
                self.assertCountEqual(actual, expected)
                self.assertEqual(self.exhaustive(unit, rules), (count, set(actual)))
        whole = conflicts.repairs(docs=self.docs, assumptions=self.trials, max_checks=3)
        self.assertEqual(whole["repairs"], [{"drop": list(self.docs), "keep": []}])

    def test_both_search_limits(self):
        self.assertTrue(hasattr(conflicts, "preserving_repairs"))
        complete = self.search()
        limits = dict(max_requirements=13, max_combinations=5)
        self.assertEqual((complete["requirement_checks"], complete["combination_checks"]), (13, 5))
        self.assertEqual(self.search(**limits)["repairs"], complete["repairs"])
        for name, counter in (("max_requirements", "requirement_checks"),
                              ("max_combinations", "combination_checks")):
            limit = limits[name]
            short = self.search(**{name: limit - 1})
            self.assertTrue(short["truncated"])
            self.assertIsNone(short["repairs"])
            self.assertLess(short[counter], limit)
            with self.assertRaises(ValueError):
                self.search(**{name: True})

    def test_signed_constraints_and_fixed_trials(self):
        self.assertTrue(hasattr(conflicts, "preserving_repairs"))
        clean = self.search(assumptions=[], preserve=["!suffered(word,divine)", self.title])
        self.assertEqual(clean["repairs"], (((), ()),))
        self.assertEqual(self.search(assumptions=[], preserve=["!theotokos(mary)"])["repairs"], ())
        self.assertEqual(self.search(assumptions=[("A", "union"), ("B", "!union")])["repairs"], ())
        self.assertEqual(self.search(preserve=[self.title, "!suffered(word,divine)"])["repairs"], ())
        # The second letter needs the identity premise for both birth and passion.
        derived = self.search(docs=["431"], assumptions=self.trials[:1], rules=["passion"])
        self.assertEqual(derived["repairs"], (
            ((), ("passion",)), ((("431", "suffered(child,human)"),), ())))
        for options in (dict(unit="document"), dict(rules=["unknown"]), dict(preserve=self.title)):
            with self.assertRaises(ValueError):
                self.search(**options)


class RepairTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(conflicts, "repairs"))

    def test_mapping_rows_cannot_supply_assumption_pairs(self):
        trials = {"union": "union", "fusion": "!fusion"}
        diagnostic = r"assumption.*pair.*\.items\(\)"
        for row in (trials, dict(reversed(trials.items()))):
            options = dict(docs=["2014"], assumptions=[row], max_checks=1)
            for protected in ([], ["2014"]):
                with self.subTest(row=row, protected=protected):
                    with self.assertRaisesRegex(ValueError, diagnostic):
                        conflicts.repairs(**options, protected=protected)
            with self.subTest(row=row, query="fusion"):
                with self.assertRaisesRegex(ValueError, diagnostic):
                    conflicts.analyze("fusion", **options)

    def test_unordered_assumption_rows_are_rejected(self):
        for row in ({"union", "fusion"}, frozenset({"union", "fusion"})):
            for operation, args in ((conflicts.repairs, ()), (conflicts.analyze, ("fusion",))):
                with self.subTest(row=type(row), operation=operation):
                    with self.assertRaisesRegex(ValueError, r"assumption.*ordered \(name, formula\) pair"):
                        operation(*args, docs=["2014"], assumptions=[row], max_checks=4)

    def test_ordered_assumption_rows_preserve_the_formula(self):
        def inputs(pair):
            return [pair], [list(pair)], dict([pair]).items(), [iter(pair)]

        for pair, status, drop in ((("union", "fusion"), "both", ["2014"]),
                                   (("fusion", "union"), "opposed", [])):
            for rows, fresh in zip(inputs(pair), inputs(pair)):
                with self.subTest(pair=pair, rows=rows):
                    query = conflicts.analyze("fusion", docs=["2014"], assumptions=rows, max_checks=4)
                    repair = conflicts.repairs(docs=["2014"], assumptions=fresh, max_checks=1)
                    self.assertEqual(query["assumptions"], dict([pair]))
                    self.assertEqual(repair["assumptions"], dict([pair]))
                    self.assertEqual(query["full_status"], status)
                    self.assertEqual([r["drop"] for r in repair["repairs"]], [drop])

    def test_mapping_rejection_is_silent_and_preserves_input(self):
        items = [("union", "union"), ("fusion", "!fusion")]
        class NoUnpacking(UserDict):
            def __iter__(self):
                raise AssertionError("unpacked mapping before checking its type")

        for mapping in (dict, NoUnpacking):
            for order in (items, items[::-1]):
                for operation, args, limit in ((conflicts.repairs, (), 1),
                                               (conflicts.analyze, ("fusion",), 4)):
                    with self.subTest(mapping=mapping, order=order, operation=operation):
                        row = mapping(order)
                        stdout, stderr = StringIO(), StringIO()
                        with redirect_stdout(stdout), redirect_stderr(stderr):
                            with self.assertRaisesRegex(ValueError, r"\(name, formula\) pair"):
                                operation(*args, docs=["2014"], assumptions=[row], max_checks=limit)
                        self.assertEqual((stdout.getvalue(), stderr.getvalue()), ("", ""))
                        self.assertEqual(list((row if mapping is dict else row.data).items()), order)

    def test_cairo_assumption_pairs_preserve_signs(self):
        trials = {"union": "union", "fusion": "!fusion"}
        clean = conflicts.repairs(docs=["2014"], assumptions=list(trials.items()), max_checks=1)
        self.assertEqual(clean["assumptions"], trials)
        self.assertEqual(clean["baseline"], [])
        self.assertEqual(clean["repairs"], [{"drop": [], "keep": ["2014"]}])
        self.assertEqual(clean["checked"], 0)
        pairs = (iter(pair) for pair in trials.items())
        query = conflicts.analyze("fusion", docs=["2014"], assumptions=pairs, max_checks=8)
        self.assertEqual(query["assumptions"], trials)
        self.assertEqual(query["full_status"], "opposed")

        clash = conflicts.repairs(docs=["2014"], assumptions=[("union", "fusion")], max_checks=1)
        self.assertEqual(clash["baseline"], ["fusion"])
        self.assertEqual(clash["repairs"], [{"drop": ["2014"], "keep": []}])
        self.assertEqual(clash["checked"], 1)

    def test_explain_independent_natural_will_restorations(self):
        self.assertIn("explain", signature(conflicts.repairs).parameters)
        one = "count(naturalwills,one)"
        counts = [one, "count(naturalwills,two)"]
        options = dict(docs=["681", "2014"], assumptions=[("One", one)], max_checks=3)
        with patch.object(conflicts, "close", wraps=close) as closure:
            default = conflicts.repairs(**options)
            self.assertEqual(closure.call_count, 5)
            closure.reset_mock()
            report = conflicts.repairs(**options, explain=True)
            self.assertEqual(closure.call_count, 7)
        self.assertEqual(report["repairs"], [
            {"drop": ["2014", "681"], "keep": [],
             "restored": {"2014": counts, "681": counts}}])
        self.assertEqual(report["checked"], 3)
        self.assertFalse(report["truncated"])
        args = ["--repairs", "--explain", "--doc", "681", "--doc", "2014",
                "--assume", "One=" + one, "--max-checks", "3"]
        output = StringIO()
        with redirect_stdout(output):
            conflicts.main(args + ["--json"])
        self.assertEqual(json.loads(output.getvalue()), report)
        report["repairs"][0].pop("restored")
        self.assertEqual(report, default)

    def test_explain_partial_repair_with_distinct_clashes(self):
        self.assertIn("explain", signature(conflicts.repairs).parameters)
        one = "count(naturalwills,one)"
        report = conflicts.repairs(docs=["325", "381", "681", "Arius"], protected=["325"],
                                   assumptions=[("One", one)], max_checks=6, explain=True)
        self.assertTrue(report["truncated"])
        self.assertEqual(report["checked"], 6)
        row, = report["repairs"]
        self.assertEqual(row["keep"], ["325", "381"])
        self.assertEqual(row["drop"], ["681", "Arius"])
        expected = {key: sorted(clashes(build_graph(row["keep"] + [key], {one: "One"})))
                    for key in row["drop"]}
        self.assertEqual(row["restored"], expected)
        self.assertEqual(expected["Arius"], ["priorabsence(word)"])
        self.assertEqual(expected["681"], [one, "count(naturalwills,two)"])
        output = StringIO()
        with redirect_stdout(output):
            conflicts.main(["--repairs", "--explain", "--doc", "325", "--doc", "Arius",
                            "--protect", "325", "--max-checks", "1"])
        self.assertIn("Restore Arius alone → BOTH: priorabsence(word)", output.getvalue())

    def test_protection_and_cutoff(self):
        docs = ["Arius", "381", "325", "325"]
        def run(limit, protected=()):
            return conflicts.repairs(docs=docs, protected=protected, max_checks=limit)

        first = run(1, ["325"])
        self.assertTrue(first["truncated"])
        self.assertEqual(first["repairs"], [])
        self.assertEqual(first["unavoidable"], [])
        partial = run(2, ["325"])
        self.assertTrue(partial["truncated"])
        self.assertEqual(partial["repairs"], [
            {"drop": ["Arius"], "keep": ["325", "381"]}])
        complete = run(3, ["325"])
        self.assertFalse(complete["truncated"])
        self.assertEqual(complete["checked"], 3)
        self.assertEqual(complete["repairs"], partial["repairs"])
        fixed = run(1, ["Arius", "325"])
        self.assertEqual(fixed["unavoidable"], ["priorabsence(word)"])
        self.assertFalse(fixed["truncated"])
        self.assertEqual(fixed["repairs"], [])
        clean = conflicts.repairs(docs=["325", "381"], max_checks=1)
        self.assertEqual(clean["baseline"], [])
        self.assertEqual(clean["repairs"], [{"drop": [], "keep": ["325", "381"]}])
        self.assertFalse(clean["truncated"])

    def test_all_clashes_and_different_sizes(self):
        # Synthetic duplicate attribution, only for this test.
        with patch.dict(DOCS, {"Copy": DOCS["Arius"]}):
            docs = ["Arius", "Copy", "325", "681", "2014"]
            trial = "count(naturalwills,one)"
            result = conflicts.repairs(docs=docs, assumptions=[("One", trial)], max_checks=31)
            self.assertEqual(result["baseline"], [
                trial, "count(naturalwills,two)", "priorabsence(word)"])
            self.assertEqual([r["drop"] for r in result["repairs"]],
                             [["2014", "325", "681"], ["2014", "681", "Arius", "Copy"]])
            for row in result["repairs"]:
                self.assertEqual(row["keep"], sorted(set(docs) - set(row["drop"])))
                self.assertFalse(clashes(build_graph(row["keep"], {trial: "One"})))
                for size in range(len(row["drop"])):
                    for smaller in combinations(row["drop"], size):
                        self.assertTrue(clashes(close(set(docs) - set(smaller), {trial: "One"})))

    def test_cli_and_validation(self):
        args = ["--repairs", "--doc", "325", "--doc", "Arius", "--protect", "325",
                "--max-checks", "1"]
        output = StringIO()
        with redirect_stdout(output):
            conflicts.main(args + ["--json"])
        self.assertEqual(json.loads(output.getvalue())["repairs"],
                         [{"drop": ["Arius"], "keep": ["325"]}])
        for options in (dict(protected=["381"]), dict(max_checks=True),
                        dict(assumptions=[("Bad", "mind(icon)")])):
            with self.assertRaises(ValueError):
                conflicts.repairs(**(dict(docs=["325"], max_checks=1) | options))
