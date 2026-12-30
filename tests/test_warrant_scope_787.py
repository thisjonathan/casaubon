"""Can one mapped passage of 787 supply both answers?"""
import unittest

from casaubon import agreement, dialogue, theory
from casaubon.registry import DOCS, ROOT


DEFINITION = "Definition, honour of a Christ icon"
ANATHEMA = "Images, anathema 1"
DEPICTABLE = "depictable(word,human)"
SITTER = "represents(icon,word)"
PERMISSION = "permitted(veneration,icon)"
HONOUR = "honourreaches(icon,word)"
EXCHANGE = ["use 787", f"A ? !{DEPICTABLE}", "A by honour"]


class WarrantScopeTests(unittest.TestCase):
    def setUp(self):
        claims = DOCS["787"].claims
        self.assertEqual(set(claims.values()), {DEFINITION, ANATHEMA})
        self.passages = {loc: {p for p in claims if claims[p] == loc}
                         for loc in set(claims.values())}
        self.assertEqual(self.passages[ANATHEMA], {DEPICTABLE})
        self.assertEqual(self.passages[DEFINITION],
                         {SITTER, PERMISSION, "!permitted(latria,icon)"})
        self.union = set(claims)
        self.others = {k: set(d.claims) for k, d in DOCS.items() if k != "787"}
        self.assertEqual(len(self.others), 21)
        stock = self.union.union(*self.others.values())
        self.requirements = theory.supports(stock).requirements
        self.definition = {(p, (p,)) for p in self.passages[DEFINITION]}
        self.definition.add((HONOUR, tuple(sorted((SITTER, PERMISSION)))))
        self.depiction = (DEPICTABLE, (DEPICTABLE,))

    def test_inherited_arguments(self):
        rows = agreement.passage_supports(self.passages, self.others, self.requirements)
        self.assertFalse(rows["distributed"])
        self.assertEqual(set(rows["inherited"]), self.definition | {self.depiction})
        separate = set().union(*(theory.closure(g) for g in self.passages.values()))
        self.assertEqual(theory.closure(self.union), separate)
        self.assertEqual(separate, self.union | {HONOUR})

    def test_external_comparisons(self):
        result = agreement.passage_union(self.passages, self.others)
        for key in ("supports_gained", "supports_lost", "supports_retained"):
            self.assertFalse(result[key], key)
        for name, grants in self.others.items():
            with self.subTest(partner=name):
                known = theory.closure(grants)
                # Both measures are empty for each possible citation and the union.
                for row in (*self.passages.values(), self.union):
                    self.assertFalse(theory.closure(row & grants))
                    self.assertFalse(theory.closure(row) & known)

    def test_full_dual(self):
        def pairs(local):
            data = agreement.dowker({**self.others, **local},
                                    self.requirements, self.requirements)
            # Compare labelled arguments, since column numbers can change.
            labels = [(c["claim"], tuple(c["leaves"])) for c in data["columns"]]
            return {frozenset((labels[i], labels[j]))
                    for i, j in agreement.edges(data["dual"])}

        before = pairs(self.passages)
        after = pairs({"787": self.union})
        self.assertFalse(before - after)
        self.assertEqual(len(after - before), 4)
        self.assertEqual(after - before, {
            frozenset((self.depiction, argument)) for argument in self.definition})

    def test_separate_chosen_instance(self):
        split = {**self.passages, DEFINITION: self.passages[DEFINITION] - {SITTER},
                 "chosen instance": {SITTER}}
        self.assertEqual(agreement.passage_union(split, self.others)["gained"], {HONOUR})
        for row in (self.union - {SITTER}, {SITTER}):
            known = dialogue.close(local=dict.fromkeys(row, "trial"))
            self.assertEqual(dialogue.status(known, HONOUR), "open")
        moves = [f"A + {SITTER}", f"B + {PERMISSION}",
                 f"A ? {HONOUR}", f"B ? {HONOUR}", f"A&B ? {HONOUR}"]
        session = dialogue.run(moves, quiet=True)
        self.assertEqual([s[3] for s in session.samples[-3:]], ["open", "open", "supported"])

    def test_two_observations(self):
        path = ROOT / "sources/08-images/dialogue.txt"
        self.assertTrue(path.is_file())
        original = path.read_text(encoding="utf-8").splitlines()
        self.assertEqual([original[i] for i in (1, 2, 5)], EXCHANGE)
        _, denial, honour = dialogue.iter_history(EXCHANGE)
        self.assertEqual(denial.samples[0][:4], (("787",), (), "!" + DEPICTABLE, "opposed"))
        self.assertEqual(honour.reply[0], "APPLIES  honour")
        self.assertEqual(honour.samples[0][:4], (("787",), (), HONOUR, "supported"))
        for loc, expected in [(DEFINITION, ("OPEN", "APPLIES", "supported")),
                              (ANATHEMA, ("OPPOSED", "BLOCKED", "open"))]:
            moves = [f"A + {p}" for p in sorted(self.passages[loc])]
            moves.extend([*EXCHANGE[1:], f"A ? {HONOUR}"])
            ask, apply, check = list(dialogue.iter_history(moves))[-3:]
            self.assertEqual((ask.reply[0].split()[0], apply.reply[0].split()[0],
                              check.samples[0][3]), expected)

    def test_study_distinguishes_pairing_from_inference(self):
        path = ROOT / "docs/studies/08-images.md"
        self.assertTrue(path.is_file())
        study = path.read_text(encoding="utf-8")
        section = study.partition("### Can we cite one passage for both answers?")[2]
        section = section.split("\n##", 1)[0]
        self.assertIn("\n".join(EXCHANGE), section)
        prose = " ".join(section.split())
        for phrase in ("four new pairs", "no new inference", "editor’s choice of a Christ icon",
                       "honour reaching the Word is the sole new conclusion"):
            self.assertIn(phrase, prose)
