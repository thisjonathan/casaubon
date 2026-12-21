"""Which subsets of the registered rules can the judgments distinguish?"""

from collections import Counter, defaultdict
from itertools import combinations
import unittest

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import close, examples, flip, iter_history, status
from casaubon.registry import ROOT
from casaubon.sensitivity import analyze, analyze_pairs
from casaubon.theory import closure


RESEARCH = ROOT / "docs/research"
ARTICLE = RESEARCH / "minimal-rule-set.md"
INDEX_ROW = (
    "| [Do the dialogues reveal every rule?](minimal-rule-set.md) "
    "| 18 of 61 rules suffice and are necessary. Four pairs emerge on unasked questions. "
    "| [Exhaustive check](../../tests/test_inquiry_minimal_rule_set.py) |"
)


def selected(tree):
    if not tree.premises:
        return set()
    label = tree.origin.partition(" · ")[0]
    return {label}.union(*(selected(child) for child in tree.premises))


def ancestors(p):
    # Include even disabled routes and routes bypassed by a direct grant.
    labels = set()
    for name, rule in RULES.items():
        if rule.conclusion == p:
            labels.add(name)
            for premise in rule.premises:
                labels.update(ancestors(premise))
    return labels


def supports(grants, p, labels):
    # Evaluate every restriction of this sign's dependency graph from scratch.
    minimal = set()
    for size in range(len(labels) + 1):
        for subset in combinations(sorted(labels), size):
            if p in closure(grants, {k: RULES[k] for k in subset}):
                if not any(route <= set(subset) for route in minimal):
                    minimal.add(frozenset(subset))
    return frozenset(minimal)


