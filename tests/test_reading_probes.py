"""Check the supplier search against actual changes in deductive closure."""
from itertools import combinations
import unittest

from casaubon.corpus import DOCS, RULES, Rule
from casaubon.reading_probes import pooled_probes
from casaubon.rulecheck import validate_rules
from casaubon.theory import closure, audit


class ReadingProbes(unittest.TestCase):
    def test_winning_pattern_and_both_wider_readings(self):
        rows = {key: set(doc.claims) for key, doc in DOCS.items()}
        probes = list(pooled_probes(rows))
        self.assertEqual((len(probes), len({p.pattern for p in probes})), (3327, 824))
        score = max(p.score for p in probes)
        best = [p for p in probes if p.score == score]
        self.assertEqual(len({p.pattern for p in best}), 1)
        one = "count(subjects,one)"
        self.assertEqual({p.conclusion for p in best},
                         {one, "!count(subjects,two)", "!count(subjects,three)"})
        pair = frozenset({"Vincent14", "Gregory101"})
        self.assertEqual(len(best), 3)
        for p in best:
            self.assertEqual(p.premises, ("theotokos(mary)", "union"))
            self.assertEqual(p.examples, {"431", "451", "553", "681", "1994"})
            self.assertEqual(p.affected, {pair})
            trial = dict(RULES, probe=Rule(p.premises, p.conclusion, "Trial only."))
            validate_rules(trial)
            for row in rows.values():
                self.assertEqual(closure(row, trial), closure(row))
            changes = {}
            for x, y in combinations(rows, 2):
                pool = rows[x] | rows[y]
                extra = closure(pool, trial) - closure(pool)
                if extra:
                    changes[frozenset((x, y))] = extra
            self.assertEqual(changes, {pair: closure({p.conclusion})})
            for key in pair:
                wider = {**rows, key: rows[key] | {one}}
                self.assertTrue(all(test.guards for test in audit(wider, trial).values()))
                self.assertEqual(closure(wider[key], trial), closure(wider[key]))

    def test_feedback_and_mixed_baseline(self):
        rows = {"A": {"a"}, "B": {"b"}, "C": {"a", "b", "c"}}
        self.assertEqual([p.conclusion for p in pooled_probes(rows, {})], ["c"])
        # A reverse dependency would create a cycle even though the
        # proposed rule preserves the observed singleton answers.
        self.assertEqual(list(pooled_probes(rows, {"reverse": Rule(("c",), "a", "test")})), [])
        with self.assertRaisesRegex(ValueError, "preserve unions"):
            list(pooled_probes(rows, {"pool": Rule(("a", "b"), "c", "test")}))
