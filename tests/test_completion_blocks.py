"""Check signed completion explanations against exhaustive hypothetical grants."""
from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
from itertools import combinations
import json
import os
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import completions
from casaubon.dialogue import close, flip
from casaubon.registry import ROOT


TITLE = "theotokos(mary)"
CHILD = "born(child,mary,human)"
BIRTH = "born(word,mary,human)"
IDENTITY = "sameperson(child,word)"


class CompletionBlockTests(unittest.TestCase):
    def test_local_opposing_proof_stdout_encoding(self):
        def invoke(encoding, *args):
            return subprocess.run(
                [sys.executable, "-B", "-m", "casaubon.completions", TITLE,
                 "--explain-leaves", *args],
                cwd=ROOT, capture_output=True, encoding=encoding,
                env=dict(os.environ, PYTHONIOENCODING=encoding))

        args = ["--local", flip(IDENTITY)]
        report = completions.analyze(TITLE, [], local=[flip(IDENTITY)], explain_leaves=True)
        proof = f"!{IDENTITY}  ←  initial local grant"
        self.assertEqual(report["checked"], 0)
        for encoding in ("ascii", "utf-8"):
            result = invoke(encoding, *args, "--json")
            self.assertEqual((result.returncode, result.stderr), (0, ""))
            decoded = json.loads(result.stdout)
            self.assertEqual(decoded, report)
            leaf = decoded["blocks"][TITLE]["leaf_evidence"][IDENTITY]
            self.assertEqual(leaf, {"status": "opposed", "opposite_proof": [proof]})
            self.assertIn(r"\u2190" if encoding == "ascii" else "←", result.stdout)

        utf = invoke("utf-8", *args)
        self.assertEqual((utf.returncode, utf.stderr), (0, ""))
        self.assertIn(f"    {IDENTITY}: OPPOSED\n      {proof}\n", utf.stdout)
        self.assertTrue(utf.stdout.endswith(f"    !{TITLE}: OPEN\n"))
        baseline = invoke("ascii")
        self.assertEqual((baseline.returncode, baseline.stderr), (0, ""))
        self.assertIn(f"    {IDENTITY}: OPEN\n", baseline.stdout)
        self.assertIn("Checked 0 nonempty subsets", baseline.stdout)

        failure = invoke("ascii", *args)
        self.assertEqual(failure.returncode, 2)
        self.assertEqual(failure.stdout, "")
        self.assertIn("stdout encoding", failure.stderr)
        self.assertIn("ascii", failure.stderr)
        self.assertNotIn("Traceback", failure.stderr)

    def test_legacy_block_abbreviations(self):
        args = ["!healed(intellect)", "--candidate", "requires(intellect)", "--doc", "681"]

        def render(option, *flags):
            with redirect_stdout(StringIO()) as output, redirect_stderr(StringIO()) as errors:
                try:
                    completions.main([*args, option, *flags])
                except SystemExit as error:
                    self.fail(f"{option} exited {error.code}: {errors.getvalue()}")
            return output.getvalue()

        for flags, marker in [((), "!mind(word): OPPOSED"), (("--json",), '"leaf_evidence"')]:
            blocks = render("--explain-blocks", *flags)
            self.assertIn("!mind(word)", blocks)
            self.assertNotIn(marker, blocks)
            self.assertIn(marker, render("--explain-leaves", *flags))
            for option in ("--e", "--ex", "--exp", "--expl", "--expla", "--explai",
                           "--explain", "--explain-"):
                with self.subTest(option=option, flags=flags):
                    self.assertEqual(render(option, *flags), blocks)

    def test_leaf_evidence_with_and_without_681(self):
        self.assertIn("explain_leaves", signature(completions.analyze).parameters)
        target, candidate = "!healed(intellect)", "requires(intellect)"
        citation = "mind(word)  ←  681 · Exposition, following the five synods"
        for docs, verdict, proof in [([], "open", []), (["681"], "opposed", [citation])]:
            old = completions.analyze(target, [candidate], docs=docs, explain_blocks=True)
            self.assertEqual(old["checked"], 1)
            self.assertEqual(old["solutions"], [])
            with patch.object(completions, "close", wraps=close) as closure:
                report = completions.analyze(target, [candidate], docs=docs, explain_leaves=True)
            self.assertEqual(closure.call_count, 3)  # baseline, subset, full target pool
            blocks = report["blocks"]
            self.assertEqual(blocks[target].pop("leaf_evidence"), {
                "!mind(word)": {"status": verdict, "opposite_proof": proof},
            })
            self.assertEqual(blocks[flip(target)].pop("leaf_evidence"), {
                flip(target): {"status": "open", "opposite_proof": []},
            })
            self.assertEqual(report, old)
        args = [target, "--candidate", candidate, "--doc", "681", "--explain-leaves"]
        with redirect_stdout(StringIO()) as output:
            completions.main(args)
        self.assertIn("!mind(word): OPPOSED", output.getvalue())
        self.assertIn(citation, output.getvalue())
        with redirect_stdout(StringIO()) as output:
            completions.main([*args, "--json"])
        self.assertEqual(json.loads(output.getvalue()),
                         completions.analyze(target, [candidate], docs=["681"], explain_leaves=True))

    def test_leaf_evidence_for_reverse_sign_and_separate_pools(self):
        self.assertIn("explain_leaves", signature(completions.analyze).parameters)
        one = "count(naturalwills,one)"
        two = "count(naturalwills,two)"
        report = completions.analyze(one, [], local=[one], explain_leaves=True,
                                     explain_blocks=True)
        self.assertEqual(report["blocks"][one]["leaf_evidence"], {})
        evidence = report["blocks"][flip(one)]["leaf_evidence"][two]
        self.assertEqual(evidence["status"], "opposed")
        known = close((), {one: "initial local grant"})
        self.assertEqual(evidence["opposite_proof"], list(known[flip(two)].lines()))

        target = "!healed(intellect)"
        pool = ["requires(intellect)", "!mind(word)"]
        report = completions.analyze(target, pool, docs=["681"], explain_leaves=True,
                                     max_checks=0, costs={})
        self.assertTrue(report["truncated"])
        self.assertEqual(report["checked"], 0)
        self.assertTrue(report["blocks"][target]["reachable"])
        # The denial follows only in its own pool, so it cannot oppose the other leaf.
        self.assertEqual(report["blocks"][flip(target)]["leaf_evidence"], {
            flip(target): {"status": "open", "opposite_proof": []},
        })

    def explain(self, target, candidates, **options):
        self.assertIn("explain_blocks", signature(completions.analyze).parameters)
        plain = completions.analyze(target, candidates, **options)
        report = completions.analyze(target, candidates, explain_blocks=True, **options)
        blocks = report.pop("blocks")
        self.assertEqual(report, plain)
        self.assertEqual(list(blocks), [target, flip(target)])
        return blocks

    def test_nested_missing_premises_and_cli(self):
        pool = [CHILD, TITLE, CHILD]
        blocks = self.explain(TITLE, pool, docs=["Nestorius"])
        self.assertEqual(blocks[TITLE], {
            "eligible": [CHILD], "reachable": False, "leaves": [IDENTITY],
            "rules": [
                {"rule": "birth", "conclusion": BIRTH, "missing": [IDENTITY]},
                {"rule": "title", "conclusion": TITLE, "missing": [BIRTH]},
            ],
        })
        self.assertEqual(blocks[flip(TITLE)], {
            "eligible": [], "reachable": False, "leaves": [flip(TITLE)], "rules": [],
        })
        args = [TITLE, "--doc", "Nestorius", "--candidate", CHILD, "--explain-blocks"]
        with redirect_stdout(StringIO()) as output:
            completions.main(args)
        self.assertIn("birth needs " + IDENTITY, output.getvalue())
        self.assertIn("Unreachable leaves: !" + TITLE, output.getvalue())
        with redirect_stdout(StringIO()) as output:
            completions.main([*args, "--json"])
        self.assertEqual(json.loads(output.getvalue())["blocks"], blocks)

    def test_each_sign_against_all_subsets_even_at_cutoff(self):
        one = "count(naturalwills,one)"
        two = "count(naturalwills,two)"
        three = "count(naturalwills,three)"
        for pool in ([one, flip(one)], [two, one], [three, two]):
            for target in (one, flip(one)):
                blocks = self.explain(target, pool, max_checks=0, costs={})
                for sign, detail in blocks.items():
                    candidates = sorted(set(pool) - {sign})
                    outcomes = [
                        sign in close((), dict.fromkeys(add, "trial"))
                        for size in range(len(candidates) + 1)
                        for add in combinations(candidates, size)
                    ]
                    self.assertEqual(detail["reachable"], any(outcomes))
                    if any(outcomes):
                        self.assertEqual((detail["leaves"], detail["rules"]), ([], []))
                    elif sign == flip(one):
                        self.assertEqual(detail["leaves"], sorted([two, three]))
                        self.assertEqual([r["missing"] for r in detail["rules"]], [[two], [three]])

    def test_derived_premise_and_fixed_opposite(self):
        blocks = self.explain(TITLE, [CHILD, IDENTITY], local=[flip(TITLE)], max_checks=0)
        self.assertTrue(blocks[flip(TITLE)]["reachable"])
        self.assertEqual(blocks[TITLE]["leaves"], ["god(word)"])
        self.assertEqual(blocks[TITLE]["rules"], [
            {"rule": "title", "conclusion": TITLE, "missing": ["god(word)"]},
        ])
