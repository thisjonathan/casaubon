"""Does agreement about the Word's mind require a shared attribution?"""
import unittest

from casaubon import agreement, dialogue, theory
from casaubon.corpus import RULES, Rule
from casaubon.registry import DOCS, ROOT
from casaubon.rulecheck import validate_rules


CHILD = "mind(child)"
WORD = "mind(word)"
IDENTITY = "sameperson(child,word)"
QUESTIONS = ("born(child,mary,human)", "suffered(word,human)", WORD)
COUNCILS = {"431", "451", "553"}


class CyrilControl(unittest.TestCase):
    def test_documented_control(self):
        path = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(path.is_file())
        section = path.read_text(encoding="utf-8").partition(
            "### What would we have to read differently?")[2].partition("\n### ")[0]
        for literal in (CHILD, IDENTITY, WORD):
            self.assertIn(f"`{literal}`", section, f"Missing Cyril control for {literal}")

    def test_documented_council_circuit(self):
        path = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(path.is_file())
        section = path.read_text(encoding="utf-8").partition(
            "### What would we have to read differently?")[2].partition("\n### ")[0]
        grants = {k: frozenset(d.claims) for k, d in DOCS.items()}
        self.assertEqual(len(grants), 22)
        self.assertEqual(grants["Leo28"], {"crucified(word,human)"})
        transfer = {**RULES, "transfer": Rule((IDENTITY, CHILD), WORD, "Trial only")}
        validate_rules(transfer)
        baseline = ("absent", "nonzero")
        cases = (
            ("Registered", RULES, set(), baseline),
            ("Child alone", RULES, {CHILD}, baseline),
            ("Transfer alone", transfer, set(), baseline),
            ("Child and transfer", transfer, {CHILD}, ("absent", "boundary")),
            ("Child, transfer and direct grant", transfer, {CHILD, WORD}, ("boundary", "boundary")),
        )
        for label, rules, additions, expected in cases:
            with self.subTest(reading=label):
                trial = grants.copy()
                trial["431"] |= additions
                closed = {k: theory.closure(raw, rules) for k, raw in trial.items()}
                basis = theory.supports(frozenset.union(*trial.values()), rules)
                routes = {support for q in QUESTIONS for support in basis.requirements[q]}
                grounds = agreement.complex_data(trial, routes)
                conclusions = agreement.complex_data(closed, [{q} for q in QUESTIONS])
                classes = tuple(agreement.triangle_class(data["facets"], COUNCILS)
                                for data in (grounds, conclusions))
                self.assertEqual(classes, expected)
                self.assertEqual(("431", "553") in grounds["edges"], WORD in additions)
                verdict = dialogue.status(closed["431"], WORD)
                self.assertEqual(verdict, "open" if expected == baseline else "supported")
                row = f"| {label} | `{verdict.upper()}` | `{classes[0]}` | `{classes[1]}` |"
                self.assertIn(row, section.splitlines())

    def test_subject_of_attribution(self):
        before = {k: dict(d.claims) for k, d in DOCS.items()}
        registered = RULES.copy()
        grants = {k: frozenset(raw) for k, raw in before.items()}
        self.assertEqual(len(grants), 22)
        self.assertIn(IDENTITY, grants["431"])
        grants["431"] |= {CHILD}
        self.assertEqual(dialogue.status(theory.closure(grants["431"]), WORD), "open")

        rules = {**RULES, "transfer": Rule((IDENTITY, CHILD), WORD, "Trial only")}
        validate_rules(rules)
        expected = {k: theory.closure(raw, rules) for k, raw in grants.items()}
        self.assertEqual(dialogue.status(expected["431"], WORD), "supported")
        basis = theory.supports(frozenset.union(*grants.values()), rules)
        routes = {support for q in QUESTIONS for support in basis.requirements[q]}

        for direct in (False, True):
            with self.subTest(direct=direct):
                trial = grants.copy()
                if direct:
                    trial["431"] |= {WORD}
                closed = {k: theory.closure(raw, rules) for k, raw in trial.items()}
                self.assertEqual(closed, expected)
                # On grounds the witnesses need one common support. On conclusions
                # they may each use a different support for the same question.
                grounds = agreement.complex_data(trial, routes)
                conclusions = agreement.complex_data(closed, [{q} for q in QUESTIONS])
                self.assertTrue(any(COUNCILS.issubset(f) for f in conclusions["facets"]))
                self.assertEqual(any(COUNCILS.issubset(f) for f in grounds["facets"]), direct)
                self.assertEqual((grounds["betti1"], conclusions["betti1"]), (1, 0))
                self.assertEqual(agreement.triangle_class(
                    grounds["facets"], ("Gregory101", "Cyril12", "553")), "nonzero")

        self.assertEqual(before, {k: d.claims for k, d in DOCS.items()})
        self.assertEqual(registered, RULES)
