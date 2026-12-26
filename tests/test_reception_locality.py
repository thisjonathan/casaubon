"""Can the later reply discharge the burden of proof in Opusculum 7?"""
from itertools import product
from pathlib import Path
import unittest
from unittest.mock import patch

from casaubon import reception, theory
from casaubon.corpus import Rule


class ReceptionLocalityTests(unittest.TestCase):
    def test_checked_example_keeps_the_pilots_premises_at_their_sources(self):
        root = Path(__file__).resolve().parents[1]
        source = (root / "agda/Agreement.agda").read_text(encoding="utf-8")
        declarations = {line.strip() for line in source.splitlines()}
        for signature in ("pointwise : ∀ p → Every p ↔ Routes p",
                          "criterion : Routes efficacy ↔ essential",
                          "borrowed : Pooled.Restricted efficacy",
                          "no-local-family : Without.Routes efficacy → ⊥"):
            self.assertTrue(signature in declarations, signature)
        # Check the correspondence of the small example by inspection of its
        # inputs. Agda checks the proofs independently of this inventory.
        records = reception.acts()
        expected = set()
        for name, rule in (("possession", "possession"), ("laterReply", "later")):
            step = reception.RULES[rule]
            self.assertEqual(step.conclusion, "divine-both")
            clauses = [p for p in step.premises if p not in reception.BRIDGES]
            self.assertIn(f"body {name} = " + " ∷ ".join(clauses + ["[]"]), declarations)
            for text in ("op7", "pyrrhus"):
                for clause in records[text]["clauses"]:
                    if clause["key"] in clauses:
                        expected.add((text, clause["key"]))
        actual = {tuple(line.split(" : Evidence ")[1].split())
                  for line in declarations if " : Evidence " in line}
        self.assertEqual(actual, expected)
        guide = (root / "docs/laws/Conversation.md").read_text(encoding="utf-8")
        for name in ("Permissions.Readings.pointwise", "Permissions.Touch.Trial.criterion",
                     "essential-is-divine", "divine-both", "tests.test_reception_locality"):
            self.assertIn(name, guide)

    def test_separate_routes_and_pooled_control(self):
        records = reception.acts()
        bridge = frozenset({"essential-is-divine"})
        question = "divine-both"
        for united, signs, reply in product((False, True), repeat=3):
            with self.subTest(united=united, signs=signs, reply=reply):
                selected = {key for key, keep in (("coworker", united),
                                                  ("division", signs),
                                                  ("divine", reply)) if keep}
                pair = {}
                for name in ("op7", "pyrrhus"):
                    row = records[name]
                    pair[name] = dict(row, clauses=[c for c in row["clauses"]
                                                    if c["key"] in selected])
                with patch.object(reception, "acts", return_value=pair):
                    minima = reception.common_bridges(question)
                    self.assertEqual(minima, {bridge} if united and signs and reply else set())
                    for choices in (frozenset(), bridge):
                        # Direct truth conditions, independent of support enumeration.
                        early = united and signs and bool(choices)
                        for name, yes in (("op7", early), ("pyrrhus", reply)):
                            self.assertEqual(reception.read(name, bridges=choices)[question],
                                             "supported" if yes else "open")
                        self.assertEqual(any(m <= choices for m in minima), early and reply)
                        pooled = theory.closure(selected | choices, reception.RULES)
                        self.assertEqual(question in pooled, early or reply)

    def test_does_the_possessive_alone_identify_both_means(self):
        choices = {"essential-is-divine"}
        short = reception.read("op7", bridges=choices, omit={"division"})
        self.assertEqual(short["life-by-touch"], "supported")
        self.assertEqual(short["divine-both"], "open")
        self.assertEqual(short["human-activity"], "open")
        rival = dict(reception.RULES, possession=Rule(
            ("coworker", "essential-is-divine"), "divine-both",
            "Trial identification of both means from the earlier clause alone."))
        keys = {c["key"] for c in reception.acts()["op7"]["clauses"]}
        for omit in (set(), {"division"}):
            inputs = (keys - omit) | choices
            actual = theory.closure(inputs, reception.RULES)
            alternative = theory.closure(inputs, rival)
            self.assertEqual(alternative - actual, {"divine-both"} if omit else set())
            self.assertFalse(actual - alternative)
            self.assertNotIn("divine-referent", alternative)
