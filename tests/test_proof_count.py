from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
import unittest
from unittest.mock import patch

from casaubon import provenance
from casaubon.corpus import Rule
from casaubon.rulecheck import validate_rules


class CappedProofTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(provenance, "capped_proof_counts"))
        self.count = provenance.capped_proof_counts

    def check_counts(self, query, docs, local=None):
        report = provenance.explore(query, docs, local)
        totals = {}
        for sign, side in report["signs"].items():
            self.assertFalse(side["truncated"])
            totals[sign] = len(side["proofs"])
        self.assertEqual(provenance.proof_counts(report), totals)
        with patch.object(provenance, "_trees", side_effect=AssertionError("expanded")):
            for cap in range(1, max(totals.values()) + 2):
                expected = {p: dict(count=min(n, cap), truncated=n > cap)
                            for p, n in totals.items()}
                self.assertEqual(self.count(query, docs, local, cap=cap), expected)
        return totals

    def test_exhaustive_small_examples(self):
        title = "theotokos(mary)"
        self.assertEqual(self.check_counts(title, ("431", "1994")),
                         {title: 5, "!" + title: 0})
        prior = "priorabsence(word)"
        self.assertEqual(self.check_counts("!" + prior, ("325", "Arius", "325"),
                                           {prior: "hypothetical"}),
                         {"!" + prior: 1, prior: 2})
        self.assertEqual(self.check_counts("fusion", ()), {"fusion": 0, "!fusion": 0})

    def test_shared_grant_choices_are_independent(self):
        trial = Rule(("!count(naturalwills,one)", "!count(naturalwills,three)"),
                     "fusion", "Hypothetical diamond")
        with patch.dict(provenance.RULES, trial=trial):
            validate_rules(provenance.RULES)
            # Both branches use the same two witnesses for two natural wills.
            self.assertEqual(self.check_counts("fusion", ("681", "2014")),
                             {"fusion": 4, "!fusion": 1})

    def test_cap_requires_positive_integer(self):
        for cap in (0, -1, True, 1.5, None):
            with self.subTest(cap=cap), self.assertRaises(ValueError):
                self.count("fusion", cap=cap)


class CountCliTests(unittest.TestCase):
    def setUp(self):
        help_text = StringIO()
        with redirect_stdout(help_text), self.assertRaises(SystemExit) as result:
            provenance.main(["--help"])
        self.assertEqual(result.exception.code, 0)
        self.assertIn("--count-cap", help_text.getvalue())

    def run_cli(self, *args):
        output = StringIO()
        with redirect_stdout(output):
            provenance.main(list(args))
        return output.getvalue()

    @patch.object(provenance, "_trees", side_effect=AssertionError("expanded"))
    def test_count_only(self, trees):
        title = "theotokos(mary)"
        zero = {"count": 0, "truncated": False}
        for cap, overflow in ((4, True), (5, False)):
            args = ("431", "1994", title, "--count-cap", str(cap))
            marker = " · TRUNCATED" if overflow else ""
            self.assertEqual(self.run_cli(*args),
                             f"{title} · {cap}{marker}\n!{title} · 0\n")
            raw = self.run_cli(*args, "--json")
            self.assertEqual(raw, self.run_cli(*args, "--json"))
            self.assertEqual(json.loads(raw), {
                title: {"count": cap, "truncated": overflow}, "!" + title: zero})
        empty = ("none", "fusion", "--count-cap", "1")
        self.assertEqual(self.run_cli(*empty), "fusion · 0\n!fusion · 0\n")
        self.assertEqual(json.loads(self.run_cli(*empty, "--json")),
                         {"fusion": zero, "!fusion": zero})
        self.assertEqual(self.run_cli("none", "!fusion", "--local", "fusion",
                                      "--count-cap", "1"), "!fusion · 0\nfusion · 1\n")
        denial = self.run_cli("431", "Nestorius", "suffered(word,divine)",
                              "--count-cap", "1", "--json")
        self.assertEqual(json.loads(denial), {
            "suffered(word,divine)": zero,
            "!suffered(word,divine)": {"count": 1, "truncated": True}})
        trees.assert_not_called()

    def test_invalid_count_options(self):
        for options in (("0",), ("-1",), ("1.5",), ("4", "--limit", "10"),
                        ("4", "--compare", "0", "1")):
            with self.subTest(options=options), redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as result:
                    self.run_cli("431", "1994", "theotokos(mary)", "--count-cap", *options)
                self.assertEqual(result.exception.code, 2)

    def test_tree_modes_unchanged(self):
        title = "theotokos(mary)"
        report = provenance.explore(title, ("431", "1994"), limit=5)
        args = ("431", "1994", title, "--limit", "5")
        for options in ((), ("--compare", "3", "4"), ("--co", "3", "4")):
            if options:
                report["comparison"] = provenance.compare_proofs(report, title, 3, 4)
            self.assertEqual(self.run_cli(*args, *options), provenance.format_text(report) + "\n")
            self.assertEqual(json.loads(self.run_cli(*args, *options, "--json")), report)
