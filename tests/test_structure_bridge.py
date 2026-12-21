"""Replay the two hypothetical Spirit rules against whole documents."""

from itertools import combinations
import re
import unittest

from casaubon import dialogue, patristics
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.registry import ROOT
from casaubon.rulecheck import validate_rules
from casaubon.theory import audit, closure


WORSHIP = "coworship(spirit)"
DENIAL = "!created(spirit)"
UNITY = "count(essences,one)"
HEAD = "sameessence(spirit,father)"
DOCUMENTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
STUDY = ROOT / "docs/studies/03-constantinople.md"


class SpiritBridgeTests(unittest.TestCase):
    def test_unity_and_minimal_coalitions(self):
        self.assertEqual(len(DOCUMENTS), 22)
        base = audit(DOCUMENTS)
        self.assertTrue(all(row.guards for row in base.values()))
        self.assertTrue({HEAD, "!" + HEAD}.isdisjoint(dialogue.close(DOCUMENTS)))
        self.assertFalse(any(HEAD in rule.premises or HEAD == rule.conclusion
                             for rule in RULES.values()))
        singles = {key: set(dialogue.close([key])) for key in DOCUMENTS}
        self.assertEqual(singles["381"] & singles["Quicumque"], {"proceeds(spirit,father)"})
        self.assertEqual(singles["382"] & singles["Quicumque"], {DENIAL})
        self.assertEqual(singles["381"] & singles["382"], {"sameessence(word,father)"})
        unity = {"362", "382", "553", "Tert25"}
        for sign, expected in ((WORSHIP, {"381"}), (DENIAL, {"382", "Quicumque"}),
                               (UNITY, unity)):
            self.assertEqual({k for k, facts in singles.items() if sign in facts}, expected)

        def trial(body, witness):
            rules = dict(RULES, bridge=Rule(body, HEAD, "Hypothetical Spirit rule"))
            validate_rules(rules)
            rows = audit(DOCUMENTS, rules)
            self.assertEqual(rows.pop("bridge").counterexample, witness)
            self.assertEqual(rows, base)
            return rules

        short = trial((WORSHIP, DENIAL), ("381", "382"))
        strict = trial((WORSHIP, DENIAL, UNITY), ("381", "382", "362"))
        pair = frozenset(("381", "382"))
        probe = frozenset(("381", "Quicumque"))
        short_min, strict_min = set(), set()
        successes = set()
        # Increasing size makes every proper subset available before its supersets.
        for size in range(4):
            for keys in combinations(DOCUMENTS, size):
                pool = frozenset(keys)
                grants = frozenset().union(*(DOCUMENTS[k] for k in keys))
                original = set(dialogue.close(keys))
                for rules, minima in ((short, short_min), (strict, strict_min)):
                    facts = closure(grants, rules)
                    self.assertEqual(facts - {HEAD}, original, keys)
                    if HEAD in facts and not any(m <= pool for m in minima):
                        minima.add(pool)
                    if rules is strict and HEAD in facts:
                        successes.add(pool)

        self.assertEqual(short_min, {pair, probe})
        self.assertEqual(strict_min, {pair, probe | {"362"}, probe | {"553"},
                                      probe | {"Tert25"}})
        self.assertNotIn(probe, successes)
        self.assertEqual({k for k in DOCUMENTS if probe | {k} in successes}, unity)
        # Withhold only the exact count in the alternative reading of Tertullian.
        grants = DOCUMENTS["381"] | DOCUMENTS["Quicumque"] | (DOCUMENTS["Tert25"] - {UNITY})
        self.assertEqual(dialogue.status(closure(grants, strict), HEAD), "open")

        self.assertTrue(STUDY.is_file())
        study = STUDY.read_text(encoding="utf-8")
        reported = re.findall(r"^\* `(381 \+ [a-zA-Z0-9 +]+)`$", study, re.M)
        self.assertCountEqual([frozenset(row.split(" + ")) for row in reported], strict_min)
        self.assertIn(f"{WORSHIP}, {DENIAL}, {UNITY}\n    → {HEAD}", study)
        sections = patristics.read_edition("oration-31")[2]
        for ref, phrase in (("10", "εἴπερ θεός"), ("28", "θεότητα μίαν"),
                            ("28", "εἰ δὲ προσκυνητόν, πῶς οὐ σεπτόν;")):
            self.assertIn(phrase, sections[ref])
            self.assertIn(phrase, study)
