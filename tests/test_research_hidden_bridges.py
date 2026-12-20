"""Recompute the signed supports in the hidden bridges investigation."""
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, PREDS, RULE_ORDER, RULES
from casaubon.terms import GroundAtoms


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"


def minimal_supports(domain):
    """Propagate all alternatives, independently of forward proof selection."""
    supports = {p: set() for p in domain}
    for key, doc in DOCS.items():
        for p in doc.claims:
            supports[p].add(frozenset([key]))
    # A direct leaf costs at most one key, even allowing hypothetical grants.
    bound = dict.fromkeys(domain, 1)
    for p in RULE_ORDER:
        candidates = supports[p]
        for rule in RULES.values():
            if rule.conclusion == p:
                bound[p] = max(bound[p], sum(bound[q] for q in rule.premises))
                for parts in product(*(supports[q] for q in rule.premises)):
                    candidates.add(frozenset.union(*parts))
        supports[p] = {s for s in candidates if not any(t < s for t in candidates)}
    return supports, bound


class HiddenBridgesTests(unittest.TestCase):
    def setUp(self):
        article = ROOT / "docs/research/hidden-bridges.md"
        self.assertTrue(article.is_file(), article)
        self.paper = article.read_text(encoding="utf-8")

    def test_all_signed_supports(self):
        domain = set()
        for head in PREDS:
            atoms = GroundAtoms(head, signs=(False, True), limit=872)
            self.assertFalse(atoms.truncated)
            domain.update(map(str, atoms))
        self.assertEqual((len(DOCS), len(RULES), len(domain)), (22, 61, 872))
        supports, bound = minimal_supports(domain)
        self.assertEqual(max(bound.values()), 3)
        self.assertEqual({p for p in domain if bound[p] == 3}, {"united", TITLE})
        singles = {k: set(dialogue.close([k])) for k in DOCS}
        full = set(dialogue.close(DOCS))
        self.assertEqual({p for p in domain if supports[p]}, full)
        self.assertEqual(len(full), 65)
        self.assertEqual(max(len(s) for p in full for s in supports[p]), 1)
        for p in full:
            owners = {k for k in DOCS if p in singles[k]}
            self.assertEqual(supports[p], {frozenset([k]) for k in owners}, p)
            self.assertNotIn(p, dialogue.close(DOCS.keys() - owners), p)
        counts = []
        for size in range(max(bound.values()) + 1):
            checked = 0
            for pool in combinations(DOCS, size):
                expected = set().union(*(singles[k] for k in pool))
                self.assertEqual(set(dialogue.close(pool)), expected, pool)
                checked += 1
            counts.append(checked)
        self.assertEqual(counts, [1, 22, 231, 1540])

        direct = {(k, p) for k in DOCS for p in DOCS[k].claims}
        all_pairs = {(k, p) for k in singles for p in singles[k]}
        self.assertLessEqual(direct, all_pairs)
        self.assertEqual(len({p for k, p in direct}), 46)
        rows = []
        for label, pairs in [("Direct", direct), ("Inferred only", all_pairs - direct)]:
            denied = sum(p.startswith("!") for k, p in pairs)
            rows.append(f"| {label} | {len(pairs) - denied} | {denied} | {len(pairs)} |")
        self.assertEqual(rows, ["| Direct | 86 | 28 | 114 |", "| Inferred only | 15 | 48 | 63 |"])
        table = [line for line in self.paper.splitlines() if line.startswith("| ")]
        self.assertEqual(table, ["| Route | Affirmations | Denials | Total |",
                                 "| --- | ---: | ---: | ---: |", *rows])
        self.assertIn("**The largest inclusion-minimal support has one document.**", self.paper)
        index = (ROOT / "docs/research/README.md").read_text(encoding="utf-8")
        self.assertIn("](hidden-bridges.md) | All 177 minimal signed supports are singletons. "
                      "| [Exhaustive check](../../tests/test_research_hidden_bridges.py)", index)

    def test_title_and_conflict(self):
        for premise, keys, companions in [
            ("born(child,mary,human)", {"431", "451"}, {"sameperson(child,word)", "god(word)"}),
            ("born(word,mary,human)", {"1994", "553"}, {TITLE}),
            ("!divided", {"451", "553", "2014"}, {"union", "!fusion"}),
        ]:
            self.assertEqual({k for k in DOCS if premise in DOCS[k].claims}, keys)
            for key in keys:
                self.assertLessEqual(companions, DOCS[key].claims.keys())
        full = dialogue.close(DOCS)
        self.assertEqual({p for p in full if "!" + p in full}, {"priorabsence(word)"})
        prior = "priorabsence(word)"
        for pool, verdict in [((), "open"), (["325"], "opposed"), (["Arius"], "supported"),
                              (["325", "Arius"], "both")]:
            self.assertEqual(dialogue.status(dialogue.close(pool), prior), verdict)
        self.assertIn(prior, DOCS["Arius"].claims)
        self.assertIn("!" + prior, DOCS["325"].claims)
        self.assertNotIn(TITLE, DOCS["431"].claims)
        proof = dialogue.close(["431"])[TITLE]
        self.assertEqual(proof.origin.split()[0], "title")
        self.assertEqual(proof.premises[0].origin.split()[0], "birth")
        self.assertEqual(dialogue.status(dialogue.close([]), TITLE), "open")
        rival = DOCS["431"].claims.keys() - {"sameperson(child,word)"}
        self.assertEqual(dialogue.status(dialogue.close([], dict.fromkeys(rival, "trial")),
                                         TITLE), "open")

    def test_constructed_dialogues(self):
        original = dialogue.replay(ROOT / "sources/10-premises/dialogue.txt", quiet=True)
        self.assertEqual([s[3] for s in original.samples if s[2] == TITLE],
                         ["open"] * 4 + ["supported", "both", "open"])
        blocks = [part.split("\n```", 1)[0].splitlines()
                  for part in self.paper.split("```text\n")[1:]]
        grants = ["A + born(child,mary,human)", "B + god(word)", "C + sameperson(child,word)"]
        self.assertEqual(blocks, [["use none", *grants, "A&B&C ? " + TITLE]])
        for size in range(4):
            for subset in combinations(grants, size):
                # Declare even empty voices so every pooled question stays legal.
                moves = ["use none", "A uses none", "B uses none", "C uses none",
                         *subset, blocks[0][-1]]
                sample = dialogue.run(moves, quiet=True).samples[-1]
                self.assertEqual(sample[3], "supported" if size == 3 else "open", subset)
        self.assertEqual(dialogue.run(blocks[0], quiet=True).samples[-1][3], "supported")
