"""Priced hypothetical grants and the CLI's decimal boundary."""
from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
from itertools import combinations
import json
import os
import subprocess
import sys
import unittest

from casaubon import completions
from casaubon.dialogue import close
from casaubon.registry import ROOT


TITLE = "theotokos(mary)"
BIRTH = "born(word,mary,human)"
CHILD = "born(child,mary,human)"
IDENTITY = "sameperson(child,word)"
POOL = [BIRTH, CHILD, IDENTITY]


class CompletionCostTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("costs", signature(completions.analyze).parameters)

    def test_prices_against_all_subsets(self):
        docs = ["Nestorius"]
        sufficient = []
        for size in range(len(POOL) + 1):
            for subset in combinations(POOL, size):
                if TITLE in close(docs, dict.fromkeys(subset, "trial")):
                    sufficient.append(set(subset))
        minimal = [s for s in sufficient if not any(t < s for t in sufficient)]
        plain = completions.analyze(TITLE, POOL, docs=docs)
        self.assertNotIn("costs", plain)
        self.assertEqual([s["add"] for s in plain["solutions"]], [[BIRTH], [CHILD, IDENTITY]])
        for price in (5, 2, 0):
            report = completions.analyze(TITLE, POOL + [CHILD], docs=docs,
                                         costs={"born(word, mary,human)": price}, max_checks=7)
            prices = {BIRTH: price, CHILD: 1, IDENTITY: 1}
            self.assertEqual(report["costs"], prices)
            expected = sorted((sum(prices[p] for p in s), len(s), sorted(s)) for s in minimal)
            self.assertEqual([(s["cost"], len(s["add"]), s["add"]) for s in report["solutions"]],
                             expected)
            self.assertEqual(report["best_cost"], min(sum(prices[p] for p in s) for s in sufficient))
            self.assertTrue(report["optimality_proven"])
            self.assertEqual(report["checked"], 7)
            stripped = [{k: v for k, v in s.items() if k != "cost"} for s in report["solutions"]]
            self.assertEqual(plain["solutions"], sorted(stripped, key=lambda s: len(s["add"])))
        partial = completions.analyze(TITLE, POOL, docs=docs, costs={BIRTH: 5}, max_checks=2)
        self.assertEqual(partial["best_cost"], 5)
        self.assertFalse(partial["optimality_proven"])

    def test_alternative_routes_with_conflict_and_cutoff(self):
        target = "suffered(word,human)"
        cross = "crucified(word,human)"
        child = "suffered(child,human)"
        for limit, best in ((0, None), (1, 8), (6, 2), (7, 2)):
            report = completions.analyze(target, [IDENTITY, child, cross], local=["!" + target],
                                         costs={cross: 8}, max_checks=limit)
            self.assertEqual(report["baseline"]["status"], "opposed")
            self.assertEqual(report["checked"], limit)
            self.assertEqual(report["truncated"], limit < 7)
            self.assertEqual(report["best_cost"], best)
            self.assertEqual(report["optimality_proven"], limit == 7)
            for s in report["solutions"]:
                self.assertEqual(s["status"], "both")
                self.assertEqual(s["clashes"], [target])
                self.assertEqual(set(s["proof"]), {target, "!" + target})
                self.assertEqual(set(s["without"].values()), {"opposed"})

    def test_equal_cost_denial_routes(self):
        one, two, three = (f"count(naturalwills,{n})" for n in ("one", "two", "three"))
        report = completions.analyze("!" + one, [two, three], local=[one],
                                     costs={two: 0, three: 0}, max_checks=3)
        self.assertEqual([(s["add"], s["cost"], s["status"]) for s in report["solutions"]],
                         [([three], 0, "both"), ([two], 0, "both")])
        self.assertTrue(report["optimality_proven"])

    def test_empty_and_impossible(self):
        known = completions.analyze(TITLE, POOL, docs=["431"], costs={}, max_checks=0)
        self.assertEqual(known["solutions"][0]["cost"], 0)
        self.assertEqual(known["best_cost"], 0)
        self.assertTrue(known["optimality_proven"])
        missing = completions.analyze(TITLE, [CHILD], costs={})
        self.assertFalse(missing["truncated"])
        self.assertIsNone(missing["best_cost"])
        self.assertFalse(missing["optimality_proven"])

    def test_invalid_costs_even_when_known(self):
        for costs in ([1], {BIRTH: -1}, {BIRTH: True}, {BIRTH: 1.5}, {BIRTH: "1"},
                      {"!" + BIRTH: 2}, {BIRTH: 2, " " + BIRTH: 3}, {"god(divine)": 1}):
            with self.subTest(costs=costs), self.assertRaises(ValueError):
                completions.analyze(TITLE, POOL, docs=["431"], costs=costs)

    def test_cli_candidate_alias(self):
        def invoke(*options):
            result = subprocess.run(
                [sys.executable, "-B", "-m", "casaubon.completions", TITLE,
                 "--doc", "Nestorius", *options],
                cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            return result.stdout

        for flags in ([], ["--json"]):
            expected = invoke("--candidate", BIRTH, *flags)
            for spelling in (["--c", BIRTH], ["--c=" + BIRTH], ["--ca", BIRTH]):
                with self.subTest(flags=flags, spelling=spelling):
                    self.assertEqual(invoke(*spelling, *flags), expected)

        full = ["--candidate", BIRTH, "--candidate", CHILD, "--candidate", IDENTITY]
        short = ["--c", BIRTH, "--c", CHILD, "--c", IDENTITY]
        plain = invoke(*full, "--json")
        self.assertEqual(invoke(*short, "--json"), plain)
        report = json.loads(plain)
        self.assertEqual(list(report), ["target", "documents", "local", "candidates", "eligible",
                                        "baseline", "max_checks", "checked", "truncated", "solutions"])
        self.assertEqual([s["add"] for s in report["solutions"]], [[BIRTH], [CHILD, IDENTITY]])
        for solution in report["solutions"]:
            self.assertEqual(list(solution), ["status", "clashes", "proof", "add", "without"])

        price = BIRTH + "=5"
        priced = invoke(*full, "--cost", price, "--json")
        self.assertEqual(invoke(*short, "--co", price, "--json"), priced)
        self.assertEqual([(s["cost"], s["add"]) for s in json.loads(priced)["solutions"]],
                         [(2, [CHILD, IDENTITY]), (5, [BIRTH])])
        partial = json.loads(invoke(*short, "--cost", price, "--max-checks", "2", "--json"))
        self.assertEqual(partial["checked"], 2)
        self.assertTrue(partial["truncated"])
        self.assertEqual(partial["best_cost"], 5)
        self.assertFalse(partial["optimality_proven"])

    def test_cli_signed_cost_and_errors(self):
        denial = "!mind(word)"
        args = ["!healed(intellect)", "--candidate", denial, "--local", "requires(intellect)",
                "--cost", denial + "=3"]
        with redirect_stdout(StringIO()) as output:
            completions.main(args + ["--json"])
        self.assertEqual(json.loads(output.getvalue())["best_cost"], 3)
        with redirect_stdout(StringIO()) as output:
            completions.main(args + ["--max-checks", "0"])
        self.assertIn("unproven", output.getvalue())
        for item in (denial + "=no", denial, denial + "=-2", "mind(word)=1"):
            with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as raised:
                completions.main(args[:-1] + [item])
            self.assertEqual(raised.exception.code, 2)
        with redirect_stderr(StringIO()), self.assertRaises(SystemExit):
            completions.main(args + ["--cost", denial + "=1"])

    def test_cli_proof_encoding(self):
        def invoke(encoding, *args):
            return subprocess.run(
                [sys.executable, "-B", "-m", "casaubon.completions", *args],
                cwd=ROOT, capture_output=True, encoding=encoding,
                env=dict(os.environ, PYTHONIOENCODING=encoding))

        for target, candidates, costs in ((TITLE, [BIRTH], {BIRTH: 5}), ("god(word)", [], None)):
            args = [target, "--doc", "Nestorius"]
            if costs:
                args.extend(["--candidate", BIRTH, "--cost", BIRTH + "=5"])
            report = completions.analyze(target, candidates, docs=["Nestorius"], costs=costs)
            origin = "god(word)  ←  Nestorius · Reply on impassibility and the Marian title"
            expected = f"Target: {target}\nDocuments: Nestorius\nInitial local grants: none\n"
            if costs:
                expected += (
                    f"Eligible candidates: {BIRTH}\nBaseline OPEN\nMinimum cost: 5\nCost: 5\n"
                    f"Hypothetical additions: {BIRTH}\nResult SUPPORTED\n"
                    f"  {TITLE}  ←  title · The title names the person Mary bore. The birth is human.\n"
                    f"    {BIRTH}  ←  hypothetical local grant\n    {origin}\n"
                    f"  Without {BIRTH}: OPEN\nChecked 1 nonempty subsets (limit 4096).\n")
            else:
                expected += (
                    f"Eligible candidates: none\nBaseline SUPPORTED\n  {origin}\n"
                    "No additional grants needed.\nChecked 0 nonempty subsets (limit 4096).\n")
            decoded = {}
            for encoding, arrow, dot in (("utf-8", "←", "·"), ("ascii", "<-", "*"),
                                         ("latin-1", "<-", "*")):
                for flags in ([], ["--json"]):
                    with self.subTest(target=target, encoding=encoding, flags=flags):
                        result = invoke(encoding, *args, *flags)
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(result.stderr, "")
                        if flags:
                            decoded[encoding] = json.loads(result.stdout)
                            self.assertEqual(decoded[encoding], report)
                            self.assertEqual(decoded[encoding], decoded["utf-8"])
                            self.assertIn(origin, decoded[encoding]["solutions"][0]["proof"][target][-1])
                            self.assertIn("←" if encoding == "utf-8" else r"\u2190", result.stdout)
                            rendered = json.dumps(report, ensure_ascii=encoding != "utf-8", indent=2)
                            self.assertEqual(result.stdout, rendered + "\n")
                        else:
                            self.assertEqual(result.stdout, expected.replace("←", arrow).replace("·", dot))
                            self.assertIn(f"god(word)  {arrow}  Nestorius {dot} Reply", result.stdout)
                            if costs:
                                self.assertIn("Minimum cost: 5", result.stdout)
                                self.assertIn(f"  Without {BIRTH}: OPEN", result.stdout)
                            self.assertEqual(result.stdout.splitlines()[-1],
                                             f"Checked {report['checked']} nonempty subsets (limit 4096).")

        leaves = invoke("ascii", "!healed(intellect)", "--doc", "681",
                        "--candidate", "requires(intellect)", "--explain-leaves")
        self.assertEqual(leaves.returncode, 0, leaves.stderr)
        self.assertIn("mind(word)  <-  681 * Exposition", leaves.stdout)
        for flags in ([], ["--json"]):
            missing = invoke("ascii", TITLE, "--doc", "Nestorius", *flags)
            self.assertEqual(missing.returncode, 0, missing.stderr)
            self.assertEqual(missing.stderr, "")
            if flags:
                self.assertEqual(json.loads(missing.stdout)["baseline"],
                                 {"status": "open", "clashes": [], "proof": {}})
            else:
                self.assertTrue(missing.stdout.endswith(
                    "Baseline OPEN\nChecked 0 nonempty subsets (limit 4096).\n"
                    "No solution with the supplied candidates.\n"))
            invalid = invoke("ascii", TITLE, "--doc", "Nestorius", "--candidate", BIRTH,
                             "--cost", BIRTH + "=-1", *flags)
            self.assertEqual(invalid.returncode, 2)
            self.assertEqual(invalid.stdout, "")
            self.assertIn("NONNEGATIVE_INTEGER", invalid.stderr)
            self.assertNotIn("Traceback", invalid.stderr)

    def test_cli_decimal_limit_on_total(self):
        # Set a finite limit only in child interpreters, even if disabled here.
        digits = 4300
        total = 10 ** digits
        report = completions.analyze(TITLE, [CHILD, IDENTITY], docs=["Nestorius"],
                                     costs={CHILD: total - 1})
        self.assertEqual(report["best_cost"], total)
        self.assertTrue(report["optimality_proven"])
        args = [sys.executable, "-B", "-X", f"int_max_str_digits={digits}",
                "-m", "casaubon.completions", TITLE, "--doc", "Nestorius",
                "--candidate", CHILD, "--candidate", IDENTITY, "--cost"]

        def invoke(price, *options):
            return subprocess.run([*args, CHILD + "=" + price, *options],
                                  cwd=ROOT, text=True, capture_output=True)

        for mode in ([], ["--json"]):
            with self.subTest(mode=mode):
                near = invoke("9" * (digits - 1) + "8", *mode)
                self.assertEqual(near.returncode, 0, near.stderr)
                prefix = '"best_cost": ' if mode else "Minimum cost: "
                self.assertIn(prefix + "9" * digits, near.stdout)
                over = invoke("9" * digits, *mode)
                if hasattr(sys, "get_int_max_str_digits"):
                    # A printable cheaper singleton must not mask the oversized pair.
                    alternative = invoke("9" * digits, "--candidate", BIRTH, *mode)
                    for result in (over, alternative):
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, "")
                        self.assertIn("total cost", result.stderr)
                        self.assertNotIn("Traceback", result.stderr)
                    invalid = invoke("9" * (digits + 1), *mode)
                    self.assertEqual(invalid.returncode, 2)
                    self.assertEqual(invalid.stdout, "")
                    self.assertNotIn("Traceback", invalid.stderr)
                else:  # Early Python 3.10 has no decimal conversion limit.
                    self.assertEqual(over.returncode, 0)
                    self.assertIn("1" + "0" * digits, over.stdout)
