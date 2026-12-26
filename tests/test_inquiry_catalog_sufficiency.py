"""Compare catalog replacements with a backward enumeration of direct leaves."""
from functools import cache
from itertools import combinations, product
from math import prod
import unittest

from casaubon import catalog, coverage, dialogue, observations
from casaubon.corpus import DOCS, RULES
from casaubon.registry import ROOT


PAPER = ROOT / "docs/research/catalog-sufficiency.md"
GROUPS = {
    phrase: {sense: template.format(n=n)
             for sense, template in dialogue.READINGS[axis].items()}
    for phrase, (axis, n) in dialogue.PHRASES.items()
}
SIGNS = {prefix + q for group in GROUPS.values() for q in group.values()
         for prefix in ("", "!")}


@cache
def leaves(key, sign):
    """Include every last rule even if the conclusion is also direct."""
    family = {frozenset([sign])} if sign in DOCS[key].claims else set()
    for rule in RULES.values():
        if rule.conclusion == sign:
            for parts in product(*(leaves(key, p) for p in rule.premises)):
                family.add(frozenset().union(*parts))
    return family


def profile(known):
    def answer(q):
        return q in known, "!" + q in known

    return {(phrase, a, b) for phrase, group in GROUPS.items()
            for a, b in combinations(group, 2) if answer(group[a]) != answer(group[b])}


def minimum(trials, target, index):
    matches = [extra for extra, result in trials.items() if result[index] == target]
    size = min(map(len, matches))
    return {extra for extra in matches if len(extra) == size}


def intact(group, full, reduced):
    """A lost answer must vacate its entire class into a previously unused OPEN."""
    blocks = {}
    for q in group.values():
        value = (q in full, "!" + q in full)
        blocks.setdefault(value, set()).add(q)
    lost = {q for q in group.values() if {q, "!" + q} & (full - reduced)}
    return not lost or ((False, False) not in blocks and lost in blocks.values())


class CatalogSufficiency(unittest.TestCase):
    def setUp(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        self.paper = PAPER.read_text(encoding="utf-8")
        self.passages = catalog.load()
        self.links = {k: {g for p in self.passages if p.document == k for g in p.grants}
                      for k in DOCS}

    def test_coverage_and_single_restorations(self):
        rows = coverage.compare_closures(DOCS, self.passages, include_reading_gaps=True)
        full = observations.distinctions()
        linked = observations.distinctions(replacements=self.links)
        self.assertEqual((len(rows), len(self.passages)), (22, 24))
        self.assertEqual((sum(map(len, linked.values())), sum(map(len, full.values()))), (14, 41))
        self.assertEqual(2 * len(rows) * sum(map(len, GROUPS.values())), 704)
        for k, row in rows.items():
            self.assertEqual(set(row["linked_grants"]), self.links[k])
            self.assertEqual(profile(row["full"]), full[k])
            self.assertEqual(profile(row["linked"]), linked[k])
            self.assertLessEqual(linked[k], full[k])
            self.assertFalse(dialogue.clashes(dialogue.close([k])))
        self.assertEqual([sum(len(row[f]) for row in rows.values()) for f in
                          ("linked_grants", "uncovered", "linked", "full", "changed_readings")],
                         [32, 82, 47, 177, 72])
        all_pairs = set().union(*full.values())
        missing = all_pairs - set().union(*linked.values())
        self.assertEqual(len(all_pairs), 11)
        self.assertEqual(missing, {(p, "natural", "personal") for p in ("one will", "two wills")})
        winners = set()
        for k, row in rows.items():
            for grant in row["uncovered"]:
                known = dialogue.close(local=dict.fromkeys(self.links[k] | {grant}, k))
                if missing <= profile(known):
                    winners.add((k, grant))
        self.assertEqual(winners, {("681", "count(naturalwills,two)"),
                                   ("2014", "count(naturalwills,two)"),
                                   ("2014", "count(personalwills,one)")})

    def test_exact_local_minima(self):
        table = []
        ways = []
        tried = 0
        for key, base in self.links.items():
            proofs = {s: leaves(key, s) for s in SIGNS}
            relevant = sorted(set().union(*(p for family in proofs.values() for p in family)) - base)
            full = dialogue.close([key])
            pairs, signs = profile(full), SIGNS.intersection(full)
            trials = {}
            for size in range(len(relevant) + 1):
                for extra in combinations(relevant, size):
                    grants = base.union(extra)
                    signed = {s for s, family in proofs.items() if any(p <= grants for p in family)}
                    known = dialogue.close(local=dict.fromkeys(grants, key))
                    self.assertEqual(signed, SIGNS.intersection(known))
                    differences = profile(signed)
                    changed = {p for p, _, _ in differences ^ pairs}
                    self.assertEqual(changed, {p for p, group in GROUPS.items()
                                               if not intact(group, signs, signed)})
                    trials[extra] = differences, signed
            tried += len(trials)
            self.assertEqual(trials[tuple(relevant)], (pairs, signs))
            best = minimum(trials, pairs, 0)
            exact = minimum(trials, signs, 1)
            ways.append((len(best), len(exact)))
            if relevant:
                table.append((key, len(trials), len(trials[()][0]), len(pairs),
                              len(next(iter(best))), len(next(iter(exact)))))
        self.assertEqual(tried, 199)
        self.assertEqual([prod(column) for column in zip(*ways)], [16, 1])
        self.assertEqual([sum(column) for column in list(zip(*table))[1:]], [184, 4, 31, 14, 23])
        block = "\n".join("| " + " | ".join(map(str, row)) + " |" for row in table)
        self.assertIn(block, self.paper)

    def test_counterexamples_and_article(self):
        excerpt, = (p for p in self.passages if p.id == "chalcedon-natures")
        self.assertEqual(excerpt.document, "451")
        self.assertIn("ἐν δύο φύσεσιν", excerpt.excerpt)
        self.assertIn("ἐν δύο φύσεσιν", self.paper)
        linked = dialogue.close(local=dict.fromkeys(self.links["451"], "451"))
        full = dialogue.close(["451"])
        for label, ctx in (("Final confession and exclusions", full), ("Excerpt links alone", linked)):
            answers = [dialogue.status(ctx, q).upper() for q in GROUPS["one nature"].values()]
            self.assertIn("| " + " | ".join([label, *answers]) + " |", self.paper)
        self.assertEqual([dialogue.status(ctx, "united") for ctx in (linked, full)],
                         ["open", "supported"])
        self.assertEqual(profile(full) - profile(linked), {("god suffered", "flesh", "divinity")})
        # Adding a second genuine grant can erase a spurious distinction.
        pair = ("one nature", "fusion", "number")
        grants = ["!fusion", "count(natures,two)"]
        self.assertLessEqual(set(grants), DOCS["553"].claims.keys())
        self.assertEqual([pair in profile(dialogue.close(local=dict.fromkeys(grants[:i], "553")))
                          for i in range(3)], [False, True, False])
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        rows = [line for line in index.partition("## Investigations")[2].splitlines()
                if line.startswith("| [") and "](catalog-sufficiency.md)" in line]
        self.assertEqual(len(rows), 1)
        self.assertIn("](../../tests/test_inquiry_catalog_sufficiency.py)", rows[0])
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_catalog_sufficiency", self.paper)
