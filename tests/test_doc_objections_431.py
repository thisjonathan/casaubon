"""Hypothetical objections against the selected Ephesus fragment."""
from collections import Counter
from inspect import signature
from itertools import combinations
import unittest

from casaubon import conflicts
from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import clashes, close, flip


class DocumentObjectionsTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(conflicts, "audit_objections", None)))
        self.audit = conflicts.audit_objections

    def test_all_signed_trials_and_grounds(self):
        report = self.audit("431", max_trials=98)
        self.assertEqual(report["baseline"], [])
        self.assertEqual(report["candidates"], 98)
        self.assertEqual(report["checked"], 98)
        self.assertFalse(report["truncated"])
        trials = report["trials"]
        vocabulary = set(DOCS["431"].claims)
        for rule in RULES.values():
            vocabulary.update(rule.premises)
            vocabulary.add(rule.conclusion)
        self.assertEqual(set(trials), vocabulary | {flip(p) for p in vocabulary})
        self.assertEqual(sum(bool(rows) for rows in trials.values()), 14)
        self.assertEqual(sum(map(len, trials.values())), 16)
        kinds = Counter()
        for literal, rows in trials.items():
            expected = clashes(close(["431"], {literal: "T"}))
            self.assertEqual([r["query"] for r in rows], sorted(expected))
            for row in rows:
                self.assertEqual(row, conflicts.analyze(
                    row["query"], docs=["431"], assumptions=[("T", literal)],
                    max_checks=4, max_pairs=4, explain_pooling=True, full_without=True))
                conflict, = row["conflicts"]
                self.assertFalse(conflict["pairs_truncated"])
                self.assertEqual(len(conflict["pairs"]), 1)
                kinds[conflict["kind"]] += 1
        self.assertEqual(kinds, {"direct": 9, "rule-mediated": 7})

        self.assertEqual([r["query"] for r in trials["count(subjects,two)"]],
                         ["count(subjects,one)", "count(subjects,two)"])
        title, = trials["!theotokos(mary)"]
        self.assertEqual(title["query"], "theotokos(mary)")
        clash, = title["conflicts"]
        self.assertEqual(clash["kind"], "rule-mediated")
        pair, = clash["pairs"]
        self.assertEqual(pair["query"]["proof"]["rule"], "title")
        self.assertEqual(pair["query"]["proof"]["premises"][0]["rule"], "birth")
        self.assertEqual(pair["opposite"]["members"], ["trial:T"])
        self.assertEqual(trials["crucified(word,human)"], [])

    def test_prefix_and_invalid_inputs(self):
        full = self.audit("431", max_trials=100)
        self.assertFalse(full["truncated"])
        prefix = self.audit("431", max_trials=97)
        self.assertEqual(prefix["max_trials"], 97)
        self.assertEqual(prefix["checked"], 97)
        self.assertTrue(prefix["truncated"])
        self.assertEqual(prefix["candidates"], 98)
        self.assertEqual(list(prefix["trials"].items()), list(full["trials"].items())[:97])
        for limit in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                self.audit("431", max_trials=limit)
        with self.assertRaises(ValueError):
            self.audit("unknown", max_trials=1)


