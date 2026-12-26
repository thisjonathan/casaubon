"""Does 'from the Father' carry the same force in a citation and its use?"""
from itertools import product
import re
import unittest

from casaubon import dialogue
from casaubon.corpus import RULES, Rule
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT
from casaubon.rulecheck import validate_rules
from casaubon.theory import closure, compatible, obstruction


FATHER = "proceeds(spirit,father)"
ALONE = "soleorigin(spirit,father)"
CREATED = "created(spirit)"
SON = "proceeds(spirit,word)"
QUESTIONS = (CREATED, SON)


class CitationTests(unittest.TestCase):
    def test_one_convention(self):
        john = set(DOCS["John1526"].claims)
        self.assertEqual(john, {FATHER})
        self.assertNotIn("oration-31", DOCS)
        ties = []
        for base in (john, john | {"!" + CREATED}):
            family = {"0": base, "1": base | {ALONE}}
            created, son = (assess(q, family).verdicts for q in QUESTIONS)
            expected = "open" if base == john else "opposed"
            self.assertEqual(dict(created), {"0": expected, "1": expected})
            self.assertEqual(dict(son), {"0": "open", "1": "opposed"})
            ties.append({k for k in family if created[k] == son[k]})
        self.assertEqual(set(product(*ties)), {("0", "1")})
        constraints = {
            "John": [{"j": k} for k in ties[0]],
            "uniform": [{"j": k, "g": k} for k in "01"],
            "Gregory": [{"g": k} for k in ties[1]],
        }
        self.assertFalse(compatible(constraints.values()))
        self.assertEqual(obstruction(constraints), tuple(constraints))
        for omit, witness in zip(constraints, ("11", "01", "00")):
            remaining = [rows for name, rows in constraints.items() if name != omit]
            self.assertEqual(compatible(remaining), {frozenset(zip("jg", witness))})

    def test_scope_of_the_inference(self):
        # The same hypothetical inference can be accepted at neither,
        # either, or both passages. No trial modifies the registry.
        trial = {**RULES, "trial": Rule((FATHER,), "!" + CREATED, "Trial inference")}
        validate_rules(trial)
        for accept in product((False, True), repeat=2):
            common = set()
            for bit, grants in enumerate(({FATHER}, {FATHER, ALONE})):
                rows = []
                for enabled in accept:
                    signs = closure(grants, trial if enabled else RULES)
                    if enabled:
                        self.assertEqual(signs, closure(grants | {"!" + CREATED}))
                    rows.append(tuple(dialogue.status(signs, q) for q in QUESTIONS))
                if all(c == s for c, s in rows):
                    common.add(bit)
            self.assertEqual(common, {int(accept[0])} if accept[0] == accept[1] else set())

    def test_published_comparison(self):
        guide = (ROOT / "docs/research/observations.md").read_text(encoding="utf-8")
        heading = "## Does the inference travel with the quotation?"
        section = guide.partition(heading)[2].partition("\n## ")[0]
        blocks = re.findall(r"```dialogue\n(.*?)\n```", section, re.S)
        self.assertEqual(len(blocks), 2)
        original, reduced = [block.splitlines() for block in blocks]
        self.assertEqual(reduced, original[:3] + original[8:9] + original[11:])
        for moves, cases in ((original, ("00", "01", "10", "11")), (reduced, ("00", "11"))):
            session = dialogue.run(moves, quiet=True)
            self.assertEqual(session.stack, [])
            queries = [s[:4] for s in session.samples if s[2] in QUESTIONS]
            expected = []
            for denial, exclusive in cases:
                local = tuple(p for p, bit in (("!" + CREATED, denial), (ALONE, exclusive))
                              if bit == "1")
                for q, bit in zip(QUESTIONS, (denial, exclusive)):
                    expected.append((("John1526",), local, q, "open" if bit == "0" else "opposed"))
            self.assertEqual(queries, expected)
            if moves == original:
                answers = [s[3].upper() for s in queries]
                cells = [", ".join(answers[i:i+2]) for i in range(0, 8, 2)]
                for label, start in (("John 15:26, relative clause", 0),
                                     ("Oration 31 §8, citation and inference", 2)):
                    row = [label, *cells[start:start+2]]
                    self.assertIn("| " + " | ".join(row) + " |", section.splitlines())
