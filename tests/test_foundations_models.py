"""One-step semantics and an independent finite countermodel check."""
from itertools import product
from pathlib import Path
import re
import unittest

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import close, run


ROOT = Path(__file__).resolve().parents[1]
HUMAN = "suffered(word,human)"
DIVINE = "suffered(word,divine)"
CROSS = "crucified(word,human)"


def declarations(source):
    # Keep every constructor, including duplicates, and join wrapped types.
    lines = re.sub(r"--[^\n]*", "", source)
    lines = re.sub(r"→\s+", "→ ", lines)
    return re.findall(r"^ +(\S+) : (.+)$", lines, re.M)


class SignedModelTests(unittest.TestCase):
    def test_one_step_matches_every_generated_constructor(self):
        kernel = (ROOT / "agda/Councils.agda").read_text(encoding="utf-8")
        proof = (ROOT / "agda/KnowledgeOrder.agda").read_text(encoding="utf-8")
        _, marker, semantics = proof.partition("module Semantics where")
        self.assertTrue(marker)
        for name in ("Fact", "Enabled", "Step"):
            self.assertIn(f"data {name} ", semantics)
        for name in ("sound", "canonical", "complete", "restrict", "preserve",
                     "changed-proof", "no-consistent-model", "not-entailed"):
            self.assertIn(f"\n  {name} :", semantics)
        facts = semantics.split("data Fact ", 1)[1].split("data Enabled ", 1)[0]
        rules = semantics.split("data Enabled ", 1)[1].split("data Step ", 1)[0]
        generated = kernel.split("data Derive ", 1)[1].split("data Verdict ", 1)[0]
        expected_facts, expected_rules = [], []
        for name, signature in declarations(generated):
            if name.startswith("rule-"):
                *body, head = signature.split(" → ")
                premises = [p.replace("Derive Γ ", "V ") for p in body]
                result = head.replace("Derive Γ ", "Enabled V ")
                expected_rules.append(("enable-" + name[5:], " → ".join([*premises, result])))
            else:
                grant, head = signature.split("Γ (", 1)[1].split(") → Derive Γ ")
                binder = "∀ {p} → " if name == "given" else ""
                expected_facts.append(("fact-" + name, f"{binder}Fact ({grant}) {head}"))
        self.assertEqual(len(expected_facts), 1 + sum(len(d.claims) for d in DOCS.values()))
        self.assertEqual(len(expected_rules), len(RULES))
        self.assertCountEqual(declarations(facts), expected_facts)
        self.assertCountEqual(declarations(rules), expected_rules)

    def test_challenged_leo(self):
        guide = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")
        _, marker, section = guide.partition("## Which valuations count as models?")
        self.assertTrue(marker)
        trial = ["use Leo28", f"A ? {HUMAN}", f"A - {HUMAN}", f"A ? {HUMAN}", f"A ? {DIVINE}"]
        reduced = [trial[i] for i in (0, 2, 4)]
        for moves, expected in ((trial, ["supported", "opposed", "both", "both", "open"]),
                                (reduced, ["opposed", "both", "open"])):
            self.assertIn("\n".join(moves), section)
            rows = run(moves, quiet=True).samples
            self.assertEqual([row[3] for row in rows], expected)
            self.assertEqual(rows[-1][:3], (("Leo28",), ("!" + HUMAN,), DIVINE))

        # All other signs are false. Check every rule, even those outside the slice.
        self.assertEqual(set(DOCS["Leo28"].claims), {CROSS})
        self.assertEqual(set(DOCS["Cyril12"].claims), {CROSS, HUMAN})
        atoms = (CROSS, HUMAN, DIVINE)
        signs = [sign + atom for atom in atoms for sign in ("", "!")]
        valuations = [{s for s, bit in zip(signs, bits) if bit}
                      for bits in product((False, True), repeat=len(signs))]
        closed = [v for v in valuations if all(
            not set(r.premises) <= v or r.conclusion in v for r in RULES.values())]
        for challenged in (False, True):
            local = {"!" + HUMAN: "A"} if challenged else {}
            grants = {CROSS, *local}
            models = [v for v in closed if grants <= v]
            cyril = set(DOCS["Cyril12"].claims) | local.keys()
            self.assertEqual(models, [v for v in closed if cyril <= v])
            least = grants | {HUMAN}
            self.assertEqual(len(models), 8 if challenged else 16)
            self.assertIn(least, models)
            self.assertEqual(set.intersection(*models), least)
            for book, origin in (("Leo28", "cross"), ("Cyril12", "Cyril12")):
                known = close((book,), local)
                self.assertEqual(set(known), least)
                self.assertEqual(known[HUMAN].origin.split()[0], origin)
            consistent = [v for v in models if all(a not in v or "!" + a not in v for a in atoms)]
            self.assertEqual(len(consistent), 0 if challenged else 3)
            self.assertEqual(all(DIVINE in v for v in consistent), challenged)
            self.assertFalse(all(DIVINE in v for v in models))