class RuleObservationTests(unittest.TestCase):
    def test_observations(self):
        samples = examples()
        contexts = defaultdict(set)
        for docs, local, query, verdict, _ in samples:
            contexts[docs, local].update((query, flip(query)))
            self.assertEqual(status(close(docs, dict.fromkeys(local, "local")), query), verdict)
        self.assertEqual((len(samples), len(contexts), len(RULES)), (150, 50, 61))
        cones = {r.conclusion: ancestors(r.conclusion) for r in RULES.values()}
        self.assertEqual(Counter(map(len, cones.values())), {1: 8, 2: 27})

        rows = []
        for full, description in [(False, "Recorded answers"), (True, "Full closures")]:
            used, necessary, relevant = set(), set(), set()
            singles, chains = set(), set()
            pairs = {}
            for (docs, local), asked in contexts.items():
                origins = dict.fromkeys(local, "local")
                grants = set(local).union(*(DOCS[d].claims for d in docs))
                proofs = close(docs, origins)
                report = analyze(docs=docs, local=origins, rules=RULES, max_checks=61)
                self.assertFalse(report["truncated"])
                self.assertEqual(set(report["trials"]), set(RULES))
                self.assertEqual(set(proofs), set(report["baseline"]))
                for p in cones.keys() if full else asked:
                    routes = supports(grants, p, cones.get(p, set()))
                    self.assertEqual(bool(routes), p in proofs)
                    if not routes:
                        continue
                    witness = selected(proofs[p])
                    self.assertIn(frozenset(witness), routes)
                    used.update(witness)
                    essential = {k for k, t in report["trials"].items() if p in t["lost"]}
                    self.assertEqual(essential, set.intersection(*map(set, routes)))
                    if not full:
                        self.assertEqual(witness, essential)
                    necessary.update(essential)
                    labels = frozenset().union(*routes)
                    relevant.update(labels)
                    if len(routes) == 2:
                        self.assertEqual(sorted(map(len, routes)), [1, 1])
                        pair = analyze_pairs(docs=docs, local=origins, rules=labels, max_checks=1)
                        self.assertFalse(pair["truncated"])
                        self.assertIn(p, pair["trials"][0]["joint_only"])
                        pairs[p] = labels
                    elif len(labels) == 2:
                        chains.add(labels)
                    else:
                        singles.update(labels)

            self.assertEqual(chains, {frozenset(("birth", "title"))})
            self.assertEqual(singles, necessary - {"title"})
            self.assertIn("birth", singles)
            axes = {"subjects", "naturalwills", "operations", "principles"} if full else set()
            self.assertEqual(pairs, {
                f"!count({axis},three)": {axis + n + "ExcludesThree" for n in ("One", "Two")}
                for axis in axes
            })
            self.assertTrue(necessary <= used <= relevant)
            self.assertEqual(len(necessary), 32 if full else 18)
            extra = {"naturalwillsOneExcludesThree", "operationsOneExcludesThree"}
            self.assertEqual(used - necessary, extra if full else set())
            # Withhold all other labels together, including unused alternatives.
            retained = {k: RULES[k] for k in necessary}
            for (docs, local), asked in contexts.items():
                grants = set(local).union(*(DOCS[d].claims for d in docs))
                baseline = set(close(docs, dict.fromkeys(local, "local")))
                reduced = closure(grants, retained)
                if full:
                    self.assertEqual(baseline, reduced)
                else:
                    self.assertEqual(baseline & asked, reduced & asked)
            # Each disjoint pair has one independently observed input.
            blocks = list(pairs.values()) + list(chains)
            for block in blocks:
                self.assertEqual(len(block & singles), 1)
            self.assertEqual(len(set().union(*blocks)), 2 * len(blocks))
            free = len(relevant) - 2 * len(blocks)
            records = 3 ** len(blocks) * 2 ** free
            rows.append(f"| {description} | {len(used)} | {len(necessary)} | "
                        f"{len(pairs)} | {records:,} |")
        self.assertTrue(ARTICLE.is_file())
        self.assertIn("\n".join(rows), ARTICLE.read_text(encoding="utf-8"))
        self.assertIn(INDEX_ROW, (RESEARCH / "README.md").read_text(encoding="utf-8"))

    def test_principles(self):
        path = ROOT / "sources/13-procession/dialogue.txt"
        lines = path.read_text(encoding="utf-8").splitlines()
        original = list(iter_history(lines))
        reduced = [lines[n - 1] for n in (8, 15, 20, 21)]
        pool = list(iter_history(reduced))[-1].samples[0]
        self.assertEqual(pool[:4], next(m for m in original if m.line == 21).samples[0][:4])
        docs, local, q, verdict, _ = pool
        self.assertEqual((docs, local, q, verdict),
                         (("Quicumque", "Augustine5"), ("count(principles,two)",),
                          "count(principles,two)", "both"))
        narrow = closure({"count(principles,one)"})
        self.assertEqual(status(narrow, "proceeds(spirit,word)"), "open")
        self.assertEqual(status(narrow, q), "opposed")
        self.assertEqual(status(close(["Augustine5"]), "proceeds(spirit,word)"), "supported")
        trial = "Q&A ? count(principles,three)"
        extra = list(iter_history(reduced + [trial]))[-1].samples[0]
        self.assertEqual(extra[:4], (docs, local, "count(principles,three)", "opposed"))
        grants = set(local).union(*(DOCS[d].claims for d in docs))
        one, two = ("principles" + n + "ExcludesThree" for n in ("One", "Two"))
        for deleted, expected in [((), "opposed"), ((one,), "opposed"),
                                  ((two,), "opposed"), ((one, two), "open")]:
            known = closure(grants, {k: r for k, r in RULES.items() if k not in deleted})
            self.assertEqual(status(known, q), "both")
            self.assertEqual(status(known, extra[2]), expected)
        # After pop the second route has lost its premise.
        restored = original[-1].samples[0]
        self.assertEqual(restored[:4], (docs, (), q, "opposed"))
        known = closure(grants - set(local), {k: r for k, r in RULES.items() if k != one})
        self.assertEqual(status(known, extra[2]), "open")
        self.assertTrue(ARTICLE.is_file())
        self.assertIn("\n".join(reduced + [trial]), ARTICLE.read_text(encoding="utf-8"))
