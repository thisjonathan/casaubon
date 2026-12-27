"""Compare occurrences in complete trees, independently of graph numbering."""
import inspect
import json
from itertools import product
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import provenance, theory
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.dialogue import status
from casaubon.registry import ROOT
from tests.test_sources import invoke


TITLE = "theotokos(mary)"
HUMAN = "suffered(word,human)"
DIVINE = "suffered(word,divine)"
BOOKS = ("Cyril12", "Leo28", "431")
XII = ("Cyril12", "Twelve Anathemas, 12")
LEO = ("Leo28", "Letter 28 to Flavian, V, opening paragraph")
IDENTITY = ("431", "Cyril II, union and birth")
SUFFERING = ("431", "Cyril II, suffering")
OPTIONAL = ("cross", "passion")
DIRECT = ("Cyril12", HUMAN)
CYRIL_CROSS = ("Cyril12", "crucified(word,human)")
LEO_CROSS = ("Leo28", "crucified(word,human)")
CLI = ("-B", "-m", "casaubon.provenance")


class PathwayTests(unittest.TestCase):
    def check_requirement_unit(self):
        parameters = inspect.signature(provenance.minimal_requirements).parameters
        self.assertIn("unit", parameters)
        self.assertEqual(parameters["unit"].kind, inspect.Parameter.KEYWORD_ONLY)
        self.assertEqual(parameters["unit"].default, "passage")

    def test_grant_requirements_project_to_minimal_passages(self):
        self.check_requirement_unit()
        report = provenance.explore(HUMAN, ("Cyril12", "Leo28"))
        requirements = provenance.minimal_requirements
        grants = requirements(report, rules=("cross",), unit="grant")
        self.assertEqual(grants["families"], {HUMAN: (
            ((DIRECT,), ()),
            ((CYRIL_CROSS,), ("cross",)),
            ((LEO_CROSS,), ("cross",)),
        ), "!" + HUMAN: ()})
        default = requirements(report, rules=("cross",))
        self.assertEqual(default, requirements(report, rules=("cross",), unit="passage"))
        self.assertEqual(default, dict(truncated=False, checked=6, families={
            HUMAN: (((XII,), ()), ((LEO,), ("cross",))), "!" + HUMAN: ()}))
        for sign, routes in grants["families"].items():
            projected = theory.minimal(
                {(doc, DOCS[doc].claims[claim]) for doc, claim in leaves} | set(labels)
                for leaves, labels in routes)
            self.assertEqual(projected, {frozenset((*p, *r))
                                         for p, r in default["families"][sign]})

    def test_grant_assignments_match_signed_closure_and_counts(self):
        self.check_requirement_unit()
        report = provenance.explore(HUMAN, ("Cyril12", "Leo28"), limit=1)
        families = provenance.minimal_requirements(
            report, unit="grant", rules=("cross",))["families"]
        grants = (DIRECT, CYRIL_CROSS, LEO_CROSS)
        for bits in product((False, True), repeat=len(grants) + 1):
            kept = {g for g, enabled in zip(grants, bits[:-1]) if enabled}
            cross = bits[-1]
            rules = {k: v for k, v in RULES.items() if cross or k != "cross"}
            known = theory.closure({claim for _, claim in kept}, rules)
            counts = provenance.surviving_proof_counts(
                report, grants=set(grants) - kept, rules=() if cross else ("cross",))
            for sign, routes in families.items():
                with self.subTest(bits=bits, sign=sign):
                    holds = any(kept.issuperset(g) and set(r).issubset(rules)
                                for g, r in routes)
                    self.assertEqual(holds, sign in known)
                    self.assertEqual(holds, counts[sign] > 0)
                    if kept == {CYRIL_CROSS} and sign == HUMAN:
                        self.assertEqual(holds, cross)
                        self.assertEqual(counts[sign], int(cross))

    def test_grant_limits_and_signed_local_requirements(self):
        self.check_requirement_unit()
        requirements = provenance.minimal_requirements
        docs = ("Cyril12", "Leo28")
        report = provenance.explore(HUMAN, docs, limit=1)
        self.assertTrue(report["signs"][HUMAN]["truncated"])
        options = dict(unit="grant", rules=("cross",))
        full = requirements(provenance.explore(HUMAN, docs), **options)
        self.assertEqual(requirements(report, max_checks=6, **options), full)
        self.assertEqual(requirements(report, max_checks=5, **options),
                         dict(truncated=True, checked=4, families=None))
        local = provenance.explore(DIVINE, ("431",), {DIVINE: "431"})
        self.assertEqual(requirements(local, **options)["families"], {
            DIVINE: (((), ()),), "!" + DIVINE: (((("431", "!" + DIVINE),), ()),)})
        for unit in ("document", None, []):
            with self.assertRaises(ValueError):
                requirements(report, unit=unit)

    def test_minimal_passages_preserve_all_four_proofs(self):
        self.assertTrue(hasattr(provenance, "minimal_requirements"))
        full = provenance.explore(HUMAN, BOOKS)
        small = provenance.explore(HUMAN, reversed(BOOKS), limit=1)
        self.assertTrue(small["signs"][HUMAN]["truncated"])
        before = json.dumps([full, small])
        expected = {HUMAN: (
            ((XII,), ()),
            ((LEO,), ("cross",)),
            ((SUFFERING, IDENTITY), ("passion",)),
        ), "!" + HUMAN: ()}
        with patch.object(provenance, "_trees", side_effect=AssertionError("expanded")), \
                patch.object(provenance, "build_graph", side_effect=AssertionError("rebuilt")):
            for report in (full, small):
                result = provenance.minimal_requirements(report, rules=OPTIONAL)
                self.assertFalse(result["truncated"])
                self.assertEqual(result["families"], expected)
                self.assertEqual(provenance.proof_counts(report), {HUMAN: 4, "!" + HUMAN: 0})
        self.assertEqual(json.dumps([full, small]), before)
        self.assertEqual(len(full["signs"][HUMAN]["proofs"]), 4)

    def test_passage_and_rule_assignments_match_signed_closure(self):
        self.assertTrue(hasattr(provenance, "minimal_requirements"))
        reports = [provenance.explore(q, BOOKS, limit=1) for q in (HUMAN, DIVINE)]
        families = [provenance.minimal_requirements(r, rules=OPTIONAL)["families"]
                    for r in reports]
        self.assertEqual(families[1], {DIVINE: (), "!" + DIVINE: (((SUFFERING,), ()),)})
        selectors = (XII, LEO, IDENTITY, SUFFERING, *OPTIONAL)
        totals = {sign: 0 for family in families for sign in family}
        for bits in product((False, True), repeat=len(selectors)):
            kept = {key for key, enabled in zip(selectors, bits) if enabled}
            dropped = set(selectors) - kept
            grants, withdrawn = set(), set()
            for book in BOOKS:
                for claim, locator in DOCS[book].claims.items():
                    if (book, locator) in dropped:
                        withdrawn.add((book, claim))
                    else:
                        grants.add(claim)
            known = theory.closure(grants, {k: v for k, v in RULES.items() if k not in dropped})
            for report, family in zip(reports, families):
                counts = provenance.surviving_proof_counts(
                    report, grants=withdrawn, rules=dropped.intersection(OPTIONAL))
                for sign, routes in family.items():
                    with self.subTest(bits=bits, sign=sign):
                        holds = any(kept.issuperset(p) and kept.issuperset(r) for p, r in routes)
                        self.assertEqual(holds, sign in known)
                        self.assertEqual(holds, counts[sign] > 0)
                        totals[sign] += holds
        self.assertEqual(totals, {HUMAN: 43, "!" + HUMAN: 0, DIVINE: 0, "!" + DIVINE: 32})

    def test_fixed_requirements_and_budget(self):
        self.assertTrue(hasattr(provenance, "minimal_requirements"))
        requirements = provenance.minimal_requirements
        local = provenance.explore("!" + HUMAN, BOOKS, {HUMAN: "Leo28"})
        self.assertEqual(requirements(local, rules=OPTIONAL)["families"],
                         {"!" + HUMAN: (), HUMAN: (((), ()),)})
        report = provenance.explore(HUMAN, ("Leo28",))
        exact = requirements(report)
        self.assertEqual(exact["families"][HUMAN], (((LEO,), ()),))
        budget = exact["checked"]
        self.assertEqual(requirements(report, max_checks=budget), exact)
        self.assertEqual(requirements(report, max_checks=budget - 1),
                         dict(truncated=True, checked=budget - 1, families=None))
        # Both cross witnesses must fit before starting the final product.
        pool = provenance.explore(HUMAN, BOOKS, limit=1)
        self.assertEqual(requirements(pool, rules=OPTIONAL, max_checks=10),
                         dict(truncated=True, checked=9, families=None))
        # Three grants at one locator and two permissions along one route.
        title = requirements(provenance.explore(TITLE, ("431",)), rules=("title", "birth"))
        self.assertEqual(title["families"][TITLE], (((IDENTITY,), ("birth", "title")),))
        for invalid in (dict(max_checks=-1), dict(max_checks=True), dict(rules="cross"),
                        dict(rules=[1])):
            with self.assertRaises(ValueError):
                requirements(report, **invalid)

    def check_survivors(self, query, docs, cases):
        full = provenance.explore(query, docs)
        small = provenance.explore(query, docs, limit=1)
        self.assertTrue(small["signs"][query]["truncated"])
        self.assertFalse(any(side["truncated"] for side in full["signs"].values()))
        before = json.dumps([full, small])

        def survives(node):
            claim = node["claim"]
            step = full["graph"][claim][node["choice"]]
            if "document" in step:
                return (step["document"], claim) not in grants
            return step["rule"] not in rules and all(map(survives, node["premises"]))

        for grants, rules, count in cases:
            with self.subTest(grants=grants, rules=rules):
                expected = {sign: sum(map(survives, side["proofs"]))
                            for sign, side in full["signs"].items()}
                self.assertEqual(expected, {query: count, "!" + query: 0})
                for report in (full, small):
                    with patch.object(provenance, "_trees", side_effect=AssertionError("expanded")):
                        actual = provenance.surviving_proof_counts(
                            report, grants=grants, rules=rules)
                    self.assertEqual(actual, expected)
                    self.assertEqual(status({p for p, n in actual.items() if n}, query),
                                     "supported" if count else "open")
        self.assertEqual(json.dumps([full, small]), before)

    def test_overlapping_title_withdrawals(self):
        self.assertTrue(hasattr(provenance, "surviving_proof_counts"))
        divinity = {("1994", "god(word)")}
        self.check_survivors(TITLE, ("431", "1994"), [
            ((), (), 5), (divinity, (), 3), ((), {"birth"}, 3),
            (divinity, {"birth"}, 2), ({("431", "sameperson(child,word)")}, (), 3),
        ])

    def test_vincent_withdrawal_preserves_union_and_council_denial(self):
        self.assertTrue(hasattr(provenance, "surviving_proof_counts"))
        self.check_survivors("united", ("Vincent14", "553"), [
            ((), (), 4), ({("Vincent14", "!fusion")}, (), 2),
            ((), {"united"}, 0), ({("553", "!divided")}, (), 0),
        ])

    def test_withdrawals_keep_local_grants_and_count_both_signs(self):
        self.assertTrue(hasattr(provenance, "surviving_proof_counts"))
        p = "priorabsence(word)"
        report = provenance.explore("!" + p, ("325", "Arius"), {p: "Arius"}, limit=1)
        count = provenance.surviving_proof_counts
        self.assertEqual(count(report), provenance.proof_counts(report))
        self.assertEqual(count(report, grants={("Arius", p)}), {"!" + p: 1, p: 1})
        self.assertEqual(count(report, grants={("325", "!" + p)}), {"!" + p: 0, p: 2})
        self.assertEqual(count(report, grants={("325", p)}, rules={"birth"}),
                         provenance.proof_counts(report))
        for invalid in ({"rules": "birth"}, {"grants": ("325", p)}, {"rules": [1]}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                count(report, **invalid)

    def test_invalid_sign_precedes_indices_and_preserves_report(self):
        report = provenance.explore(HUMAN, ("Cyril12",), limit=2)
        self.assertEqual(len(report["signs"][HUMAN]["proofs"]), 2)
        before = json.dumps(report)
        for sign, right in [([], 1), ([], 0), ([HUMAN], 1), ([HUMAN], 0),
                            ({}, 1), ({}, 0)]:
            with self.subTest(sign=sign, right=right):
                with self.assertRaises((ValueError, TypeError)) as caught:
                    provenance.compare_proofs(report, sign, 0, right)
                self.assertIsInstance(caught.exception, ValueError)
                self.assertEqual(str(caught.exception), "Select the query or its signed opposite.")
                self.assertEqual(json.dumps(report), before)
                pair = provenance.compare_proofs(report, HUMAN, 0, 1)
                self.assertEqual((pair["sign"], pair["left"], pair["right"]), (HUMAN, 0, 1))
                self.assertEqual(pair["rows"][0]["relation"], "first difference")
                self.assertEqual(json.dumps(report), before)

    def test_unknown_source_recovery_before_duplicate_indices(self):
        def rejected(*args):
            result = subprocess.run([sys.executable, *CLI, *args], cwd=ROOT,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)
            return result.stderr

        duplicate = (HUMAN, "--compare", "1", "1")
        for args in [("Leo82", "union"), ("Cyril12", "Leo82", *duplicate)]:
            with self.subTest(args=args):
                error = rejected(*args)
                self.assertIn("Unknown source Leo82", error)
                self.assertIn("python3.12 -B dialogue.py --sources", error)
                self.assertNotIn("distinct", error)
        inventory = invoke("-B", "dialogue.py", "--sources")
        self.assertRegex(inventory, r"(?m)^Leo28\s")
        self.assertIn("two distinct", rejected("Cyril12", "Leo28", *duplicate))
        output = invoke(*CLI, "Cyril12", "Leo28", HUMAN, "--compare", "1", "2")
        row = next(line for line in output.splitlines() if "first difference" in line)
        self.assertIn("crucified(word,human)", row)
        self.assertLess(row.index("Cyril12"), row.index("Leo28"))

    def test_newline_origin_keeps_both_choices_on_one_row(self):
        report = provenance.explore("union", ("431",), {"union": "\n"})
        report["comparison"] = provenance.compare_proofs(report, "union", 0, 1)
        lines = provenance.format_text(report).splitlines()
        header = next(i for i, line in enumerate(lines) if line.startswith("Path |"))
        rows = lines[header + 1:]
        self.assertEqual(len(rows), 1)
        self.assertEqual([cell.strip() for cell in rows[0].split("|")], [
            "root", "union", "[0] 431 · Cyril II, union and birth",
            r"[1] local · \n", "first difference"])

    def test_local_origin_line_breaks_are_escaped_only_in_text(self):
        for origin, shown in [
            ("a\nb", r"a\nb"), ("a\rb", r"a\rb"), ("a\r\nb", r"a\r\nb"),
            ("a\x85b", r"a\x85b"), ("a\u2028b", r"a\u2028b"), ("a\u2029b", r"a\u2029b"),
            ("\v\f\x1c\x1d\x1e", r"\x0b\x0c\x1c\x1d\x1e"),
            (r"Cyril’s note · α\n", r"Cyril’s note · α\n"),
        ]:
            with self.subTest(origin=origin):
                report = provenance.explore("union", ("431",), {"union": origin})
                report["comparison"] = provenance.compare_proofs(report, "union", 0, 1)
                lines = provenance.format_text(report).splitlines()
                self.assertIn(f"  [1] local · {shown}", lines)
                self.assertIn(f"| [1] local · {shown} | first difference", lines[-1])
                self.assertEqual(report["graph"]["union"][1]["local"], origin)
                decoded = json.loads(json.dumps(report, ensure_ascii=False))
                self.assertEqual(decoded["graph"]["union"][1]["local"], origin)

    def test_shared_birth_and_distinct_witnesses(self):
        self.assertTrue(hasattr(provenance, "compare_proofs"))
        report = provenance.explore(TITLE, ("431", "1994"))
        before = json.dumps(report)
        pair = provenance.compare_proofs(report, TITLE, 3, 4)
        self.assertEqual(json.dumps(report), before)
        self.assertEqual([(r["path"], r["relation"]) for r in pair["rows"]], [
            ([], "same rule"), ([0], "common"), ([0, 0], "common"),
            ([0, 1], "common"), ([1], "first difference")])
        last = pair["rows"][-1]
        self.assertEqual(last["claim"], "god(word)")
        self.assertEqual([report["graph"]["god(word)"][last[k]]["document"]
                          for k in ("left", "right")], ["431", "1994"])
        other = provenance.compare_proofs(report, TITLE, 1, 4)
        self.assertEqual([r["path"] for r in other["rows"]
                          if r["relation"] == "first difference"], [[0], [1]])

    def test_same_rule_different_sources_and_different_rules(self):
        self.assertTrue(hasattr(provenance, "compare_proofs"))
        args = (*CLI, *BOOKS, HUMAN, "--compare", "2", "3")
        output = invoke(*args)
        row = next(line for line in output.splitlines() if "first difference" in line)
        self.assertIn("crucified(word,human)", row)
        self.assertLess(row.index("Cyril12"), row.index("Leo28"))
        data = json.loads(invoke(*args, "--json"))
        pair = data.pop("comparison")
        self.assertEqual(data, provenance.explore(HUMAN, BOOKS))
        self.assertEqual(pair, provenance.compare_proofs(data, HUMAN, 2, 3))
        split = provenance.compare_proofs(data, HUMAN, 1, 2)["rows"]
        self.assertEqual([r["relation"] for r in split],
                         ["first difference", "left only", "left only", "right only"])
        self.assertEqual((split[0]["left"], split[0]["right"]), (1, 2))

    def test_reused_premises_after_a_rule_split(self):
        self.assertTrue(hasattr(provenance, "compare_proofs"))
        # Hypothetical second rule with the same grounds in reverse order.
        trial = Rule(("god(word)", "born(word,mary,human)"), TITLE, "Trial only")
        with patch.dict(provenance.RULES, trial=trial):
            report = provenance.explore(TITLE, ("431",), limit=2)
        pair = provenance.compare_proofs(report, TITLE, 0, 1)
        self.assertFalse(pair["truncated"])
        root, *children = pair["rows"]
        self.assertEqual(root["relation"], "first difference")
        self.assertEqual([r["relation"] for r in children], ["shared elsewhere"] * 8)
        self.assertEqual([(r["path"], r["left"], r["right"]) for r in children
                          if r["claim"] == "god(word)"], [([1], 0, None), ([0], None, 0)])

    def test_signed_selection_and_capped_indices(self):
        self.assertTrue(hasattr(provenance, "compare_proofs"))
        query = "suffered(word,divine)"
        denial = "!" + query
        docs = ("431", "Nestorius")
        report = provenance.explore(query, docs, {denial: "trial"}, limit=2)
        pair = provenance.compare_proofs(report, denial, 1, 0)
        self.assertTrue(pair["truncated"])
        self.assertEqual(pair["rows"][0]["left"], 1)
        text = invoke(*CLI, *docs, denial, "--local", denial, "--limit", "2",
                      "--compare", "1", "0")
        self.assertIn(f"Comparing {denial} · TRUNCATED", text)
        full = provenance.explore(query, docs, {denial: "trial"}, limit=3)
        local = provenance.compare_proofs(full, denial, 0, 2)
        self.assertFalse(local["truncated"])
        self.assertEqual(full["graph"][denial][local["rows"][0]["right"]], {"local": "trial"})
        for sign, index in [(query, 1), (HUMAN, 1), (denial, -1), (denial, True),
                            (denial, 1.0), (denial, 0)]:
            with self.assertRaises(ValueError):
                provenance.compare_proofs(report, sign, 0, index)
        error = invoke(*CLI, *docs, denial, "--limit", "1", "--compare", "0", "1",
                       ok=False)
        self.assertIn("TRUNCATED", error)
        self.assertIn("--limit", error)
        self.assertNotIn("Traceback", error)
