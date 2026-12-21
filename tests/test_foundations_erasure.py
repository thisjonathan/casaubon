"""Check the article's erasure guarantees under a shared editorial budget."""
from functools import cache
from itertools import combinations
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, RULES
from casaubon.observations import distinctions
from casaubon.registry import ROOT


def subsets(keys):
    for size in range(len(keys) + 1):
        yield from map(frozenset, combinations(keys, size))


@cache
def derives(key, omitted, sign):
    """Backward search on the same acyclic rules and retained grants."""
    return (sign != omitted and sign in DOCS[key].claims) or any(
        all(derives(key, omitted, p) for p in rule.premises)
        for rule in RULES.values() if rule.conclusion == sign
    )


def answers(key, omitted, claim):
    return tuple(derives(key, omitted, sign) for sign in (claim, "!" + claim))


class EditorialErasureTests(unittest.TestCase):
    def test_article_distances_and_all_effective_deletions(self):
        guide = ROOT / "docs/research/error-correction.md"
        self.assertTrue(guide.is_file())
        article = guide.read_text(encoding="utf-8")
        trials = [{}] + [{k: grant} for k, doc in DOCS.items() for grant in doc.claims]
        self.assertEqual((len(DOCS), len(trials)), (22, 115))
        tables = [distinctions(replacements={
            k: DOCS[k].claims.keys() - {grant} for k, grant in trial.items()
        }) for trial in trials]
        results = {}
        masks = 0
        for phrase, (axis, _) in dialogue.PHRASES.items():
            for a, b in combinations(dialogue.READINGS[axis], 2):
                pair = phrase, a, b
                left, right = (dialogue.elaborate(phrase, {axis: s}) for s in (a, b))
                supports, records = [], []
                for trial, table in zip(trials, tables, strict=True):
                    keys = {k for k in DOCS if pair in table[k]}
                    record = {k: (answers(k, trial.get(k), left),
                                  answers(k, trial.get(k), right)) for k in DOCS}
                    self.assertEqual(keys, {k for k, (x, y) in record.items() if x != y},
                                     (pair, trial))
                    if axis == "will" and trial == {"681": "count(naturalwills,two)"}:
                        self.assertEqual(keys, {"2014"})
                        self.assertEqual(record["681"], ((False, False), (False, False)))
                    records.append(record)
                    supports.append(keys)

                # Keys outside this union always tie, even before erasure.
                active = set.union(*supports)
                fixed = set.intersection(*supports)
                distance = min(map(len, supports))
                failures = []
                for lost in subsets(sorted(active)):
                    masks += 1
                    retained = active - lost
                    collisions = [all(record[k][0] == record[k][1] for k in retained)
                                  for record in records]
                    self.assertEqual(collisions, [keys <= lost for keys in supports], (pair, lost))
                    if any(collisions):
                        failures.append(len(lost))
                self.assertEqual(min(failures), distance, pair)
                self.assertEqual(distance, max(len(fixed), len(supports[0]) - 1))
                results[pair] = len(supports[0]), len(fixed), distance, distance - 1

        self.assertEqual((len(results), masks), (11, 296))
        self.assertEqual(results["one nature", "fusion", "number"], (3, 0, 2, 1))
        self.assertEqual(results["one will", "natural", "personal"], (2, 1, 1, 0))
        for (phrase, a, b), values in results.items():
            row = " | ".join((phrase, f"{a}–{b}", *map(str, values)))
            self.assertIn(row, article.splitlines(), row)

    def test_independent_withdrawals_destroy_the_guarantee(self):
        options = {"Vincent14": "!fusion", "681": "count(natures,two)", "2014": "!fusion"}
        pair = "one nature", "fusion", "number"
        supports = {}
        for omitted in subsets(options):
            table = distinctions(replacements={
                k: DOCS[k].claims.keys() - {options[k]} for k in omitted
            })
            supports[omitted] = {k for k in DOCS if pair in table[k]}
            self.assertEqual(supports[omitted], options.keys() - omitted)
        for budget in range(4):
            family = [s for omitted, s in supports.items() if len(omitted) <= budget]
            self.assertEqual(min(map(len, family)), 3 - budget)
            self.assertEqual(set.intersection(*family), set(options) if not budget else set())
        self.assertEqual(supports[frozenset({"Vincent14"})], {"681", "2014"})
        self.assertFalse(supports[frozenset(options)])
