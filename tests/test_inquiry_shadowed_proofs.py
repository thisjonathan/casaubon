"""Compare attributed trees, minimal document sets and forward proof selection."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon import dialogue, provenance, theory
from casaubon.corpus import DOCS, PREDS, RULES
from casaubon.terms import GroundAtoms


RESEARCH = Path(__file__).resolve().parents[1] / "docs/research"
GRANTS = {d: set(doc.claims) for d, doc in DOCS.items()}
HEADS = defaultdict(list)
for rule in RULES.values():
    HEADS[rule.conclusion].append(rule.premises)


@cache
def trees(sign):
    """One entry per complete backward derivation. Equal leaf sets can recur."""
    result = [frozenset([d]) for d in DOCS if sign in GRANTS[d]]
    for body in HEADS.get(sign, ()):
        result.extend(frozenset.union(*parts) for parts in product(*map(trees, body)))
    return result


def leaves(proof):
    if not proof.premises:
        return {proof.origin.split(" · ")[0]}
    return set.union(*map(leaves, proof.premises))


def argument(proof):
    """Forget just the document and locator of each direct grant."""
    return (proof.claim, proof.origin if proof.premises else None,
            tuple(map(argument, proof.premises)))


def graph_counts(docs):
    graph = provenance.build_graph(docs)
    return provenance.proof_counts(dict(graph=graph, signs=graph))


class ShadowedProofTests(unittest.TestCase):
    def setUp(self):
        paper = RESEARCH / "shadowed-proofs.md"
        self.assertTrue(paper.is_file(), paper)
        self.paper = paper.read_text(encoding="utf-8")

    def test_deletions(self):
        domain = set()
        for head in PREDS:
            atoms = GroundAtoms(head, signs=(False, True), limit=872)
            self.assertFalse(atoms.truncated)
            domain.update(map(str, atoms))
        self.assertEqual((len(DOCS), len(RULES), len(domain)), (22, 61, 872))
        active = {p for p in domain if trees(p)}
        self.assertEqual(active, dialogue.close(DOCS).keys())
        self.assertEqual(len(active), 65)
        solo = {d: dialogue.close([d]) for d in DOCS}
        single_counts = {d: graph_counts([d]) for d in DOCS}
        self.assertFalse(dialogue.close([]))
        rows = defaultdict(Counter)
        outsiders = Counter()
        unchanged = changes = verdicts = questions = hidden = replaced = 0
        different = Counter()
        for pair in combinations(DOCS, 2):
            pool = set(pair)
            first = dialogue.close(pair)
            reverse = dialogue.close(pair[::-1])
            counts = graph_counts(pair)
            ways = {p: [s for s in trees(p) if s <= pool] for p in active}
            self.assertEqual(counts, {p: len(w) for p, w in ways.items() if w})
            self.assertEqual(first.keys(), counts.keys())
            self.assertEqual(reverse.keys(), first.keys())
            for p in first:
                self.assertEqual(argument(first[p]), argument(reverse[p]))
            for drop, keep in (pair, pair[::-1]):
                after = solo[keep]
                if first.keys() == after.keys():
                    unchanged += 1
                    changes += first != after
                for q in {p.lstrip("!") for p in first}:
                    questions += 1
                    if dialogue.status(first, q) == dialogue.status(after, q):
                        verdicts += 1
                        signs = {q, "!" + q} & first.keys()
                        hidden += any(counts[p] > single_counts[keep][p] for p in signs)
                        replaced += any(first[p] != after[p] for p in signs)
                for p in first:
                    routes = ways[p]
                    survivors = [s for s in routes if drop not in s]
                    lost = len(routes) - len(survivors)
                    minima = {s for s in routes if not any(t < s for t in routes)}
                    self.assertEqual(minima, {frozenset([d]) for d in pair if p in solo[d]})
                    self.assertEqual(bool(survivors), p in after)
                    self.assertEqual(len(survivors), single_counts[keep].get(p, 0))
                    if not survivors:
                        label = "Last support lost"
                    elif minima != set(survivors):
                        label = "One of two supports lost"
                    elif lost:
                        label = "Only mixed proofs lost"
                        outsiders[p, drop] += 1
                    else:
                        label = "No proof lost"
                    row = rows[label]
                    row.update(cases=1, lost=lost, denied=int(p.startswith("!")))
                    if survivors and argument(first[p]) != argument(after[p]):
                        different[label] += 1
                    for order, before in (("first", first), ("reverse", reverse)):
                        changed = before[p] != after.get(p)
                        self.assertEqual(changed, drop in leaves(before[p]))
                        row[order] += changed

        self.assertEqual((unchanged, changes, questions, verdicts), (16, 11, 6944, 3715))
        self.assertEqual((hidden, replaced), (513, 258))
        self.assertEqual(different, {"One of two supports lost": 28})
        self.assertIn("**28 changes**", self.paper)
        self.assertEqual(Counter(p for p, _ in outsiders.elements()),
                         {"united": 12, "theotokos(mary)": 12, "suffered(word,human)": 1})
        self.assertEqual(set(outsiders), self.check_full_pool(active, solo))
        table = ["| Effect | Cases | Denials | Trees lost | First lost | Reverse |",
                 "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for label in ("Last support lost", "One of two supports lost",
                      "Only mixed proofs lost", "No proof lost"):
            row = rows[label]
            table.append(f"| {label} | {row['cases']} | {row['denied']} | {row['lost']} "
                         f"| {row['first']} | {row['reverse']} |")
        self.assertEqual(table, [line for line in self.paper.splitlines() if line.startswith("|")])
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("| [What can a surviving verdict hide?](shadowed-proofs.md) "
                      "| 513 losses leave the verdict intact. In 25 even the minimal supports survive. "
                      "| [Exhaustive check](../../tests/test_inquiry_shadowed_proofs.py) |", index)

    def check_full_pool(self, active, solo):
        # Contrast one guarding premise with inclusion for every enabled premise.
        self.assertTrue(all(r.guards for r in theory.audit(GRANTS).values()))
        gaps = {(r.conclusion, d) for r in RULES.values() if active.issuperset(r.premises)
                for p in r.premises for d in DOCS if p in solo[d] and r.conclusion not in solo[d]}
        actual = {(p, d) for p in active for s in trees(p) for d in s if p not in solo[d]}
        self.assertEqual(len(gaps), 8)
        self.assertEqual(gaps, actual)
        return actual

    def test_vincent(self):
        pair = ("Vincent14", "553")
        blocks = [s.split("\n```", 1)[0].splitlines() for s in self.paper.split("```text\n")[1:]]
        reduced = ["use Vincent14 553", "A ? united", "use 553", "A ? united"]
        self.assertEqual(blocks, [reduced + ["use Vincent14", "A ? united"], reduced])
        for moves in blocks:
            samples = dialogue.run(moves, quiet=True).samples
            self.assertEqual([s[:4] for s in samples],
                             [(pair, (), "united", "supported"), (("553",), (), "united", "supported"),
                              (("Vincent14",), (), "united", "open")][:len(moves) // 2])
        before = dialogue.close(pair)
        after = dialogue.close(["553"])
        self.assertEqual(before.keys(), after.keys())
        self.assertEqual(len(after), 25)
        self.assertEqual([leaves(t) for t in before["united"].premises],
                         [{"Vincent14"}, {"Vincent14"}, {"553"}])
        self.assertEqual(leaves(after["united"]), {"553"})
        self.assertEqual(dialogue.close(pair[::-1]), after)
        self.assertEqual(GRANTS["Vincent14"], {"union", "!changed", "!fusion"})
        for docs, n in [(pair, 4), (pair[1:], 1), (pair[:1], 0)]:
            self.assertEqual(provenance.capped_proof_counts("united", docs, cap=4)["united"],
                             dict(count=n, truncated=False))
        # Withhold Vincent's identification of confusion with fusion.
        rival = dialogue.close(["553"], {"union": "V", "!changed": "V"})
        self.assertEqual(dialogue.status(rival, "united"), "supported")
        self.assertEqual(provenance.capped_proof_counts(
            "united", ["553"], {"union": "V", "!changed": "V"}, cap=4)["united"]["count"], 2)
