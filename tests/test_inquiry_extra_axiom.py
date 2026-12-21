"""Hypothetical readings of the procession clause, with no registry changes."""
from itertools import combinations
import unittest

from casaubon import catalog, dialogue
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.registry import ROOT
from casaubon.rulecheck import validate_rules


RESEARCH = ROOT / "docs/research"
F, S = "proceeds(spirit,father)", "proceeds(spirit,word)"
E, J = "soleorigin(spirit,father)", "jointorigin(spirit,father,word)"
C, T = "count(principles,one)", "count(principles,two)"
GRANTS = {"N": "!" + E, "D": "!" + J, "C": C, "T": T}
BRIDGES = {
    "P": Rule((F, "!" + E), S, "Hypothetical second contributor"),
    "M": Rule((F, "!" + J), "!" + S, "Hypothetical requirement of joint origin"),
}


def subsets(keys):
    return [frozenset(a) for n in range(len(keys) + 1) for a in combinations(keys, n)]


def minimum(rows, predicate):
    hits = [a for a, known in rows.items() if predicate(known)]
    return {a for a in hits if not any(b < a for b in hits)}


def closure(initial, edits, extra=None):
    """Evaluate a private copy in dependency order, including alternative heads."""
    rules = RULES | {k: r for k, r in BRIDGES.items() if k in edits}
    if extra:
        rules["trial"] = extra
    routes = {}
    for rule in rules.values():
        routes.setdefault(rule.conclusion, []).append(set(rule.premises))
    known = set(initial) | {GRANTS[k] for k in edits if k in GRANTS}
    for sign in validate_rules(rules):
        if any(body <= known for body in routes.get(sign, ())):
            known.add(sign)
    return known