class NamedObjectionTests(unittest.TestCase):
    title = "theotokos(mary)"
    birth = "born(word,mary,human)"
    trials = (("A", "!" + title), ("B", "!" + title))

    def setUp(self):
        self.assertIn("withdrawable_assumptions", signature(conflicts.preserving_repairs).parameters)
        self.pool = dict(docs=["431"], assumptions=self.trials, rules=["title"])

    def exhaustive(self, unit):
        # Recompute every closure, including strict supersets of successful cuts.
        grants = {p: ("431", p if unit == "grant" else locator)
                  for p, locator in DOCS["431"].claims.items()}
        keys = sorted(set(grants.values())) + ["title", "A", "B"]
        valid = {self.title: set(), self.birth: set()}
        checked = 0
        for size in range(len(keys) + 1):
            for row in combinations(keys, size):
                checked += 1
                drop = frozenset(row)
                known = {p for p, key in grants.items() if key not in drop}
                known.update(p for name, p in self.trials if name not in drop)
                while True:
                    more = {rule.conclusion for name, rule in RULES.items()
                            if name not in drop and set(rule.premises) <= known}
                    if more <= known:
                        break
                    known.update(more)
                if not any("!" + p in known for p in known):
                    for goal in valid.keys() & known:
                        valid[goal].add(drop)
        self.assertEqual(checked, 4096 if unit == "grant" else 64)
        return {goal: {s for s in cuts if not any(t < s for t in cuts)}
                for goal, cuts in valid.items()}

    def test_independent_denials(self):
        both = ((), (), ("A", "B"))
        rule = ((), ("title",), ())
        divinity = ((("431", "god(word)"),), (), ())
        for unit in ("passage", "grant"):
            oracle = self.exhaustive(unit)
            birth = (rule, divinity, both) if unit == "grant" else (rule, both)
            for goal, expected in ((self.title, (both,)), (self.birth, birth)):
                options = dict(self.pool, unit=unit, preserve=[goal])
                report = conflicts.preserving_repairs(**options, withdrawable_assumptions=["B", "A"])
                self.assertFalse(report["truncated"])
                self.assertEqual(report["baseline"], [self.title])
                self.assertEqual(report["withdrawable_assumptions"], ["A", "B"])
                self.assertEqual(report["repairs"], expected)
                self.assertEqual({frozenset(e + r + a) for e, r, a in report["repairs"]},
                                 oracle[goal])
                fixed = conflicts.preserving_repairs(**options)
                self.assertEqual(fixed, conflicts.preserving_repairs(
                    **options, withdrawable_assumptions=[]))
                self.assertNotIn("withdrawable_assumptions", fixed)
                self.assertEqual(fixed["repairs"], tuple((e, r) for e, r, a in expected if not a))
                only_a = conflicts.preserving_repairs(**options, withdrawable_assumptions=["A"])
                self.assertEqual(only_a["repairs"], tuple(row for row in expected if not row[2]))

    def test_omissions_and_limits(self):
        with self.assertRaises(ValueError):
            conflicts.preserving_repairs(**self.pool, withdrawable_assumptions=["C"])
        for unit in ("passage", "grant"):
            options = dict(self.pool, preserve=[self.birth], unit=unit,
                           withdrawable_assumptions=["A", "B"])
            edited = conflicts.preserving_repairs(**options, omissions=[("431", "god(word)")])
            self.assertEqual(edited["baseline"], [])
            self.assertEqual(edited["repairs"], (((), (), ()),))
            # A trial can restore an omitted grant and share a rule's name.
            restored = conflicts.preserving_repairs(
                **dict(options, assumptions=self.trials + (("title", "god(word)"),),
                       withdrawable_assumptions=["title"]),
                omissions=[("431", "god(word)")])
            self.assertEqual(restored["baseline"], [self.title])
            self.assertEqual(restored["repairs"], (((), (), ("title",)), ((), ("title",), ())))
            full = conflicts.preserving_repairs(**options)
            for budget, count in (("max_requirements", "requirement_checks"),
                                  ("max_combinations", "combination_checks")):
                limit = full[count]
                exact = conflicts.preserving_repairs(**options, **{budget: limit})
                self.assertEqual(exact["repairs"], full["repairs"])
                short = conflicts.preserving_repairs(**options, **{budget: limit - 1})
                self.assertTrue(short["truncated"])
                self.assertIsNone(short["repairs"])


