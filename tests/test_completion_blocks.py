"""Check signed completion explanations against exhaustive hypothetical grants."""
from contextlib import redirect_stdout
from inspect import signature
from io import StringIO
from itertools import combinations
import json
import unittest

from casaubon import completions
from casaubon.dialogue import close, flip


TITLE = "theotokos(mary)"
CHILD = "born(child,mary,human)"
BIRTH = "born(word,mary,human)"
IDENTITY = "sameperson(child,word)"


class CompletionBlockTests(unittest.TestCase):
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
