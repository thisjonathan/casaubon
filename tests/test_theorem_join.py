"""Check the knowledge join against signed closures and a split rule."""
import unittest
from itertools import product
from pathlib import Path

from casaubon.dialogue import close, run, status


ROOT = Path(__file__).resolve().parents[1]
QUESTION = "honourreaches(icon,word)"
DENIAL = "!" + QUESTION
SIGNS = {
    "open": set(), "supported": {QUESTION},
    "opposed": {DENIAL}, "both": {QUESTION, DENIAL},
}


class VerdictJoinTests(unittest.TestCase):
    def test_least_bound_and_reversal(self):
        # Only direct signs are available, so no mixed rule can fire.
        def observe(signs):
            facts = close(local=dict.fromkeys(signs, "A"))
            return tuple(SIGNS[status(facts, q)] for q in (QUESTION, DENIAL))

        flip = {QUESTION: DENIAL, DENIAL: QUESTION}
        for a, b in product(SIGNS.values(), repeat=2):
            with self.subTest(a=a, b=b):
                joined, reversed_join = observe(a | b)
                self.assertTrue(a <= joined and b <= joined)
                for bound in SIGNS.values():
                    if a <= bound and b <= bound:
                        self.assertLessEqual(joined, bound)
                self.assertEqual(reversed_join, {flip[q] for q in joined})
                self.assertEqual(reversed_join, observe(a)[1] | observe(b)[1])

    def test_article_and_split_honour(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        namespace = "module VerdictJoin where"
        self.assertIn(namespace, source.splitlines())
        body = source.partition(namespace)[2]
        for name in ("join", "left", "right", "least", "swap-join", "joint-bound"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`VerdictJoin.{name}`", article)

        self.assertIn("\n  module SplitHonour where", body)
        self.assertIn("\n    strict : supported ⊑ join unsettled unsettled → ⊥", body)
        self.assertIn("`VerdictJoin.SplitHonour`", article)

        _, heading, section = article.partition("## Can two open answers settle where honour goes?")
        self.assertTrue(heading)
        _, fence, tail = section.partition("```text\n")
        self.assertTrue(fence)
        trial, end, _ = tail.partition("```")
        self.assertTrue(end)
        lines = trial.splitlines()
        grants = ["A + represents(icon,word)", "B + permitted(veneration,icon)"]
        questions = [f"{voice} ? {QUESTION}" for voice in ("A", "B", "A&B")]
        self.assertEqual(lines, ["use none", *grants, *questions])
        for omitted in (None, *grants):
            samples = run([line for line in lines if line != omitted], quiet=True).samples
            a, b, pool = [row[3] for row in samples if row[2] == QUESTION]
            self.assertEqual((a, b), ("open", "open"))
            self.assertEqual(SIGNS[a] | SIGNS[b], set())
            self.assertEqual(pool, "open" if omitted else "supported", omitted)