class DocumentaryRepairTests(unittest.TestCase):
    docs = ("431", "Gregory101")
    title = "theotokos(mary)"
    human = "suffered(word,human)"
    identity = ("431", "sameperson(child,word)")
    gregory = ("Gregory101", human)
    omissions = (gregory, ("Gregory101", "!suffered(word,divine)"))

    def setUp(self):
        self.assertIn("preserve_by_document", signature(conflicts.preserving_repairs).parameters)
        self.goals = {doc: (self.title,) for doc in self.docs}
        self.pool = dict(docs=self.docs, assumptions=[("H", "!" + self.human)],
                         withdrawable_assumptions=["H"], rules=["passion"])

    def exhaustive(self, unit, omissions):
        grants = {d: [(p, (d, p if unit == "grant" else locator))
                      for p, locator in DOCS[d].claims.items() if (d, p) not in omissions]
                  for d in self.docs}
        keys = sorted({k for rows in grants.values() for _, k in rows}) + ["H", "passion"]

        def closure(seeds, drop):
            known = set(seeds)
            before = -1
            while len(known) != before:
                before = len(known)
                for name, rule in RULES.items():
                    if name not in drop and known.issuperset(rule.premises):
                        known.add(rule.conclusion)
            return known

        pooled, separate = set(), set()
        checked = 0
        for size in range(len(keys) + 1):
            for row in combinations(keys, size):
                checked += 1
                drop = frozenset(row)
                contexts = [{p for p, k in rows if k not in drop} for rows in grants.values()]
                trials = set() if "H" in drop else {"!" + self.human}
                known = closure(trials.union(*contexts), drop)
                if clashes(known) or self.title not in known:
                    continue
                # Smaller sets have already been checked for both requirements.
                if not any(cut < drop for cut in pooled):
                    pooled.add(drop)
                if all(self.title in closure(context, drop) for context in contexts):
                    if not any(cut < drop for cut in separate):
                        separate.add(drop)
        self.assertEqual(checked, 128 if unit == "passage" else 65536)
        return pooled, separate

    def test_title_survives_in_each_document(self):
        objection = ((), (), ("H",))
        suffering = ("431", "Cyril II, suffering")
        cases = [
            ("passage", (), [objection]),
            ("grant", (), [objection, ((self.gregory,), ("passion",), ()),
                           ((("431", "suffered(child,human)"), self.gregory), (), ())]),
            ("passage", self.omissions, [objection, ((), ("passion",), ()),
                                         ((suffering,), (), ())]),
        ]
        for unit, omitted, expected in cases:
            with self.subTest(unit=unit, omissions=omitted):
                options = dict(self.pool, omissions=omitted, unit=unit)
                pooled = conflicts.preserving_repairs(**options, preserve=[self.title])
                self.assertEqual(pooled, conflicts.preserving_repairs(
                    **options, preserve=[self.title], preserve_by_document={}))
                options["preserve_by_document"] = self.goals
                report = conflicts.preserving_repairs(**options)
                self.assertEqual(report["preserve_by_document"], self.goals)
                self.assertCountEqual(report["repairs"], expected)
                if unit == "passage":
                    self.assertEqual(len(pooled["repairs"]), 4 if omitted else 3)
                else:
                    lost_identity = ((self.identity, self.gregory), (), ())
                    self.assertIn(lost_identity, pooled["repairs"])
                    self.assertNotIn(lost_identity, report["repairs"])
                for result, oracle in zip((pooled, report), self.exhaustive(unit, omitted)):
                    self.assertFalse(result["truncated"])
                    self.assertEqual(result["baseline"], [self.human])
                    self.assertCountEqual([frozenset(e + r + a) for e, r, a in result["repairs"]],
                                          oracle)
                for budget, counter in (("max_requirements", "requirement_checks"),
                                        ("max_combinations", "combination_checks")):
                    limit = report[counter]
                    exact = conflicts.preserving_repairs(**options, **{budget: limit})
                    self.assertEqual(exact["repairs"], report["repairs"])
                    for n in range(limit):
                        short = conflicts.preserving_repairs(**options, **{budget: n})
                        self.assertTrue(short["truncated"])
                        self.assertIsNone(short["repairs"])
                        self.assertLessEqual(short[counter], n)

    def test_documentary_goals_exclude_trials_and_other_documents(self):
        for invalid in ([], {"681": []}, {"431": self.title}, {"431": ["bad"]}):
            with self.assertRaises(ValueError):
                conflicts.preserving_repairs(docs=self.docs, preserve_by_document=invalid)
        options = dict(docs=self.docs, omissions=[self.identity], preserve=[self.title],
                       assumptions=[("T", self.identity[1])])
        for names in ([], ["T"]):
            pooled = conflicts.preserving_repairs(**options, withdrawable_assumptions=names)
            self.assertTrue(pooled["repairs"])
            separate = conflicts.preserving_repairs(
                **options, withdrawable_assumptions=names, preserve_by_document=self.goals)
            self.assertEqual(separate["repairs"], ())
        denial = {"431": [self.title, "!suffered(word,divine)"]}
        self.assertEqual(conflicts.preserving_repairs(
            **self.pool, preserve_by_document=denial, preserve=["!" + self.human],
            omissions=self.omissions, unit="passage")["repairs"], (((), ("passion",), ()),))
