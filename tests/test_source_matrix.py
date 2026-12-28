import inspect
import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import compare
from casaubon.corpus import RULES
from casaubon.registry import DOCS, ROOT, Document
from casaubon.terms import SortError


class SourceMatrixTests(unittest.TestCase):
    def test_fixed_names_under_grant_and_rule_withdrawal(self):
        fixed = compare.fixed_representatives
        self.assertIn("withdrawable_grants", inspect.signature(fixed).parameters)
        blocks = [("Cyril12", "Gregory101"), ("Leo28",)]
        grants = {k: set(DOCS[k].claims) for block in blocks for k in block}
        claim = "suffered(word,human)"
        shorter = dict(grants, Cyril12=grants["Cyril12"] - {claim})
        without_cross = RULES.keys() - {"cross"}
        readings = {"full": (grants, RULES), "short": (shorter, RULES),
                    "direct": (grants, without_cross), "joint": (shorter, without_cross)}
        cyril, gregory = ["Cyril12", "Leo28"], ["Gregory101", "Leo28"]
        for label, expected in (("full", [cyril]), ("short", [cyril]),
                                ("direct", [cyril, gregory]), ("joint", [gregory])):
            single = fixed(blocks, {label: readings[label]}, claim)
            self.assertEqual(single["selections"], expected)

        optional = {("Cyril12", claim)}
        for drop, rules, labels, expected in (
                (optional, (), ("full", "short"), [cyril]),
                ((), {"cross"}, ("full", "direct"), [cyril]),
                (optional, {"cross"}, tuple(readings), [])):
            for limit in (1, 2):
                explicit = fixed(blocks, {k: readings[k] for k in labels}, claim, max_checks=limit)
                result = fixed(blocks, {"full": readings["full"]}, claim, max_checks=limit,
                               withdrawable=rules, withdrawable_grants=drop)
                self.assertEqual(result, dict(explicit, maximal_groups={"full": [[0, 1]]}))
                self.assertEqual(result["selections"], expected)
                self.assertEqual(result["checked"], limit)
                self.assertIs(result["possible"], True if expected else None if limit == 1 else False)

        # No restoration of either absent input in the joint reading.
        joint = fixed(blocks, {"joint": readings["joint"]}, claim, withdrawable={"cross"},
                      withdrawable_grants=optional)
        self.assertEqual(joint["maximal_groups"], {"joint": [[0]]})
        self.assertEqual(joint["selections"], [gregory])
        capacity = dict(grants, Gregory101=grants["Gregory101"] - {claim})
        result = fixed(blocks, {"capacity": (capacity, RULES)}, claim,
                       withdrawable={"cross"}, withdrawable_grants=optional)
        self.assertEqual(result["selections"], [cyril])

    def test_equal_groups_can_force_different_grants(self):
        fixed = compare.fixed_representatives
        self.assertIn("withdrawable_grants", inspect.signature(fixed).parameters)
        blocks = [("a", "b"), ("c",)]
        claim, cross = "suffered(word,human)", "crucified(word,human)"
        grants = {"a": {claim}, "b": {cross}, "c": {claim, cross}}
        trial = {"both": (grants, ["cross"])}
        for pairs, expected in (((), [["a", "c"], ["b", "c"]]),
                                ([("a", claim)], [["b", "c"]]),
                                ([("b", cross)], [["a", "c"]]),
                                ([("a", claim), ("b", cross)], [])):
            result = fixed(blocks, trial, claim, withdrawable_grants=pairs)
            self.assertEqual(result["maximal_groups"], {"both": [[0, 1]]})
            self.assertEqual(result["selections"], expected)

    def test_withdrawable_denial_tracks_suppliers_in_each_block(self):
        fixed = compare.fixed_representatives
        self.assertIn("withdrawable_grants", inspect.signature(fixed).parameters)
        blocks = [("a", "b"), ("c",)]
        denial = "!soleorigin(spirit,father)"
        grants = {name: {denial} for name in "abc"}
        readings = {"trial": (grants, [])}
        # c must keep its grant for the pair to succeed. Either a or b can
        # supply the first block even when the other withdraws the denial.
        for names, expected in (("c", [["a", "c"], ["b", "c"]]),
                                ("ac", [["b", "c"]]), ("abc", [])):
            result = fixed(blocks, readings, denial,
                           withdrawable_grants={(k, denial) for k in names})
            self.assertEqual(result["selections"], expected)
            self.assertEqual(result["maximal_groups"], {"trial": [[0, 1]]})
        for invalid in (None, "ab", ["ab"], [("a",)], [("unknown", denial)], [("a", None)]):
            with self.assertRaises(ValueError):
                fixed(blocks, readings, denial, withdrawable_grants=invalid)

    def test_fixed_representatives_under_independent_withdrawal(self):
        self.assertIn("withdrawable", inspect.signature(compare.fixed_representatives).parameters)
        blocks = [("Leo28", "431"), ("Cyril12",)]
        grants = {k: DOCS[k].claims for block in blocks for k in block}
        query = "suffered(word,human)"
        disputed = {"cross", "passion"}
        fixed = RULES.keys() - disputed
        assignments = {"both": RULES, "neither": fixed,
                       "cross": fixed | {"cross"}, "passion": fixed | {"passion"}}
        readings = {k: (grants, rules) for k, rules in assignments.items()}
        leo, cyril = ["Leo28", "Cyril12"], ["431", "Cyril12"]
        endpoints = {k: readings[k] for k in ("both", "neither")}
        baseline = compare.fixed_representatives(blocks, endpoints, query)
        self.assertEqual(baseline, {
            "claim": query, "maximal_groups": {"both": [[0, 1]], "neither": [[1]]},
            "selections": [leo], "possible": True, "max_checks": 10000,
            "checked": 2, "total": 2, "truncated": False,
        })
        for name, expected in (("cross", leo), ("passion", cyril)):
            only = compare.fixed_representatives(blocks, {name: readings[name]}, query)
            self.assertEqual(only["selections"], [expected])

        # A hypothetical direct grant to Leo survives all four assignments.
        direct = dict(grants, Leo28=set(grants["Leo28"]) | {query})
        for records, limit, expected, possible in (
                (grants, 2, [], False), (grants, 1, [], None),
                (direct, 2, [leo], True), (direct, 1, [leo], True)):
            explicit = {k: (records, rules) for k, rules in assignments.items()}
            reference = compare.fixed_representatives(blocks, explicit, query, max_checks=limit)
            result = compare.fixed_representatives(
                blocks, {"both": explicit["both"]}, query,
                withdrawable=disputed, max_checks=limit)
            self.assertEqual(result["maximal_groups"], {"both": [[0, 1]]})
            self.assertEqual(result["selections"], expected)
            self.assertIs(result["possible"], possible)
            for field in ("selections", "possible", "checked", "total", "truncated", "max_checks"):
                self.assertEqual(result[field], reference[field])

    def test_withdrawal_respects_each_readings_accepted_rules(self):
        self.assertIn("withdrawable", inspect.signature(compare.fixed_representatives).parameters)
        blocks = [("Leo28", "431"), ("Cyril12",)]
        grants = {k: DOCS[k].claims for block in blocks for k in block}
        query = "suffered(word,human)"
        disputed = {"cross", "passion"}
        readings = {"one": (grants, ["cross"]), "other": (grants, ["passion"])}
        for label, expected in (("one", "Leo28"), ("other", "431")):
            result = compare.fixed_representatives(
                blocks, {label: readings[label]}, query, withdrawable=disputed)
            self.assertEqual(result["selections"], [[expected, "Cyril12"]])
        result = compare.fixed_representatives(blocks, readings, query, withdrawable=disputed)
        self.assertIs(result["possible"], False)
        for invalid in ("cross", ["missing"], None):
            with self.assertRaises(ValueError):
                compare.fixed_representatives(blocks, readings, query, withdrawable=invalid)

        # A fixed cross permits Leo even when passion can be withdrawn.
        both = {"both": (grants, disputed)}
        result = compare.fixed_representatives(blocks, both, query, withdrawable={"passion"})
        self.assertEqual(result["selections"], [["Leo28", "Cyril12"]])

    def test_fixed_representatives_across_maximal_groups(self):
        self.assertTrue(callable(getattr(compare, "fixed_representatives", None)))
        blocks = [("John1526", "Augustine5"), ("381",), ("1439",)]
        grants = {k: DOCS[k].claims for block in blocks for k in block}
        query = "proceeds(spirit,father)"
        readings = {"registered": (grants, RULES)}
        john = ["John1526", "381", "1439"]
        augustine = ["Augustine5", "381", "1439"]
        whole = compare.common_representatives(blocks, readings, query)
        self.assertEqual(whole["merged"], {"registered": False})
        self.assertEqual(whole["intersection"], [john, augustine])
        for index, name in ((1, "John1526"), (2, "Augustine5")):
            pair = compare.common_representatives([blocks[0], blocks[index]], readings, query)
            self.assertEqual(pair["intersection"], [[name, blocks[index][0]]])

        result = compare.fixed_representatives(blocks, readings, query, max_checks=2)
        self.assertEqual(result["maximal_groups"], {"registered": [[0, 1], [0, 2]]})
        self.assertEqual((result["checked"], result["total"]), (2, 2))
        self.assertFalse(result["truncated"])
        self.assertIs(result["possible"], False)
        self.assertEqual(result["selections"], [])

        reduced = {"withheld": (grants, RULES.keys() - {"jointfather"})}
        hit = compare.fixed_representatives(blocks, reduced, query, max_checks=1)
        self.assertEqual(hit["maximal_groups"], {"withheld": [[0, 1]]})
        self.assertTrue(hit["truncated"])
        self.assertIs(hit["possible"], True)
        self.assertEqual(hit["selections"], [john])
        reverse = [blocks[0][::-1], *blocks[1:]]
        for limit in (0, 1):
            miss = compare.fixed_representatives(reverse, reduced, query, max_checks=limit)
            self.assertEqual((miss["checked"], miss["total"]), (limit, 2))
            self.assertTrue(miss["truncated"])
            self.assertIsNone(miss["possible"])
            self.assertEqual(miss["selections"], [])
        complete = compare.fixed_representatives(reverse, reduced, query, max_checks=2)
        self.assertEqual(complete["selections"], [john])
        self.assertIn("jointfather", RULES)

    def test_fixed_names_allow_different_proofs_of_a_denial(self):
        self.assertTrue(callable(getattr(compare, "fixed_representatives", None)))
        denial, joint = "!soleorigin(spirit,father)", "jointorigin(spirit,father,word)"
        blocks = [("a", "b"), ("c",)]
        def trial(a):
            records = {"a": a, "b": {joint}, "c": {denial, joint}}
            return {"direct": (records, []),
                    "derived": (dict(records, c={joint}), ["jointnotsole"])}

        result = compare.fixed_representatives(blocks, trial({denial}), denial)
        self.assertIs(result["possible"], False)
        readings = trial({denial, joint})
        result = compare.fixed_representatives(blocks, readings, denial)
        self.assertEqual(result["selections"], [["a", "c"]])
        for limit in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                compare.fixed_representatives(blocks, readings, denial, max_checks=limit)

    def test_fixed_representatives_check_singletons_with_split_premises(self):
        self.assertTrue(callable(getattr(compare, "fixed_representatives", None)))
        blocks = [("a", "b"), ("c",)]
        records = {"a": {"god(word)"}, "b": {"born(word,mary,human)"}, "c": set()}
        readings = {"accepted": (records, ["title"]), "withheld": (records, [])}
        result = compare.fixed_representatives(blocks, readings, "theotokos(mary)")
        self.assertEqual(result["maximal_groups"], {"accepted": [[0]], "withheld": []})
        self.assertIs(result["possible"], False)

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-m", "casaubon.compare", *args],
                              cwd=ROOT, capture_output=True, encoding="utf-8")

    def test_signed_rows_and_repeated_selectors(self):
        self.assertTrue(hasattr(compare, "matrix"))
        docs = ["Arius", "325", "381", "Arius"]
        p = "priorabsence(word)"
        claims = ["!" + p, p, "!priorabsence( word )"]
        result = compare.matrix(docs, claims)
        negative = {"claim": "!" + p, "statuses": ["opposed", "supported", "open", "opposed"],
                    "pooled": "both"}
        positive = {"claim": p, "statuses": ["supported", "opposed", "open", "supported"],
                    "pooled": "both"}
        self.assertEqual(result, {"documents": docs, "rows": [negative, positive, negative]})
        args = ["--matrix", *docs, "--claim", claims[0], "--claim", p, "--claim", claims[2]]
        report = self.cli(*args)
        self.assertEqual(report.returncode, 0, report.stderr)
        self.assertEqual([line.split() for line in report.stdout.splitlines()], [
            ["Claim", *docs, "POOLED"],
            ["!" + p, "OPPOSED", "SUPPORTED", "OPEN", "OPPOSED", "BOTH"],
            [p, "SUPPORTED", "OPPOSED", "OPEN", "SUPPORTED", "BOTH"],
            ["!" + p, "OPPOSED", "SUPPORTED", "OPEN", "OPPOSED", "BOTH"],
        ])
        payload = self.cli("--json", *args)
        self.assertEqual(payload.returncode, 0, payload.stderr)
        self.assertEqual(json.loads(payload.stdout), result)

    def test_shared_support_and_distributed_premises(self):
        self.assertTrue(hasattr(compare, "matrix"))
        shared = compare.matrix(["Quicumque", "Augustine5"], ["proceeds(spirit,word)"])
        self.assertEqual(shared["rows"][0]["statuses"], ["supported", "supported"])
        # Hypothetical grants from the case 10 supposition, split across three columns.
        grants = ["born(child,mary,human)", "god(word)", "sameperson(child,word)"]
        trials = {key: Document("Trial", "", {p: "supposition"}, "10-premises")
                  for key, p in zip(("A", "B", "C"), grants)}
        with patch.dict(DOCS, trials):
            result = compare.matrix(["A", "B", "C"], ["theotokos(mary)"])
            self.assertEqual(result["rows"], [{"claim": "theotokos(mary)",
                                                "statuses": ["open"] * 3, "pooled": "supported"}])
            self.assertEqual(compare.matrix(["A", "B"], ["theotokos(mary)"])["rows"][0]["pooled"],
                             "open")

    def test_matrix_phrase_needs_an_explicit_formula(self):
        with self.assertRaises(SortError) as failure:
            compare.matrix(["681"], ["union", "one will"])
        error = failure.exception
        self.assertEqual((error.code, error.value), ("syntax", "one will"))
        report = self.cli("--matrix", "681", "--claim", "union", "--claim", "one will")
        self.assertEqual(report.returncode, 2)
        self.assertEqual(report.stdout, "")
        self.assertNotIn("Traceback", report.stderr)
        for message in (str(error), report.stderr):
            with self.subTest(message=message):
                self.assertIn("matrix claim 2", message.lower())
                self.assertIn("explicit signed formula", message.lower())
                self.assertNotIn("registered phrase", message.lower())

    def test_matrix_term_diagnostic_stays_on_one_line(self):
        claim = "god(a\nb)"
        with self.assertRaises(SortError) as failure:
            compare.matrix(["681"], [claim])
        error = failure.exception
        self.assertEqual((error.code, error.head, error.position, error.expected,
                          error.actual, error.value),
                         ("unknown_term", "god", 1, "Person", None, "a\nb"))
        self.assertIn("a\nb", str(error))
        self.assertEqual(error.diagnostic().splitlines(), [error.diagnostic()])
        self.assertIn(r"god argument 1 needs Person, got a\nb", error.diagnostic())
        for flags in ((), ("--json",)):
            with self.subTest(flags=flags):
                report = self.cli("--matrix", "681", "--claim", claim, *flags)
                self.assertEqual(report.returncode, 2)
                self.assertEqual(report.stdout, "")
                self.assertNotIn("Traceback", report.stderr)
                detail = report.stderr.split("error: ", 1)[-1].splitlines()
                self.assertEqual(detail, [error.diagnostic()])
                self.assertIn("matrix claim 1", detail[0].lower())
                self.assertIn(r"god argument 1 needs Person, got a\nb", detail[0])

    def test_single_claim_recovery_keeps_the_council_fixed(self):
        with self.assertRaisesRegex(ValueError, "Unknown document 'missing'"):
            compare.matrix(["681", "missing"], ["one will"])
        with self.assertRaises(ValueError) as failure:
            compare.matrix(["681"], ["one will"])
        message = str(failure.exception)
        personal = "count(personalwills,one)"
        expected = {"documents": ["681"], "rows": [
            {"claim": personal, "statuses": ["open"], "pooled": "open"},
        ]}
        self.assertEqual(compare.matrix(["681"], [personal]), expected)
        for flags in ((), ("--json",)):
            with self.subTest(flags=flags):
                bad = self.cli("--matrix", "681", "missing", "--claim", "one will", *flags)
                self.assertEqual((bad.returncode, bad.stdout), (2, ""))
                self.assertIn("Unknown document 'missing'", bad.stderr)
                self.assertNotIn("Matrix claim", bad.stderr)

                phrase = self.cli("--matrix", "681", "--claim", "one will", *flags)
                self.assertEqual((phrase.returncode, phrase.stdout), (2, ""))
                self.assertEqual(phrase.stderr.split("error: ", 1)[-1].splitlines(), [message])
                self.assertIn("Matrix claim 1 requires an explicit signed formula", message)
                self.assertNotIn("registered phrase", message.lower())

                recovered = self.cli("--matrix", "681", "--claim", personal, *flags)
                self.assertEqual((recovered.returncode, recovered.stderr), (0, ""))
                if flags:
                    self.assertEqual(json.loads(recovered.stdout), expected)
                else:
                    self.assertEqual([line.split() for line in recovered.stdout.splitlines()],
                                     [["Claim", "681", "POOLED"], [personal, "OPEN", "OPEN"]])
                self.assertIn("typed arguments", message)
                self.assertIn("optional leading '!'", message)

    def test_matrix_document_error_precedes_claim_and_recovery(self):
        with self.assertRaisesRegex(ValueError, "Unknown document 'missing'"):
            compare.matrix(["681", "missing"], ["union", "one will"])
        report = self.cli("--matrix", "681", "missing", "--claim", "union",
                          "--claim", "one will", "--json")
        self.assertEqual(report.returncode, 2)
        self.assertEqual(report.stdout, "")
        self.assertIn("Unknown document 'missing'", report.stderr)
        self.assertNotIn("matrix claim", report.stderr.lower())
        self.assertNotIn("Traceback", report.stderr)

        natural, personal = "count(naturalwills,one)", "count(personalwills,one)"
        expected = {"documents": ["681", "2014"], "rows": [
            {"claim": natural, "statuses": ["opposed", "opposed"], "pooled": "opposed"},
            {"claim": personal, "statuses": ["open", "supported"], "pooled": "supported"},
        ]}
        self.assertEqual(compare.matrix(["681", "2014"], [natural, personal]), expected)
        report = self.cli("--matrix", "681", "2014", "--claim", natural,
                          "--claim", personal, "--json")
        self.assertEqual(report.returncode, 0, report.stderr)
        self.assertEqual(report.stderr, "")
        self.assertEqual(json.loads(report.stdout), expected)

    def test_invalid_selection_has_no_partial_output(self):
        self.assertTrue(hasattr(compare, "matrix"))
        for docs, claims in [([], ["union"]), (["325"], []), (["missing"], ["union"]),
                             (["325"], ["union", "god(icon)"]), (["325"], ["one will"])]:
            with self.subTest(docs=docs, claims=claims), self.assertRaises(ValueError):
                compare.matrix(docs, claims)
        for args in [("--matrix", "325"), ("325", "Arius", "--claim", "union"),
                     ("--matrix", "325", "--claim", "union", "--claim", "god(icon)")]:
            report = self.cli(*args)
            self.assertEqual(report.returncode, 2)
            self.assertEqual(report.stdout, "")
            self.assertNotIn("Traceback", report.stderr)
