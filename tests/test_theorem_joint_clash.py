"""Which speaker supplies the objection in a pooled denial of healing?"""

import unittest
from pathlib import Path

from casaubon.dialogue import Session


class JointClashTests(unittest.TestCase):
    def test_suppliers_and_controls(self):
        maxim = "A + requires(intellect)"
        objection = "B - mind(word)"
        hope = "A + healed(intellect)"

        def replies(*moves):
            session = Session()
            for move in moves:
                session.turn(move)
            answers = []
            for who in ("A", "B", "A&B"):
                session.turn(f"{who} ? healed(intellect)")
                answers.append(session.samples[-1][3])
            return tuple(answers)

        self.assertEqual(replies(maxim, hope, objection), ("supported", "open", "both"))
        split = ("open", "open", "opposed")
        self.assertEqual(replies(maxim, objection), split)
        self.assertEqual(replies("A uses Gregory101", objection), split)
        self.assertEqual(replies("B + requires(intellect)", "A - mind(word)"), split)
        for remaining in (maxim, objection):
            self.assertEqual(replies(remaining), ("open", "open", "open"))
        # A direct denial reaches the pool without either premise.
        self.assertEqual(replies("B - healed(intellect)"), ("open", "opposed", "opposed"))

    def test_article_and_proof_agree(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Healing.agda"
        article = root / "docs/laws/Healing.md"
        self.assertTrue(module.is_file())
        self.assertTrue(article.is_file())
        source = module.read_text(encoding="utf-8")
        guide = article.read_text(encoding="utf-8")
        for namespace, declarations in (
            ("Inversion", ("invert", "necessary")),
            ("JointClash", ("recover", "combine", "separate", "joint")),
        ):
            _, header, body = source.partition(f"module {namespace} where")
            self.assertTrue(header, f"Missing Agda module {namespace}")
            link = f"[Healing.{namespace}](../../agda/Healing.agda)"
            self.assertIn(link, guide)
            body = body.partition("\nmodule ")[0]
            section = guide.partition(link)[2].partition("\n## ")[0]
            for name in declarations:
                self.assertIn(f"\n  {name} :", body)
                self.assertIn(f"`{name}`", section)