class ExtraAxiomTests(unittest.TestCase):
    def setUp(self):
        path = RESEARCH / "extra-axiom.md"
        self.assertTrue(path.is_file(), path)
        self.paper = path.read_text(encoding="utf-8")

    def test_minimal_supports_and_incompatibilities(self):
        edits = subsets("NDCTPM")
        self.assertEqual(len(edits), 64)
        table = [
            "| Starting evidence | S | !S | Both | Any clash | Minimal clashes |",
            "| --- | ---: | ---: | ---: | ---: | --- |",
        ]
        for label, start, conflicts in (
            ("Nothing", set(), ["CT"]),
            ("John1526", set(DOCS["John1526"].claims), ["CT", "NDPM"]),
            ("381", set(DOCS["381"].claims), ["CT", "NDPM"]),
            ("Quicumque", set(DOCS["Quicumque"].claims), ["CT", "DM"]),
            ("1439", set(DOCS["1439"].claims), ["D", "T"]),
        ):
            rows = {a: closure(start, a) for a in edits}
            for a, known in rows.items():
                # Independent construction. Close the registered grants first.
                # Neither bridge head can enable another step in this vocabulary.
                direct = start | {GRANTS[k] for k in a & GRANTS.keys()}
                expected = set(dialogue.close(local=dict.fromkeys(direct, "trial")))
                if "P" in a and F in expected and "!" + E in expected:
                    expected.add(S)
                if "M" in a and F in expected and "!" + J in expected:
                    expected.add("!" + S)
                self.assertEqual(known, expected, (label, a))
                if label in ("381", "John1526"):
                    self.assertTrue({E, J}.isdisjoint(known))
                    self.assertLessEqual(dialogue.clashes(known), {S, C, T})
                    if a == set("NP"):
                        self.assertEqual(known - start, {"!" + E, S})
            if label in ("381", "John1526"):
                self.assertEqual(minimum(rows, lambda k: S in k), {frozenset("NP")})
                self.assertEqual(minimum(rows, lambda k: "!" + S in k), {frozenset("DM")})
            self.assertEqual(minimum(rows, dialogue.clashes), set(map(frozenset, conflicts)))
            counts = [sum(bool(p(k)) for k in rows.values()) for p in (
                lambda k: S in k, lambda k: "!" + S in k,
                lambda k: {S, "!" + S} <= k, dialogue.clashes)]
            table.append(f"| {label} | " + " | ".join(map(str, counts))
                         + " | " + ", ".join(conflicts) + " |")
        self.assertIn("\n".join(table), self.paper)

    def test_dependency_and_document_controls(self):
        self.assertFalse(any(F in rule.premises for rule in RULES.values()))
        self.assertEqual(closure({F}, ()), {F})
        for sign, source in ((S, J), ("!" + S, E)):
            self.assertEqual([r.premises for r in RULES.values() if r.conclusion == sign],
                             [(source,)])
        worship = Rule((F, "coworship(spirit)"), S, "Hypothetical transfer from worship")
        creed = set(DOCS["381"].claims)
        self.assertIn(S, closure(creed, (), worship))
        for start in ({F}, creed - {F}):
            self.assertNotIn(S, closure(start, (), worship))
        for origin in (E, J):
            with self.assertRaisesRegex(ValueError, "rule cycle"):
                validate_rules(RULES | {"reverse": Rule((F,), origin, "Invalid converse")})
            self.assertIn(F, closure({origin}, set()))
        self.assertEqual(len(DOCS), 22)
        for doc in DOCS.values():
            self.assertTrue(set(GRANTS.values()).intersection(doc.claims) <= {C})
            for policy in subsets("PM"):
                self.assertEqual(closure(doc.claims, policy), set(dialogue.close(local=doc.claims)))
        for denial, origin in (("!" + E, J), ("!" + J, E)):
            self.assertEqual([r.premises for r in RULES.values() if r.conclusion == denial],
                             [(origin,)])

    def test_when_one_question_separates_all_four_policies(self):
        # Diagnostic controls include direct answers, never candidate edits.
        probe = {F, "!" + E, "!" + J}
        separating = []
        for start in subsets((F, E, J, "!" + E, "!" + J, S, "!" + S)):
            base = closure(start, ())
            answers = {dialogue.status(closure(start, a), S) for a in subsets("PM")}
            self.assertEqual(len(answers) == 4,
                             probe <= base and base.isdisjoint({S, "!" + S}), start)
            if len(answers) == 4:
                separating.append(start)
        self.assertEqual(separating, [probe])
        self.assertEqual([dialogue.status(closure(probe, a), S) for a in subsets("PM")],
                         ["open", "supported", "opposed", "both"])
        self.assertEqual(dialogue.clashes(closure(probe, "PM")), {S})
        self.assertEqual(dialogue.clashes(closure({F}, "CT")), {C, T})
        trial = ["Reader uses John1526", "Reader - " + E, "Reader - " + J, "Reader ? " + S]
        self.assertIn("\n".join(trial), self.paper)
        self.assertEqual(dialogue.run(trial, quiet=True).samples[-1][3], "open")

    def test_witness_and_reduction(self):
        passages = {p.document: p for p in catalog.load()
                    if p.id in {"constantinople-spirit", "florence-principle",
                                "john-spirit", "quicumque-spirit"}}
        for key, signs in (("381", {F, "coworship(spirit)"}), ("1439", {J, C}),
                           ("John1526", {F}), ("Quicumque", {F, S, "!created(spirit)"})):
            self.assertEqual(set(passages[key].grants), signs)
            self.assertIn(passages[key].url, self.paper)
        self.assertEqual(set(DOCS["John1526"].claims), {F})
        original = (ROOT / "sources/09-florence/dialogue.txt").read_text(
            encoding="utf-8").splitlines()
        reduced = [original[i - 1] for i in (2, 3, 10, 11, 12, 13, 14, 15)]
        for lines in (original, reduced):
            samples = dialogue.run(lines, quiet=True).samples
            self.assertEqual([s[:4] for s in samples[-4:]], [
                (("381", "1439"), (), J, "supported"), (("381",), (), E, "open"),
                (("381", "1439"), (E,), J, "both"), (("381", "1439"), (), J, "supported"),
            ])
        self.assertIn("\n".join(reduced), self.paper)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        table = index.partition("## Investigations")[2].strip().partition("\n\n")[0]
        self.assertRegex(table, r"\]\(extra-axiom\.md\).*two edits.*"
                                r"\(\.\./\.\./tests/test_inquiry_extra_axiom\.py\)")
