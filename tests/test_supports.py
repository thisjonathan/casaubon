"""Check document supports independently with forward closure and strict subsets."""
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from importlib.util import find_spec
from inspect import signature
from io import StringIO
import json
import unittest
from unittest.mock import patch

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import close, flip, status
from casaubon.theory import closure
from tests.test_sources import invoke


HUMAN = "suffered(word,human)"
PRIOR = "priorabsence(word)"


class SupportTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.supports"), "missing support search")
        from casaubon import supports
        self.assertTrue(callable(getattr(supports, "analyze", None)))
        self.api = supports

    def replay(self, graph, root, members):
        needed = {root}
        pending = [root]
        while pending:
            claim = pending.pop()
            steps = graph[claim]
            self.assertTrue(steps)
            for step in steps:
                if "document" in step:
                    key = step["document"]
                    self.assertIn(key, members)
                    self.assertEqual(step, dict(document=key, locator=DOCS[key].claims[claim],
                                                url=DOCS[key].url))
                else:
                    rule = RULES[step["rule"]]
                    self.assertEqual(rule.conclusion, claim)
                    self.assertEqual(step["premises"], list(rule.premises))
                    self.assertEqual(step["reason"], rule.reason)
                    for p in rule.premises:
                        if p not in needed:
                            needed.add(p)
                            pending.append(p)
        self.assertEqual(set(graph), needed)

    def exhaustive(self, query, docs, limit):
        pool = sorted(set(docs))
        known = {}
        for mask in range(1 << len(pool)):
            subset = tuple(d for i, d in enumerate(pool) if mask & (1 << i))
            known[subset] = close(subset)
        prefix = sorted(known, key=lambda s: (len(s), s))[:limit]
        with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
            report = self.api.analyze(query, docs=iter(docs), max_checks=limit)
        self.assertEqual([call.args[0] for call in build.call_args_list], prefix)
        self.assertEqual(report["documents"], pool)
        self.assertEqual(report["checked"], len(prefix))
        partial = len(prefix) < len(known)
        self.assertEqual(report["truncated"], partial)
        self.assertEqual(report["full_status"], None if partial else status(known[tuple(pool)], query))
        self.assertEqual(list(report["supports"]), [query, flip(query)])
        for sign, rows in report["supports"].items():
            expected = [s for s in prefix if sign in known[s] and
                        not any(set(t) < set(s) and sign in k for t, k in known.items())]
            self.assertEqual([tuple(r["documents"]) for r in rows], expected)
            for row in rows:
                self.replay(row["graph"], sign, row["documents"])
        return report

    def test_minimal_withdrawals_against_restricted_closure(self):
        self.assertTrue(callable(getattr(self.api, "minimal_withdrawals", None)))
        search = self.api.minimal_withdrawals
        docs = ("Cyril12", "Leo28", "431")
        optional = ("cross", "passion")
        crucified = "crucified(word,human)"
        relevant = [("Cyril12", HUMAN), ("Cyril12", crucified), ("Leo28", crucified),
                    ("431", "sameperson(child,word)"), ("431", "suffered(child,human)")]
        for unit, total, successes, sizes in [
            ("passage", 64, 43, [3] * 6), ("grant", 128, 93, [3] * 3 + [4] * 3)
        ]:
            def key(doc, claim):
                return doc, claim if unit == "grant" else DOCS[doc].claims[claim]

            coordinates = sorted({key(*pair) for pair in relevant}) + list(optional)
            report = search(HUMAN, docs=docs, rules=optional, unit=unit)
            self.assertEqual(report, search(HUMAN, docs=reversed(docs),
                                            rules=["passion", "cross", "cross"], unit=unit))
            self.assertFalse(report["truncated"])
            self.assertEqual(list(report["families"]), [HUMAN, flip(HUMAN)])
            self.assertIsNone(report["families"][flip(HUMAN)])
            rows = report["families"][HUMAN]
            self.assertEqual([len(e) + len(r) for e, r in rows], sizes)
            cuts = [frozenset((*e, *r)) for e, r in rows]
            self.assertEqual(len(set(cuts)), 6)
            wins = set()
            self.assertEqual(1 << len(coordinates), total)
            for mask in range(total):
                lost = frozenset(x for i, x in enumerate(coordinates) if mask & (1 << i))
                grants = {p for doc in docs for p in DOCS[doc].claims if key(doc, p) not in lost}
                known = closure(grants, {k: r for k, r in RULES.items() if k not in lost})
                self.assertNotIn(flip(HUMAN), known)
                self.assertEqual(HUMAN not in known, any(cut <= lost for cut in cuts), lost)
                if HUMAN in known:
                    wins.add(lost)
            self.assertEqual(len(wins), successes)
            for cut, (evidence, rules) in zip(cuts, rows):
                self.assertEqual(evidence, tuple(sorted(cut.difference(optional))))
                self.assertEqual(rules, tuple(sorted(cut.intersection(optional))))
                for member in cut:
                    self.assertIn(cut - {member}, wins)

    def test_minimal_withdrawals_fixed_and_signed(self):
        self.assertTrue(callable(getattr(self.api, "minimal_withdrawals", None)))
        search = self.api.minimal_withdrawals
        denial = flip(HUMAN)
        fixed = search(denial, docs=["Leo28"], local={HUMAN: "trial"}, rules=["cross"])
        self.assertFalse(fixed["truncated"])
        self.assertEqual(fixed["families"], {denial: None, HUMAN: ()})
        both = search(denial, docs=["Leo28"], local={denial: "trial"}, unit="grant")
        self.assertEqual(list(both["families"]), [denial, HUMAN])
        self.assertEqual(both["families"][denial], ())
        self.assertEqual(both["families"][HUMAN], (((("Leo28", "crucified(word,human)"),), ()),))
        conflict = dict(docs=["325", "Arius"], unit="grant")
        complete = search(flip(PRIOR), max_combinations=2, **conflict)
        self.assertEqual(complete["families"], {
            flip(PRIOR): (((("325", flip(PRIOR)),), ()),),
            PRIOR: (((("Arius", PRIOR),), ()),),
        })
        partial = search(flip(PRIOR), max_combinations=1, **conflict)
        self.assertTrue(partial["truncated"])
        self.assertIsNone(partial["families"])
        for options in (dict(max_requirements=True), dict(max_combinations=-1),
                        dict(rules=["missing"]), dict(unit="document")):
            with self.assertRaises(ValueError):
                search(HUMAN, docs=[], **options)

    def test_minimal_withdrawals_bounds(self):
        self.assertTrue(callable(getattr(self.api, "minimal_withdrawals", None)))
        search = self.api.minimal_withdrawals
        for unit, cost in [("passage", 9), ("grant", 13)]:
            options = dict(docs=["431", "Cyril12", "Leo28"], rules=["cross", "passion"],
                           unit=unit, max_requirements=11, max_combinations=cost)
            exact = search(HUMAN, **options)
            self.assertFalse(exact["truncated"])
            self.assertEqual((exact["requirement_checks"], exact["combination_checks"]), (11, cost))
            for name, limit, requirements, combinations in [
                ("max_requirements", 0, 0, 0), ("max_requirements", 10, 9, 0),
                ("max_combinations", 0, 11, 0), ("max_combinations", cost - 1, 11, cost - 6)
            ]:
                partial = search(HUMAN, **{**options, name: limit})
                self.assertTrue(partial["truncated"])
                self.assertIsNone(partial["families"])
                self.assertEqual(partial[name], limit)
                self.assertEqual(partial["requirement_checks"], requirements)
                self.assertEqual(partial["combination_checks"], combinations)

    def test_distinguishing_withdrawals_against_signed_closure(self):
        self.assertTrue(callable(getattr(self.api, "distinguishing_withdrawals", None)))
        search = self.api.distinguishing_withdrawals
        docs = ("Cyril12", "Leo28", "431")
        omitted = ("Cyril12", HUMAN)
        cross = "crucified(word,human)"
        crucifixions = (("Cyril12", cross), ("Leo28", cross))
        premises = (("431", "sameperson(child,word)"), ("431", "suffered(child,human)"))
        optional = ("cross", "passion")
        original = {d: dict(DOCS[d].claims) for d in docs}
        for unit, total in (("passage", 64), ("grant", 128)):
            def key(d, p):
                return d, p if unit == "grant" else original[d][p]

            coordinates = sorted({key(*g) for g in (omitted, *crucifixions, *premises)})
            coordinates.extend(optional)
            self.assertEqual(1 << len(coordinates), total)
            differences = {HUMAN: set(), flip(HUMAN): set()}
            for mask in range(total):
                lost = frozenset(x for i, x in enumerate(coordinates) if mask & (1 << i))
                rules = {k: r for k, r in RULES.items() if k not in lost}
                grants = {(d, p) for d in docs for p in original[d] if key(d, p) not in lost}
                full = closure({p for d, p in grants}, rules)
                short = closure({p for d, p in grants - {omitted}}, rules)
                for sign in differences:
                    if (sign in full) != (sign in short):
                        differences[sign].add(lost)

            for labels in ((), optional):
                report = search(HUMAN, docs=docs, omit=omitted, unit=unit, rules=labels)
                self.assertFalse(report["truncated"])
                self.assertEqual(report, search(HUMAN, docs=reversed(docs), omit=omitted,
                                                unit=unit, rules=reversed(labels)))
                for sign, losses in differences.items():
                    trials = [s for s in losses if labels or s.isdisjoint(optional)]
                    minima = [s for s in trials if not any(t < s for t in trials)]
                    pairs = [(tuple(sorted(s.difference(optional))),
                              tuple(sorted(s.intersection(optional)))) for s in minima]
                    self.assertEqual(report["families"][sign], tuple(sorted(
                        pairs, key=lambda pair: (len(pair[0]) + len(pair[1]), pair))))
                self.assertEqual(report["families"][flip(HUMAN)], ())
                rows = report["families"][HUMAN]
                if unit == "passage":
                    self.assertEqual(rows, (
                        ((), ("cross", "passion")),
                        ((("431", "Cyril II, suffering"),), ("cross",)),
                        ((("431", "Cyril II, union and birth"),), ("cross",)),
                    ) if labels else ())
                elif not labels:
                    self.assertEqual(rows, tuple((tuple(sorted((*crucifixions, p))), ())
                                                 for p in premises))
                else:
                    self.assertEqual(len(rows), 6)
        self.assertEqual(original, {d: DOCS[d].claims for d in docs})

    def test_distinguishing_withdrawals_baseline_local_and_limits(self):
        self.assertTrue(callable(getattr(self.api, "distinguishing_withdrawals", None)))
        search = self.api.distinguishing_withdrawals
        denial = flip(PRIOR)
        options = dict(docs=["325", "Arius"], omit=("325", denial))
        baseline = search(PRIOR, **options)
        self.assertEqual(baseline["families"], {PRIOR: (), denial: (((), ()),)})
        fixed = search(denial, local={denial: "trial"}, **options)
        self.assertEqual(fixed["families"], {denial: (), PRIOR: ()})
        # Omitting a premise can break a two-rule proof. A local copy
        # restores agreement under every passage loss.
        title = "theotokos(mary)"
        identity = "sameperson(child,word)"
        letter = dict(docs=["431"], omit=("431", identity))
        self.assertEqual(search(title, **letter)["families"][title], (((), ()),))
        self.assertEqual(search(title, **letter, local={identity: "trial"})["families"][title], ())
        options = dict(docs=["Leo28", "Cyril12"], omit=("Cyril12", HUMAN), rules=["cross"])
        full = search(flip(HUMAN), **options)
        self.assertEqual(full["families"], {flip(HUMAN): (), HUMAN: (((), ("cross",)),)})
        for budget, count in (("max_requirements", "requirement_checks"),
                              ("max_combinations", "combination_checks")):
            limit = full[count]
            self.assertGreater(limit, 0)
            partial = search(flip(HUMAN), **options, **{budget: limit - 1})
            self.assertTrue(partial["truncated"])
            self.assertIsNone(partial["families"])
            self.assertLess(partial[count], limit)
            self.assertFalse(search(flip(HUMAN), **options, **{budget: limit})["truncated"])
        for invalid in (None, "Leo28", ("Leo28", HUMAN), ("325", denial)):
            with self.assertRaises(ValueError):
                search(HUMAN, docs=["Leo28"], omit=invalid)

    def test_compare_withdrawals_against_independent_closure(self):
        self.assertTrue(callable(getattr(self.api, "compare_withdrawals", None)))
        compare = self.api.compare_withdrawals
        cyril, gregory = ("Cyril12", HUMAN), ("Gregory101", HUMAN)
        crucified = ("Cyril12", "crucified(word,human)")
        leo = ("Leo28", crucified[1])
        docs = (cyril[0], gregory[0])
        options = dict(docs=docs, rules=("cross",), left_omit=[gregory], right_omit=[cyril])
        for unit, total in (("passage", 8), ("grant", 16)):
            def key(doc, claim):
                return doc, claim if unit == "grant" else DOCS[doc].claims[claim]

            keys = sorted({key(*g) for g in (cyril, gregory, crucified)}) + ["cross"]
            self.assertEqual(2 ** len(keys), total)
            expected = {side: {HUMAN: set(), flip(HUMAN): set()}
                        for side in ("left_only", "right_only")}
            for mask in range(total):
                lost = frozenset(k for i, k in enumerate(keys) if mask & (1 << i))
                rules = {k: r for k, r in RULES.items() if k not in lost}
                grants = {(d, p) for d in docs for p in DOCS[d].claims if key(d, p) not in lost}
                left = closure({p for d, p in grants - {gregory}}, rules)
                right = closure({p for d, p in grants - {cyril}}, rules)
                for side, difference in (("left_only", left - right), ("right_only", right - left)):
                    for sign in difference.intersection(expected[side]):
                        expected[side][sign].add(lost)

            report = compare(HUMAN, unit=unit, **options)
            self.assertFalse(report["truncated"])
            families = report["families"]
            for side, signs in expected.items():
                for sign, losses in signs.items():
                    minima = {s for s in losses if not any(t < s for t in losses)}
                    actual = families[side][sign]
                    self.assertEqual({frozenset(e + r) for e, r in actual}, minima)
                    self.assertEqual(actual, tuple(sorted(set(actual),
                                     key=lambda pair: (len(pair[0]) + len(pair[1]), pair))))
                self.assertEqual(families[side][flip(HUMAN)], ())
            if unit == "passage":
                self.assertEqual(families["left_only"][HUMAN], (((key(*gregory),), ("cross",)),))
                self.assertEqual(families["right_only"][HUMAN], (((key(*cyril),), ()),))
            else:
                for side in families:
                    self.assertEqual(len(families[side][HUMAN]), 2)

            swapped = compare(HUMAN, docs=reversed(docs), unit=unit, rules=["cross"],
                              left_omit=[cyril], right_omit=[gregory])
            self.assertEqual(swapped["families"], dict(left_only=families["right_only"],
                                                       right_only=families["left_only"]))
            expanded = dict(options, docs=(*docs, leo[0]), unit=unit)
            shared = compare(HUMAN, **dict(expanded, left_omit=[leo, gregory],
                                           right_omit=[cyril, leo]))
            self.assertEqual(shared["families"], families)
            self.assertEqual(shared, compare(HUMAN, **dict(expanded, left_omit=[gregory, leo, leo],
                                                           right_omit=[leo, cyril])))
            if unit == "grant":
                retained = compare(HUMAN, **expanded)["families"]
                for side in families:
                    evidence_only, with_rule = families[side][HUMAN]
                    self.assertEqual(retained[side][HUMAN], (
                        with_rule, (tuple(sorted((*evidence_only[0], leo))), ())))

    def test_directional_inclusion_against_restricted_closure(self):
        compare = self.api.compare_withdrawals
        doc = "Cyril12"
        direct = (doc, HUMAN)
        crucified = (doc, "crucified(word,human)")
        options = dict(docs=[doc], rules=["cross"], left_omit=[crucified], right_omit=[direct])
        for unit, checks in (("grant", 3), ("passage", 2)):
            def key(grant):
                return grant if unit == "grant" else (doc, DOCS[doc].claims[grant[1]])

            keys = sorted({key(direct), key(crucified)}) + ["cross"]
            trials = {}
            for mask in range(1 << len(keys)):
                lost = frozenset(k for i, k in enumerate(keys) if mask & (1 << i))
                rules = {k: r for k, r in RULES.items() if k not in lost}
                trials[lost] = tuple(closure({g[1]} if key(g) not in lost else set(), rules)
                                     for g in (direct, crucified))

            report = compare(HUMAN, unit=unit, max_requirements=5, max_combinations=checks, **options)
            self.assertFalse(report["truncated"])
            self.assertEqual(report["requirement_checks"], 5)
            self.assertEqual(report["combination_checks"], checks)
            families = report["families"]
            for side in ("left_only", "right_only"):
                for sign in (HUMAN, flip(HUMAN)):
                    valid = {lost for lost, (left, right) in trials.items()
                             if sign in (left - right if side == "left_only" else right - left)}
                    minima = {s for s in valid if not any(t < s for t in valid)}
                    self.assertEqual({frozenset(e + r) for e, r in families[side][sign]}, minima)
            left = (((), ("cross",)),)
            if unit == "grant":
                left += (((crucified,), ()),)
            self.assertEqual(families["left_only"][HUMAN], left)
            self.assertEqual(families["right_only"][HUMAN],
                             (((direct,), ()),) if unit == "grant" else ())
            swapped = compare(flip(HUMAN), unit=unit, max_combinations=checks,
                              **dict(options, left_omit=[direct], right_omit=[crucified]))
            self.assertEqual(swapped["families"], dict(left_only=families["right_only"],
                                                       right_only=families["left_only"]))
            for limits in (dict(max_requirements=4), dict(max_combinations=checks - 1)):
                partial = compare(HUMAN, unit=unit, **options, **limits)
                self.assertTrue(partial["truncated"])
                self.assertIsNone(partial["families"])

    def test_directional_inclusion_with_constraints(self):
        compare = self.api.compare_withdrawals
        denial = flip(PRIOR)
        # Both accounts retain the local premise. Only the right can prove
        # the denial, so no cut of its proof is needed for the left.
        options = dict(docs=["325"], left_omit=[("325", denial)],
                       local={HUMAN: "trial"}, preserve=[HUMAN], absent=[PRIOR])
        report = compare(PRIOR, max_combinations=0, **options)
        self.assertFalse(report["truncated"])
        self.assertEqual(report["families"], {
            "left_only": {PRIOR: (), denial: ()},
            "right_only": {PRIOR: (), denial: (((), ()),)}})
        blocked = compare(PRIOR, **dict(options, absent=[denial]))
        self.assertEqual(blocked["families"]["right_only"][denial], ())

        # Removing crucifixion while keeping a hypothetical local denial
        # leaves direct suffering available only at grant scale.
        crucified = ("Cyril12", "crucified(word,human)")
        options = dict(docs=["Cyril12"], rules=["cross"], left_omit=[crucified],
                       right_omit=[("Cyril12", HUMAN)], local={flip(HUMAN): "trial"},
                       preserve=[flip(HUMAN)], absent=[crucified[1]])
        empty = {HUMAN: (), flip(HUMAN): ()}
        for unit, limit in (("passage", 4), ("grant", 6)):
            report = compare(HUMAN, unit=unit, max_combinations=limit, **options)
            self.assertEqual(report["requirement_checks"], 7)
            losses = (((crucified,), ()),) if unit == "grant" else ()
            self.assertEqual(report["families"], dict(
                left_only={HUMAN: losses, flip(HUMAN): ()}, right_only=empty))

    def test_compare_withdrawals_signed_local_and_shared_limits(self):
        self.assertTrue(callable(getattr(self.api, "compare_withdrawals", None)))
        compare = self.api.compare_withdrawals
        denial = flip(PRIOR)
        options = dict(docs=["325", "Arius"], left_omit=[("325", denial)],
                       right_omit=[("Arius", PRIOR)])
        empty = {PRIOR: (), denial: ()}
        baseline = (((), ()),)
        old = self.api.distinguishing_withdrawals(PRIOR, docs=options["docs"], omit=("325", denial))
        one = compare(PRIOR, docs=options["docs"], right_omit=[("325", denial)])
        self.assertEqual(one["families"], dict(left_only=old["families"], right_only=empty))
        self.assertEqual(compare(PRIOR, **options)["families"], {
            "left_only": {PRIOR: baseline, denial: ()},
            "right_only": {PRIOR: (), denial: baseline}})
        for change in (dict(local={PRIOR: "trial", denial: "trial"}),
                       dict(right_omit=options["left_omit"])):
            self.assertEqual(compare(PRIOR, **dict(options, **change))["families"],
                             dict(left_only=empty, right_only=empty))
        for invalid in ([("325", PRIOR)], [("Cyril12", HUMAN)], [None], None):
            with self.assertRaises(ValueError):
                compare(PRIOR, **dict(options, right_omit=invalid))

        options = dict(docs=["Gregory101", "Cyril12"], rules=["cross"], unit="grant",
                       left_omit=[("Gregory101", HUMAN)], right_omit=[("Cyril12", HUMAN)])
        full = compare(HUMAN, **options)
        for budget, count in (("max_requirements", "requirement_checks"),
                              ("max_combinations", "combination_checks")):
            limit = full[count]
            self.assertGreater(limit, 0)
            partial = compare(HUMAN, **options, **{budget: limit - 1})
            self.assertTrue(partial["truncated"])
            self.assertIsNone(partial["families"])
            self.assertLess(partial[count], limit)
            self.assertEqual(compare(HUMAN, **options, **{budget: limit})["families"],
                             full["families"])

    def test_mandatory_labels_before_cut_products(self):
        compare = self.api.compare_withdrawals
        options = dict(docs=["431", "Cyril12"], right_omit=[("Cyril12", HUMAN)],
                       preserve=["sameperson(child,word)", "!suffered(word,divine)"],
                       rules=["cross"], unit="passage")
        empty = {HUMAN: (), flip(HUMAN): ()}
        for limit in (18, 19):
            report = compare(HUMAN, **options, max_requirements=limit, max_combinations=0)
            self.assertEqual(report["combination_checks"], 0)
            self.assertEqual(report["truncated"], limit == 18)
            self.assertEqual(report["families"], None if limit == 18 else
                             dict(left_only=empty, right_only=empty))
        self.assertEqual(report["requirement_checks"], 19)

        options["docs"].append("Nestorius")
        self.assertTrue(compare(HUMAN, **options, max_combinations=0)["truncated"])
        alternate = compare(HUMAN, **options)
        loss = ((("431", "Cyril II, suffering"),), ("cross",))
        self.assertEqual(alternate["families"], dict(
            left_only={HUMAN: (loss,), flip(HUMAN): ()}, right_only=empty))

    def test_mandatory_winning_permission_forbidden(self):
        # Leo's only proof needs both the passage and permission to use cross.
        options = dict(docs=["Leo28"], rules=["cross"], absent=[HUMAN],
                       left_omit=[("Leo28", "crucified(word,human)")])
        report = self.api.compare_withdrawals(HUMAN, **options, max_combinations=0)
        empty = {HUMAN: (), flip(HUMAN): ()}
        self.assertEqual(report["families"], dict(left_only=empty, right_only=empty))
        self.assertEqual(report["combination_checks"], 0)

    def test_joint_preservation_against_forward_closure(self):
        omitted = ("Cyril12", HUMAN)
        keep = {"sameperson(child,word)", "!suffered(word,divine)"}
        # Only these grants feed the two signs or the preserved claims.
        relevant = keep | {HUMAN, "suffered(child,human)", "crucified(word,human)"}
        for docs in (("431", "Cyril12"), ("431", "Cyril12", "Nestorius")):
            grants = {(d, p) for d in docs for p in DOCS[d].claims}
            for unit in ("passage", "grant"):
                def key(d, p):
                    return d, p if unit == "grant" else DOCS[d].claims[p]

                evidence = sorted({key(d, p) for d, p in grants if p in relevant})
                for labels in (["cross"], ["cross", "passion"]):
                    keys = evidence + labels
                    trials = []
                    for mask in range(1 << len(keys)):
                        lost = frozenset(k for i, k in enumerate(keys) if mask & (1 << i))
                        rules = {k: r for k, r in RULES.items() if k not in lost}
                        kept = {(d, p) for d, p in grants if key(d, p) not in lost}
                        left = closure({p for d, p in kept}, rules)
                        right = closure({p for d, p in kept - {omitted}}, rules)
                        if keep <= left & right:
                            trials.append((lost, left - right, right - left))
                    report = self.api.compare_withdrawals(
                        HUMAN, docs=docs, unit=unit, rules=labels, preserve=keep, right_omit=[omitted])
                    self.assertFalse(report["truncated"])
                    for i, side in enumerate(("left_only", "right_only"), 1):
                        for sign in (HUMAN, flip(HUMAN)):
                            losses = {row[0] for row in trials if sign in row[i]}
                            minima = {s for s in losses if not any(t < s for t in losses)}
                            family = report["families"][side][sign]
                            self.assertEqual({frozenset(e + r) for e, r in family}, minima,
                                             (docs, unit, labels, side, sign))

    def test_preserved_denial_against_signed_closure(self):
        self.assertIn("preserve", signature(self.api.compare_withdrawals).parameters)
        compare = self.api.compare_withdrawals
        docs = ("431", "Cyril12", "Leo28")
        omitted = ("Cyril12", HUMAN)
        denial = "!suffered(word,divine)"
        labels = ("cross", "passion")
        relevant = {HUMAN, denial, "crucified(word,human)", "sameperson(child,word)",
                    "suffered(child,human)"}
        grants = {(d, p) for d in docs for p in DOCS[d].claims}
        for unit, total, counts in (("passage", 64, (3, 2)), ("grant", 256, (6, 6))):
            def key(d, p):
                return d, p if unit == "grant" else DOCS[d].claims[p]

            keys = sorted({key(d, p) for d, p in grants if p in relevant}) + list(labels)
            self.assertEqual(1 << len(keys), total)
            trials = []
            for mask in range(total):
                lost = frozenset(k for i, k in enumerate(keys) if mask & (1 << i))
                rules = {k: r for k, r in RULES.items() if k not in lost}
                kept = {(d, p) for d, p in grants if key(d, p) not in lost}
                left = closure({p for d, p in kept}, rules)
                right = closure({p for d, p in kept - {omitted}}, rules)
                trials.append((lost, left, right))

            options = dict(docs=docs, unit=unit, rules=labels)
            for protected, count in zip(((), (denial,)), counts):
                report = compare(HUMAN, right_omit=[omitted], preserve=protected, **options)
                self.assertFalse(report["truncated"])
                families = report["families"]
                self.assertEqual(len(families["left_only"][HUMAN]), count)
                for side in ("left_only", "right_only"):
                    self.assertEqual(set(families[side]), {HUMAN, flip(HUMAN)})
                    for sign in families[side]:
                        losses = {lost for lost, left, right in trials
                                  if set(protected) <= left & right and
                                  sign in (left - right if side == "left_only" else right - left)}
                        minima = {s for s in losses if not any(t < s for t in losses)}
                        self.assertEqual({frozenset(e + r) for e, r in families[side][sign]}, minima)
                swapped = compare(HUMAN, left_omit=[omitted], preserve=protected, **options)
                self.assertEqual(swapped["families"], dict(left_only=families["right_only"],
                                                          right_only=families["left_only"]))
                if not protected:
                    self.assertEqual(report, compare(HUMAN, right_omit=[omitted], **options))

    def test_preserve_both_accounts_signed_proofs_and_limits(self):
        self.assertIn("preserve", signature(self.api.compare_withdrawals).parameters)
        compare = self.api.compare_withdrawals
        denial = "!suffered(word,divine)"
        options = dict(docs=["431", "Cyril12", "Leo28"], rules=["cross", "passion"],
                       right_omit=[("Cyril12", HUMAN)])
        plain = compare(HUMAN, **options)
        full = compare(HUMAN, preserve=[denial], **options)
        self.assertEqual(full["preserve"], (denial,))
        self.assertEqual(full, compare(HUMAN, preserve=iter([denial, denial]), **options))
        self.assertEqual(full["requirement_checks"], plain["requirement_checks"] + 2)
        self.assertEqual(full["combination_checks"], plain["combination_checks"])
        for budget, count in (("max_requirements", "requirement_checks"),
                              ("max_combinations", "combination_checks")):
            limit = full[count]
            partial = compare(HUMAN, preserve=[denial], **options, **{budget: limit - 1})
            self.assertTrue(partial["truncated"])
            self.assertIsNone(partial["families"])
            exact = compare(HUMAN, preserve=[denial], **options, **{budget: limit})
            self.assertEqual(exact["families"], full["families"])

        empty = {HUMAN: (), flip(HUMAN): ()}
        for protected, change in (([denial, PRIOR], {}), ([HUMAN], {}),
                                  ([denial], dict(left_omit=[("431", denial)])),
                                  ([denial], dict(right_omit=[("Cyril12", HUMAN), ("431", denial)]))):
            report = compare(HUMAN, preserve=protected, **dict(options, **change))
            self.assertEqual(report["families"], dict(left_only=empty, right_only=empty))
        for invalid in (None, denial, [None], ["suffered(divine,human)"]):
            with self.assertRaises(ValueError):
                compare(HUMAN, preserve=invalid, **options)

        # The title depends on the identity passage. A second supplier of
        # the denial lets the suffering passage go instead.
        both = compare(HUMAN, preserve=[denial, "theotokos(mary)"], **options)
        self.assertEqual(both["families"]["left_only"][HUMAN], (((), ("cross", "passion")),))
        alternate = compare(HUMAN, preserve=[denial], local={denial: "trial"}, **options)
        self.assertEqual(alternate["families"], plain["families"])

        # The denial survives BOTH on the left and OPPOSED on the right.
        conflict = compare(PRIOR, docs=["325", "Arius"], right_omit=[("Arius", PRIOR)],
                           preserve=[flip(PRIOR)])
        self.assertEqual(conflict["families"]["left_only"][PRIOR], (((), ()),))

    def test_absent_against_exhaustive_forward_closure(self):
        self.assertIn("absent", signature(self.api.compare_withdrawals).parameters)
        compare = self.api.compare_withdrawals
        cross = "crucified(word,human)"
        anathemas = ("325", "Closing anathemas §2")
        for query, docs, omitted, forbidden, unit, total, expected in (
            (PRIOR, ("Arius", "325"), ("Arius", PRIOR), flip(PRIOR), "passage", 8, anathemas),
            (HUMAN, ("Cyril12",), ("Cyril12", HUMAN), cross, "passage", 2, None),
            (HUMAN, ("Cyril12",), ("Cyril12", HUMAN), cross, "grant", 4, ("Cyril12", cross)),
        ):
            grants = {(d, p) for d in docs for p in DOCS[d].claims}

            def key(d, p):
                return d, p if unit == "grant" else DOCS[d].claims[p]

            keys = sorted({key(*g) for g in grants})
            self.assertEqual(1 << len(keys), total)
            trials = {}
            for mask in range(total):
                lost = frozenset(k for i, k in enumerate(keys) if mask & (1 << i))
                kept = {g for g in grants if key(*g) not in lost}
                trials[lost] = (closure({p for d, p in kept}),
                                closure({p for d, p in kept - {omitted}}))
            if query == PRIOR:
                for lost, verdicts in (((), ("both", "opposed")), ((anathemas,), ("supported", "open"))):
                    self.assertEqual(tuple(status(c, query) for c in trials[frozenset(lost)]), verdicts)

            report = compare(query, docs=docs, unit=unit, right_omit=[omitted], absent=[forbidden])
            self.assertFalse(report["truncated"])
            families = report["families"]
            self.assertEqual(families["left_only"][query], () if expected is None else (((expected,), ()),))
            swapped = compare(query, docs=docs, unit=unit, left_omit=[omitted], absent=[forbidden])
            self.assertEqual(swapped["families"], dict(left_only=families["right_only"],
                                                       right_only=families["left_only"]))
            for side in ("left_only", "right_only"):
                for sign in (query, flip(query)):
                    valid = {lost for lost, (left, right) in trials.items()
                             if forbidden not in left | right and
                             sign in (left - right if side == "left_only" else right - left)}
                    minima = {s for s in valid if not any(t < s for t in valid)}
                    self.assertEqual({frozenset(e + r) for e, r in families[side][sign]}, minima)

    def test_absent_joint_constraints_and_shared_limits(self):
        self.assertIn("absent", signature(self.api.compare_withdrawals).parameters)
        compare = self.api.compare_withdrawals
        denial = flip(PRIOR)
        options = dict(docs=["325", "Arius"], right_omit=[("Arius", PRIOR)])
        plain = compare(PRIOR, **options)
        self.assertNotIn("absent", plain)
        self.assertEqual(plain, compare(PRIOR, absent=[], **options))
        self.assertEqual(plain["families"]["left_only"][PRIOR], (((), ()),))
        empty = {PRIOR: (), denial: ()}
        for change in (dict(preserve=[denial]), dict(local={denial: "fixed"}),
                       dict(absent=[PRIOR, denial])):
            report = compare(PRIOR, **(options | dict(absent=[denial]) | change))
            self.assertEqual(report["families"], dict(left_only=empty, right_only=empty))
        for invalid in (None, denial, [None], ["suffered(divine,human)"]):
            with self.assertRaises(ValueError):
                compare(PRIOR, absent=invalid, **options)

        # A derived sign outside the query graph needs its own cut. Keeping
        # the birth and suffering passages forces all three rule withdrawals.
        derived = compare(HUMAN, docs=["431", "Cyril12"], right_omit=[("Cyril12", HUMAN)],
                          rules=["title", "passion", "cross"], absent=["theotokos(mary)"],
                          preserve=["sameperson(child,word)", "!suffered(word,divine)"])
        self.assertEqual(derived["families"]["left_only"][HUMAN],
                         (((), ("cross", "passion", "title")),))

        # Each side alone supplies one forbidden sign. Both must lose it.
        created = "!created(word)"
        options.update(left_omit=[("325", created)], right_omit=[("Arius", PRIOR), ("325", denial)],
                       preserve=["beforeages(word)"], absent=[denial, created])
        full = compare(PRIOR, **options)
        self.assertEqual(full["absent"], (created, denial))
        self.assertEqual(full, compare(PRIOR, **dict(options, absent=iter([created, denial, created]))))
        pair = (("325", "Closing anathemas §2"), ("325", "Profession §1"))
        self.assertEqual(full["families"], dict(left_only={PRIOR: ((pair, ()),), denial: ()},
                                                right_only=empty))
        for budget, count in (("max_requirements", "requirement_checks"),
                              ("max_combinations", "combination_checks")):
            limit = full[count]
            self.assertGreater(limit, 0)
            partial = compare(PRIOR, **options, **{budget: limit - 1})
            self.assertTrue(partial["truncated"])
            self.assertIsNone(partial["families"])
            self.assertEqual(compare(PRIOR, **options, **{budget: limit})["families"], full["families"])

    def test_supplier_inclusion_two_letters(self):
        self.assertIn("supplier_inclusion", signature(self.api.analyze).parameters)
        query = "theotokos(mary)"
        docs = ["431", "Nestorius"]
        baseline = self.exhaustive(query, docs, 4)
        partial = self.api.analyze(query, docs=docs, max_checks=3, relevant_only=True)
        self.assertTrue(partial["truncated"])
        self.assertIsNone(partial["full_status"])
        self.assertNotIn("certified", partial)
        with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
            report = self.api.analyze(query, docs=docs, max_checks=3, relevant_only=True,
                                      supplier_inclusion=True)
        self.assertEqual([c.args[0] for c in build.call_args_list], [(), ("431",), ("Nestorius",)])
        self.assertEqual(report["checked"], 3)
        self.assertTrue(report["certified"])
        self.assertFalse(report["truncated"])
        self.assertEqual(report["full_status"], "supported")
        self.assertEqual(report["supports"], baseline["supports"])
        self.assertEqual([row["documents"] for row in report["supports"][query]], [["431"]])
        self.assertEqual(report["supports"][flip(query)], [])
        with self.assertRaisesRegex(ValueError, "supplier_inclusion"):
            self.api.analyze(query, docs=docs, max_checks=3, supplier_inclusion=1)

    def test_supplier_inclusion_marian_cli(self):
        self.assertIn("supplier_inclusion", signature(self.api.analyze).parameters)
        query = "theotokos(mary)"
        docs = ["1994", "325", "381", "431", "451", "553", "681", "Gregory101", "Nestorius"]
        baseline = self.exhaustive(query, docs, 512)
        with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
            report = self.api.analyze(query, docs=DOCS, relevant_only=True, max_checks=10,
                                      supplier_inclusion=True)
        self.assertEqual(report["searched_documents"], docs)
        self.assertEqual(build.call_count, 10)
        self.assertEqual(report["checked"], 10)
        self.assertTrue(report["certified"])
        self.assertFalse(report["truncated"])
        self.assertEqual(report["full_status"], "supported")
        self.assertEqual(report["supports"], baseline["supports"])
        self.assertEqual([row["documents"] for row in report["supports"][query]],
                         [["1994"], ["431"], ["451"], ["553"], ["681"], ["Gregory101"]])
        self.assertEqual(report["supports"][flip(query)], [])
        partial = self.api.analyze(query, docs=DOCS, relevant_only=True, max_checks=9,
                                   supplier_inclusion=True)
        self.assertEqual(partial["checked"], 9)
        self.assertTrue(partial["truncated"])
        self.assertFalse(partial["certified"])
        self.assertIsNone(partial["full_status"])
        self.assertEqual(partial["supports"], report["supports"])
        args = ["-B", "-m", "casaubon.supports", query, "--max-checks", "10",
                "--relevant-only", "--supplier-inclusion"]
        for key in DOCS:
            args.extend(["--doc", key])
        self.assertEqual(json.loads(invoke(*args, "--json")), report)
        lines = invoke(*args).splitlines()
        for line in ("Checked 10 subsets (limit 10).", "Completeness certified by supplier inclusion.",
                     "Full pool: SUPPORTED"):
            self.assertIn(line, lines)

    def test_skip_supplier_index_when_certification_cannot_save_checks(self):
        self.assertIn("supplier_inclusion", signature(self.api.analyze).parameters)
        build = self.api.build_graph
        scans = []

        class Graph(dict):
            def __iter__(self):
                scans.append(len(self))
                return super().__iter__()

        # Neither sign occurs, so no proof routes need to be extracted.
        for docs in (["325"], ["325", "Arius"]):
            with self.subTest(docs=docs):
                baseline = self.exhaustive("fusion", docs, 2)
                scans.clear()
                with patch.object(self.api, "build_graph", side_effect=lambda s: Graph(build(s))):
                    report = self.api.analyze("fusion", docs=docs, max_checks=2,
                                              supplier_inclusion=True)
                self.assertEqual(report, dict(baseline, certified=False))
                self.assertEqual(scans, [])

    def test_supplier_inclusion_signed_and_empty(self):
        self.assertIn("supplier_inclusion", signature(self.api.analyze).parameters)
        query = "!" + PRIOR
        docs = ["325", "Arius"]
        baseline = self.exhaustive(query, docs, 4)
        partial = self.api.analyze(query, docs=docs, max_checks=2, supplier_inclusion=True)
        self.assertFalse(partial["certified"])
        self.assertTrue(partial["truncated"])
        self.assertIsNone(partial["full_status"])
        report = self.api.analyze(query, docs=docs, max_checks=3, supplier_inclusion=True)
        self.assertEqual(report, dict(baseline, checked=3, max_checks=3, certified=True))
        self.assertEqual(report["full_status"], "both")
        empty = self.api.analyze(query, docs=[], max_checks=1, supplier_inclusion=True)
        self.assertEqual(empty, dict(self.exhaustive(query, [], 1), certified=False))

    def test_relevant_only_two_checks(self):
        query = "count(personalwills,one)"
        docs = ["1439", "2014"]
        baseline = self.exhaustive(query, docs, 2)
        self.assertTrue(baseline["truncated"])
        self.assertIsNone(baseline["full_status"])
        self.assertNotIn("searched_documents", baseline)
        self.assertNotIn("excluded_documents", baseline)
        complete = self.exhaustive(query, docs, 4)
        self.assertIn("relevant_only", signature(self.api.analyze).parameters)
        with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
            report = self.api.analyze(query, docs=docs, max_checks=2, relevant_only=True)
        self.assertEqual([call.args[0] for call in build.call_args_list], [(), ("2014",)])
        self.assertEqual(report["documents"], docs)
        self.assertEqual(report["searched_documents"], ["2014"])
        self.assertEqual(report["excluded_documents"], ["1439"])
        self.assertEqual(report["checked"], 2)
        self.assertFalse(report["truncated"])
        self.assertEqual(report["full_status"], "supported")
        self.assertEqual([row["documents"] for row in report["supports"][query]], [["2014"]])
        self.assertEqual(report["supports"], complete["supports"])
        args = ("-B", "-m", "casaubon.supports", query, "--doc", "1439", "--doc", "2014",
                "--max-checks", "2", "--relevant-only")
        self.assertEqual(json.loads(invoke(*args, "--json")), report)
        output = invoke(*args)
        for line in ("Pool: 1439, 2014", "Searched: 2014", "Excluded: 1439", "Full pool: SUPPORTED"):
            self.assertIn(line, output.splitlines())

    def test_relevant_only_both_signs_and_alternative_rules(self):
        self.assertIn("relevant_only", signature(self.api.analyze).parameters)
        for query, docs in [("!" + PRIOR, ["325", "Arius"]), (HUMAN, ["431", "Leo28"])]:
            with self.subTest(query=query):
                complete = self.exhaustive(query, docs, 4)
                report = self.api.analyze(query, docs=docs, max_checks=4, relevant_only=True)
                self.assertEqual(report, dict(complete, searched_documents=docs, excluded_documents=[]))
                partial = self.api.analyze(query, docs=docs, max_checks=2, relevant_only=True)
                self.assertTrue(partial["truncated"])
                self.assertIsNone(partial["full_status"])

    def test_relevant_only_recursive_premises(self):
        self.assertIn("relevant_only", signature(self.api.analyze).parameters)
        # Only birth uses the child's birth directly. The title needs its conclusion.
        trials = {"Child": replace(DOCS["431"], claims={"born(child,mary,human)": "trial"}),
                  "Other": replace(DOCS["431"], claims={"sameperson(child,word)": "trial",
                                                       "god(word)": "trial"})}
        query = "theotokos(mary)"
        with patch.dict(DOCS, trials):
            docs = ["Other", "1439", "Child"]
            complete = self.exhaustive(query, docs, 8)
            report = self.api.analyze(query, docs=iter(docs), max_checks=4, relevant_only=True)
            self.assertEqual(report["searched_documents"], ["Child", "Other"])
            self.assertEqual(report["supports"], complete["supports"])
            self.assertEqual(report["full_status"], "supported")
            lone = self.api.analyze(query, docs=["Child"], max_checks=2, relevant_only=True)
            self.assertEqual(lone["searched_documents"], ["Child"])
            self.assertEqual(lone["full_status"], "open")

            self.assertIn("supplier_inclusion", signature(self.api.analyze).parameters)
            prefix = [(), ("Child",), ("Other",), ("Child", "Other")]
            for limit in (3, 4):
                with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
                    result = self.api.analyze(query, docs=docs, max_checks=limit,
                                              relevant_only=True, supplier_inclusion=True)
                self.assertEqual([c.args[0] for c in build.call_args_list], prefix[:limit])
                self.assertFalse(result["certified"])
                self.assertEqual(result["checked"], limit)
                self.assertEqual(result["truncated"], limit == 3)
                self.assertEqual(result["full_status"], None if limit == 3 else "supported")
                self.assertEqual([r["documents"] for r in result["supports"][query]],
                                 [] if limit == 3 else [["Child", "Other"]])
            self.assertEqual(result["supports"], complete["supports"])

    def test_alternative_proofs_and_cli(self):
        docs = ["Leo28", "431", "Cyril12", "Leo28"]
        report = self.exhaustive(HUMAN, docs, 8)
        rows = report["supports"][HUMAN]
        self.assertEqual([r["documents"] for r in rows], [["431"], ["Cyril12"], ["Leo28"]])
        direct, cross = rows[1]["graph"][HUMAN]
        self.assertEqual((direct["document"], cross["rule"]), ("Cyril12", "cross"))
        self.assertIn("supplier_inclusion", signature(self.api.analyze).parameters)
        certified = self.api.analyze(HUMAN, docs=docs, max_checks=4, supplier_inclusion=True)
        self.assertEqual(certified, dict(report, checked=4, max_checks=4, certified=True))
        args = ("-B", "-m", "casaubon.supports", HUMAN, "--doc", "Leo28", "--doc", "431",
                "--doc", "Cyril12", "--max-checks", "8")
        self.assertEqual(json.loads(invoke(*args, "--json")), report)
        output = invoke(*args)
        for phrase in ("SUPPORTED", "passion", "Twelve Anathemas, 12", "cross", DOCS["Leo28"].url):
            self.assertIn(phrase, output)

    def test_survive_rules_against_restricted_closure(self):
        self.assertIn("survive_rules", signature(self.api.analyze).parameters)
        docs = ["431", "Cyril12", "Leo28"]
        rules = {"cross", "passion"}

        def restricted(pool, withheld):
            grants = {p for key in pool for p in DOCS[key].claims}
            return closure(grants, {k: r for k, r in RULES.items() if k not in withheld})

        pair = ("431", "Leo28")
        for rule in rules:
            self.assertIn(HUMAN, restricted(pair, {rule}))
        self.assertNotIn(HUMAN, restricted(pair, rules))
        report = self.api.analyze(HUMAN, docs=docs, max_checks=8, survive_rules=rules)
        rows = report["supports"][HUMAN]
        self.assertEqual([r["documents"] for r in rows], [["Cyril12"], list(pair)])
        self.assertEqual(report["supports"][flip(HUMAN)], [])
        self.assertEqual({s["rule"] for s in rows[1]["graph"][HUMAN]}, rules)
        for row in rows:
            self.replay(row["graph"], HUMAN, row["documents"])
        for mask in range(8):
            pool = {d for i, d in enumerate(docs) if mask & (1 << i)}
            known = restricted(pool, {"cross"}) & restricted(pool, {"passion"})
            result = self.api.analyze(HUMAN, docs=pool, max_checks=8, survive_rules=rules)
            self.assertEqual(result["full_status"], status(known, HUMAN), pool)
            for sign in (HUMAN, flip(HUMAN)):
                expected = [r for r in report["supports"][sign] if set(r["documents"]) <= pool]
                self.assertEqual(bool(expected), sign in known, (pool, sign))
                self.assertEqual(result["supports"][sign], expected)

    def test_survive_rules_budget_and_default(self):
        self.assertIn("survive_rules", signature(self.api.analyze).parameters)
        docs = ["Leo28", "431", "Cyril12"]
        baseline = self.exhaustive(HUMAN, docs, 8)
        self.assertNotIn("survive_rules", baseline)
        self.assertEqual(self.api.analyze(HUMAN, docs=docs, max_checks=8, survive_rules=[]),
                         baseline)
        order = [(), ("431",), ("Cyril12",), ("Leo28",), ("431", "Cyril12"),
                 ("431", "Leo28"), ("Cyril12", "Leo28"), ("431", "Cyril12", "Leo28")]
        for limit in (4, 8):
            with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
                report = self.api.analyze(HUMAN, docs=docs, max_checks=limit,
                                          survive_rules=iter(["passion", "cross", "cross"]),
                                          supplier_inclusion=True)
            self.assertEqual(report["survive_rules"], ["cross", "passion"])
            self.assertEqual([c.args[0] for c in build.call_args_list], order[:limit])
            self.assertEqual(report["checked"], limit)
            self.assertFalse(report["certified"])
            self.assertEqual(report["truncated"], limit == 4)
            self.assertEqual(report["full_status"], None if limit == 4 else "supported")
            self.assertEqual([r["documents"] for r in report["supports"][HUMAN]],
                             [["Cyril12"]] if limit == 4 else [["Cyril12"], ["431", "Leo28"]])

    def test_grant_loss_against_restricted_closure(self):
        self.assertIn("survive_grant_loss", signature(self.api.analyze).parameters)
        docs = ["431", "Cyril12", "Leo28"]
        for rules, minima in [
            ([], [["Cyril12"], ["431", "Leo28"]]),
            (["cross"], [["431", "Cyril12"]]),
            (["passion"], [["Cyril12"]]),
            (["cross", "passion"], [["431", "Cyril12"]]),
        ]:
            options = dict(max_checks=8, survive_grant_loss=True, survive_rules=rules)
            report = self.api.analyze(HUMAN, docs=docs, **options)
            self.assertTrue(report["survive_grant_loss"])
            self.assertNotIn("passage_requirements", report)
            self.assertEqual([r["documents"] for r in report["supports"][HUMAN]], minima)
            self.assertEqual(report["supports"][flip(HUMAN)], [])
            for row in report["supports"][HUMAN]:
                self.replay(row["graph"], HUMAN, row["documents"])
            for mask in range(8):
                pool = {d for i, d in enumerate(docs) if mask & (1 << i)}
                grants = {(d, p) for d in pool for p in DOCS[d].claims}
                known = {HUMAN, flip(HUMAN)}
                for omitted in [None, *rules]:
                    enabled = {k: r for k, r in RULES.items() if k != omitted}
                    for lost in [None, *grants]:
                        remaining = {p for d, p in grants if (d, p) != lost}
                        known.intersection_update(closure(remaining, enabled))
                result = self.api.analyze(HUMAN, docs=pool, **options)
                self.assertFalse(result["truncated"])
                self.assertEqual(result["full_status"], status(known, HUMAN))
                for sign in (HUMAN, flip(HUMAN)):
                    expected = [r for r in report["supports"][sign] if set(r["documents"]) <= pool]
                    self.assertEqual(bool(expected), sign in known, (pool, rules, sign))
                    self.assertEqual(result["supports"][sign], expected)

    def test_grant_loss_limits(self):
        self.assertIn("survive_grant_loss", signature(self.api.analyze).parameters)
        options = dict(docs=["431", "Cyril12", "Leo28"], survive_grant_loss=True,
                       survive_rules=["cross", "passion"], trial_inclusion=True)
        limits = dict(max_checks=2, max_requirements=11, max_unions=52)
        with patch.object(self.api, "minimal_requirements",
                          wraps=self.api.minimal_requirements) as requirements:
            exact = self.api.analyze(flip(HUMAN), **options, **limits)
        requirements.assert_called_once()
        self.assertEqual(requirements.call_args.kwargs["unit"], "grant")
        self.assertEqual((exact["checked"], exact["requirement_checks"], exact["union_checks"]),
                         (2, 11, 52))
        self.assertFalse(exact["certified"])
        self.assertFalse(exact["truncated"])
        self.assertEqual(exact["full_status"], "opposed")
        self.assertEqual([r["documents"] for r in exact["supports"][HUMAN]], [["431", "Cyril12"]])
        for name in limits:
            with self.subTest(name=name):
                bounds = dict(limits)
                bounds[name] -= 1
                result = self.api.analyze(flip(HUMAN), **options, **bounds)
                self.assertTrue(result["truncated"])
                self.assertIsNone(result["full_status"])
                self.assertEqual(result["supports"], {flip(HUMAN): [], HUMAN: []})

    def test_grant_loss_options_and_denial(self):
        params = signature(self.api.analyze).parameters
        self.assertIn("survive_grant_loss", params)
        option = params["survive_grant_loss"]
        self.assertIs(option.default, False)
        self.assertEqual(option.kind, option.KEYWORD_ONLY)
        options = dict(docs=["325", "381"], max_checks=4)
        query = "!created(word)"
        ordinary = self.api.analyze(query, **options)
        self.assertNotIn("survive_grant_loss", ordinary)
        self.assertEqual(self.api.analyze(query, survive_grant_loss=False, **options), ordinary)
        with self.assertRaisesRegex(ValueError, "survive_grant_loss"):
            self.api.analyze(query, survive_grant_loss=1, **options)
        with self.assertRaises(ValueError):
            self.api.analyze(query, survive_grant_loss=True, survive_passage_loss=True, **options)
        result = self.api.analyze(query, survive_grant_loss=True, **options)
        self.assertEqual([r["documents"] for r in result["supports"][query]], [["325", "381"]])
        self.assertEqual(result["full_status"], "supported")

    def test_passage_loss_against_restricted_closure(self):
        self.assertIn("survive_passage_loss", signature(self.api.analyze).parameters)
        docs = ["431", "Cyril12", "Leo28"]
        pairs = [["431", "Cyril12"], ["431", "Leo28"], ["Cyril12", "Leo28"]]
        for rules, minima in [([], pairs), (["cross", "passion"], [docs])]:
            options = dict(max_checks=8, survive_passage_loss=True, survive_rules=rules)
            report = self.api.analyze(HUMAN, docs=reversed(docs), **options)
            self.assertTrue(report["survive_passage_loss"])
            rows = report["supports"][HUMAN]
            self.assertEqual([r["documents"] for r in rows], minima)
            self.assertEqual(report["supports"][flip(HUMAN)], [])
            for row in rows:
                self.replay(row["graph"], HUMAN, row["documents"])
            for mask in range(8):
                pool = {d for i, d in enumerate(docs) if mask & (1 << i)}
                grants = [((d, loc), p) for d in pool for p, loc in DOCS[d].claims.items()]
                known = set(close(pool))
                for omitted in [None, *rules]:
                    enabled = {k: r for k, r in RULES.items() if k != omitted}
                    for lost in {None, *(key for key, _ in grants)}:
                        remaining = {p for key, p in grants if key != lost}
                        known.intersection_update(closure(remaining, enabled))
                result = self.api.analyze(HUMAN, docs=pool, **options)
                self.assertEqual(result["full_status"], status(known, HUMAN))
                for sign in (HUMAN, flip(HUMAN)):
                    expected = [r for r in report["supports"][sign] if set(r["documents"]) <= pool]
                    self.assertEqual(bool(expected), sign in known, (pool, rules, sign))
                    self.assertEqual(result["supports"][sign], expected)

    def test_passage_loss_budget_and_shortcuts(self):
        self.assertIn("survive_passage_loss", signature(self.api.analyze).parameters)
        docs = ["431", "Cyril12", "Leo28"]
        query = flip(HUMAN)
        for rules in ([], ["cross", "passion"]):
            options = dict(docs=docs, survive_rules=rules, supplier_inclusion=True,
                           trial_inclusion=True)
            ordinary = self.api.analyze(query, max_checks=8, **options)
            self.assertNotIn("survive_passage_loss", ordinary)
            self.assertEqual(self.api.analyze(query, max_checks=8, survive_passage_loss=False,
                                              **options), ordinary)
            for limit in (7, 8):
                with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
                    result = self.api.analyze(query, max_checks=limit, survive_passage_loss=True,
                                              **options)
                self.assertEqual(build.call_count, limit)
                self.assertEqual(result["checked"], limit)
                self.assertFalse(result["certified"])
                self.assertEqual(result["truncated"], limit == 7)
                self.assertEqual(result["full_status"], None if limit == 7 else "opposed")
                self.assertEqual(list(result["supports"]), [query, HUMAN])
                self.assertEqual(result["supports"][query], [])
                self.assertEqual(len(result["supports"][HUMAN]), limit - 7 if rules else 3)

    def test_passage_loss_groups_by_document_and_locator(self):
        self.assertIn("survive_passage_loss", signature(self.api.analyze).parameters)
        with self.assertRaisesRegex(ValueError, "survive_passage_loss"):
            self.api.analyze(HUMAN, docs=[], max_checks=1, survive_passage_loss=1)
        # Distinguish different passages in one document and identical
        # locator strings in different documents, even for a signed denial.
        denial = flip(HUMAN)
        trials = {
            "Split": replace(DOCS["Cyril12"], claims={HUMAN: "a", "crucified(word,human)": "b"}),
            "First": replace(DOCS["431"], claims={denial: "a"}),
            "Second": replace(DOCS["431"], claims={denial: "a"}),
        }
        with patch.dict(DOCS, trials):
            result = self.api.analyze(denial, docs=trials, max_checks=8, survive_passage_loss=True)
        self.assertEqual(result["full_status"], "both")
        self.assertEqual([r["documents"] for r in result["supports"][denial]], [["First", "Second"]])
        self.assertEqual([r["documents"] for r in result["supports"][HUMAN]], [["Split"]])

    def test_passage_requirements_all_documents(self):
        self.assertIn("passage_requirements", signature(self.api.analyze).parameters)
        options = dict(survive_passage_loss=True, survive_rules=["cross", "passion"])
        six = ["431", "451", "553", "Cyril12", "Gregory101", "Leo28"]
        baseline = self.api.analyze(HUMAN, docs=six, max_checks=64, **options)
        self.assertEqual(baseline["checked"], 64)
        self.assertFalse(baseline["truncated"])
        self.assertEqual(len(DOCS), 22)
        expected = [
            ["Cyril12", "Gregory101"],
            ["431", "553", "Cyril12"], ["431", "553", "Gregory101"],
            ["431", "Cyril12", "Leo28"], ["431", "Gregory101", "Leo28"],
        ]
        with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
            result = self.api.analyze(HUMAN, docs=DOCS, max_checks=6,
                                      passage_requirements=True, **options)
        self.assertEqual([list(c.args[0]) for c in build.call_args_list],
                         [sorted(DOCS), *expected])
        self.assertEqual(result["checked"], build.call_count)
        self.assertFalse(result["truncated"])
        self.assertEqual(result["full_status"], "supported")
        self.assertEqual(list(result["supports"]), [HUMAN, flip(HUMAN)])
        self.assertEqual([r["documents"] for r in result["supports"][HUMAN]], expected)
        self.assertEqual(result["supports"][flip(HUMAN)], [])
        self.assertEqual(result["supports"], baseline["supports"])

    def test_passage_requirements_limits(self):
        for name in ("passage_requirements", "max_requirements", "max_unions"):
            self.assertIn(name, signature(self.api.analyze).parameters)
        options = dict(docs=DOCS, survive_rules=["cross", "passion"],
                       survive_passage_loss=True, passage_requirements=True)
        full = self.api.analyze(flip(HUMAN), max_checks=6, **options)
        self.assertEqual(full["full_status"], "opposed")
        self.assertEqual(full["requirement_checks"], 20)
        self.assertEqual(full["union_checks"], 442)
        limits = dict(max_requirements=full["requirement_checks"],
                      max_unions=full["union_checks"], max_checks=6)
        exact = self.api.analyze(flip(HUMAN), **limits, **options)
        self.assertFalse(exact["truncated"])
        self.assertEqual(exact["supports"], full["supports"])
        for name in limits:
            bounds = dict(limits)
            bounds[name] -= 1
            with self.subTest(name=name), patch.object(
                    self.api, "build_graph", wraps=self.api.build_graph) as build:
                result = self.api.analyze(flip(HUMAN), **bounds, **options)
                self.assertTrue(result["truncated"])
                self.assertIsNone(result["full_status"])
                self.assertEqual(result["checked"], build.call_count)
                self.assertEqual(build.call_count, 5 if name == "max_checks" else 1)
                self.assertLessEqual(result["requirement_checks"], bounds["max_requirements"])
                self.assertLessEqual(result["union_checks"], bounds["max_unions"])
                self.assertEqual(result["supports"][HUMAN],
                                 full["supports"][HUMAN][:build.call_count - 1])
        for name in ("max_requirements", "max_unions"):
            for value in (-1, True, 1.5):
                with self.assertRaisesRegex(ValueError, name):
                    self.api.analyze(HUMAN, max_checks=1, **options, **{name: value})
        with self.assertRaisesRegex(ValueError, "passage_requirements"):
            self.api.analyze(HUMAN, docs=[], max_checks=1, passage_requirements=1)

    def test_passage_requirements_split_identity(self):
        self.assertIn("passage_requirements", signature(self.api.analyze).parameters)
        identity = "sameperson(child,word)"
        lost = "Cyril II, union and birth"
        self.assertEqual(DOCS["431"].claims[identity], lost)
        self.assertEqual(DOCS["451"].claims[identity], "Definition, final confession")
        remaining = {p for p, loc in DOCS["431"].claims.items() if loc != lost}
        self.assertNotIn(HUMAN, closure(remaining, RULES))
        self.assertIn(HUMAN, closure(remaining | set(DOCS["451"].claims), RULES))
        # Hypothetically add a second route at the identity locator. It
        # covers loss of the suffering clause, but disappears with identity.
        claims = dict(DOCS["431"].claims)
        claims["crucified(word,human)"] = lost
        options = dict(docs=["451", "431"], survive_passage_loss=True)
        with patch.dict(DOCS, {"431": replace(DOCS["431"], claims=claims)}):
            baseline = self.api.analyze(HUMAN, max_checks=4, **options)
            result = self.api.analyze(HUMAN, max_checks=1, passage_requirements=True, **options)
        self.assertFalse(result["truncated"])
        self.assertEqual(result["checked"], 1)
        self.assertEqual(result["supports"], baseline["supports"])
        self.assertEqual([r["documents"] for r in result["supports"][HUMAN]], [["431", "451"]])

    def test_passage_requirements_shared_signed_minimum(self):
        self.assertIn("passage_requirements", signature(self.api.analyze).parameters)
        denial = flip(HUMAN)
        # Two hypothetical witnesses each supply both signs at one locator.
        doc = replace(DOCS["431"], claims={HUMAN: "a", denial: "a"})
        options = dict(docs=["First", "Second", "451"], survive_passage_loss=True)
        with patch.dict(DOCS, {"First": doc, "Second": doc}):
            baseline = self.api.analyze(denial, max_checks=8, **options)
            with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
                result = self.api.analyze(denial, max_checks=2, passage_requirements=True, **options)
        self.assertEqual(build.call_count, 2)
        self.assertEqual(result["full_status"], "both")
        self.assertEqual(list(result["supports"]), [denial, HUMAN])
        self.assertEqual(result["supports"], baseline["supports"])
        for rows in result["supports"].values():
            self.assertEqual([r["documents"] for r in rows], [["First", "Second"]])

    def test_trial_inclusion_all_documents(self):
        self.assertIn("trial_inclusion", signature(self.api.analyze).parameters)
        rules = ["cross", "passion"]
        five = ["431", "553", "Cyril12", "Gregory101", "Leo28"]
        exhaustive = self.api.analyze(HUMAN, docs=five, max_checks=32, survive_rules=rules)
        self.assertEqual(exhaustive["checked"], 32)
        self.assertEqual(len(DOCS), 22)
        with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
            result = self.api.analyze(HUMAN, docs=DOCS, max_checks=26, survive_rules=rules,
                                      trial_inclusion=True)
        self.assertEqual([c.args[0] for c in build.call_args_list],
                         [()] + [(d,) for d in sorted(DOCS)] +
                         [("431", "553"), ("431", "Leo28"), ("553", "Leo28")])
        self.assertEqual(result["checked"], build.call_count)
        self.assertTrue(result["certified"])
        self.assertFalse(result["truncated"])
        self.assertEqual(result["full_status"], "supported")
        self.assertEqual(result["supports"], exhaustive["supports"])
        self.assertEqual([r["documents"] for r in result["supports"][HUMAN]],
                         [["Cyril12"], ["Gregory101"], ["431", "553"], ["431", "Leo28"]])
        self.assertEqual(result["supports"][flip(HUMAN)], [])

    def test_trial_inclusion_cutoff_and_signed_query(self):
        self.assertIn("trial_inclusion", signature(self.api.analyze).parameters)
        with self.assertRaisesRegex(ValueError, "trial_inclusion"):
            self.api.analyze(HUMAN, docs=[], max_checks=1, trial_inclusion=1)
        docs = ["431", "553", "Leo28"]
        options = dict(docs=docs, supplier_inclusion=True)
        ordinary = self.api.analyze(HUMAN, max_checks=4, **options)
        self.assertEqual(self.api.analyze(HUMAN, max_checks=4, trial_inclusion=True, **options),
                         ordinary)
        options.update(trial_inclusion=True, survive_rules=["passion", "cross", "cross"])
        for limit in (3, 4, 5, 7):
            with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
                result = self.api.analyze(flip(HUMAN), max_checks=limit, **options)
            self.assertEqual(build.call_count, limit)
            self.assertEqual(result["checked"], limit)
            self.assertEqual(result["truncated"], limit < 7)
            self.assertEqual(result["certified"], limit == 7)
            self.assertEqual(result["full_status"], None if limit < 7 else "opposed")
            self.assertEqual([r["documents"] for r in result["supports"][HUMAN]],
                             [["431", "553"], ["431", "Leo28"]][:max(0, limit - 4)])

    def test_trial_inclusion_falls_back_on_split_premises(self):
        self.assertIn("trial_inclusion", signature(self.api.analyze).parameters)
        # Child can use cross alone until it is withdrawn. Only then does
        # passion need a supplier of identity from outside that document.
        docs = {
            "Child": replace(DOCS["431"], claims={"suffered(child,human)": "trial",
                                                  "crucified(word,human)": "trial"}),
            "Identity": replace(DOCS["431"], claims={"sameperson(child,word)": "trial"}),
        }
        with patch.dict(DOCS, docs):
            for rule in ("cross", "passion"):
                single = self.api.analyze(HUMAN, docs=docs, max_checks=3,
                                          survive_rules=[rule], trial_inclusion=True)
                self.assertEqual(single["certified"], rule == "passion")
            options = dict(docs=docs, max_checks=4, survive_rules=["cross", "passion"])
            baseline = self.api.analyze(HUMAN, **options)
            with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
                result = self.api.analyze(HUMAN, trial_inclusion=True, **options)
            self.assertEqual([c.args[0] for c in build.call_args_list],
                             [(), ("Child",), ("Identity",), ("Child", "Identity")])
            self.assertEqual(result, dict(baseline, certified=False))
            self.assertEqual(result["full_status"], "supported")
            self.assertEqual([r["documents"] for r in result["supports"][HUMAN]],
                             [["Child", "Identity"]])

    def test_survive_rules_validation_and_signed_query(self):
        self.assertIn("survive_rules", signature(self.api.analyze).parameters)
        for bad in ("cross", ["unknown"], [1], None):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.api.analyze(HUMAN, docs=[], max_checks=1, survive_rules=bad)
        # A rule below the last step can be indispensable for the opposite sign.
        query = "!theotokos(mary)"
        for rule, verdict in [("birth", "open"), ("cross", "opposed")]:
            report = self.api.analyze(query, docs=["431"], max_checks=2, survive_rules=[rule])
            self.assertEqual(report["full_status"], verdict)
            self.assertEqual(report["supports"][query], [])
            self.assertEqual([r["documents"] for r in report["supports"][flip(query)]],
                             [] if rule == "birth" else [["431"]])

    def test_excerpt_references_on_direct_steps_only(self):
        self.assertIn("excerpts", signature(self.api.analyze).parameters)
        docs = ["431", "Cyril12", "Leo28"]
        baseline = self.exhaustive(HUMAN, docs, 8)
        report = self.api.analyze(HUMAN, docs=docs, max_checks=8, excerpts=True)
        args = ("-B", "-m", "casaubon.supports", HUMAN, "--doc", "431", "--doc",
                "Cyril12", "--doc", "Leo28", "--max-checks", "8")
        self.assertEqual(json.loads(invoke(*args, "--excerpts", "--json")), report)
        output = invoke(*args, "--excerpts")
        self.assertEqual(output.count("no linked excerpt"), 2)
        self.assertEqual(output.count("leo-cross (la)"), 1)
        self.assertEqual(output.count("cyril-cross (grc)"), 2)
        self.assertNotIn("excerpt", invoke(*args))

        crucified = "crucified(word,human)"
        expected = {
            ("431", "sameperson(child,word)"): [],
            ("431", "suffered(child,human)"): [],
            ("Cyril12", HUMAN): ["cyril-cross"],
            ("Cyril12", crucified): ["cyril-cross"],
            ("Leo28", crucified): ["leo-cross"],
        }
        for row in report["supports"][HUMAN]:
            for claim, steps in row["graph"].items():
                for step in steps:
                    if "rule" in step:
                        self.assertNotIn("excerpts", step)
                    else:
                        refs = step.pop("excerpts")
                        self.assertEqual([ref["id"] for ref in refs],
                                         expected.pop((step["document"], claim)))
        self.assertFalse(expected)
        self.assertEqual(report, baseline)

    def test_excerpt_order_and_document_scope_at_cutoff(self):
        self.assertIn("excerpts", signature(self.api.analyze).parameters)
        report = self.api.analyze("created(word)", docs=["381", "325"],
                                  max_checks=3, excerpts=True)
        self.assertTrue(report["truncated"])
        self.assertIsNone(report["full_status"])
        self.assertEqual(report["checked"], 3)
        denial = "!created(word)"
        first, second = report["supports"][denial]
        refs = first["graph"][denial][0]["excerpts"]
        self.assertEqual([(p["id"], p["language"]) for p in refs],
                         [("nicaea-son", "grc"), ("nicaea-latin", "la")])
        self.assertEqual(second["graph"][denial][0]["excerpts"], [])

    def test_hypothetical_split_grants(self):
        # Split 431's identity and suffering into separate trial documents.
        trials = {key: replace(DOCS["431"], claims={p: "hypothetical"})
                  for key, p in [("Identity", "sameperson(child,word)"),
                                 ("Child", "suffered(child,human)")]}
        with patch.dict(DOCS, trials):
            report = self.exhaustive(HUMAN, ["Leo28", *trials], 8)
            self.assertEqual([r["documents"] for r in report["supports"][HUMAN]],
                             [["Leo28"], ["Child", "Identity"]])
            self.assertIn("supplier_inclusion", signature(self.api.analyze).parameters)
            for limit in (4, 5, 8):
                with self.subTest(limit=limit):
                    docs = ["Leo28", *trials]
                    baseline = self.exhaustive(HUMAN, docs, limit)
                    result = self.api.analyze(HUMAN, docs=docs, max_checks=limit,
                                              supplier_inclusion=True)
                    self.assertEqual(result, dict(baseline, certified=False))
                    self.assertEqual(result["truncated"], limit < 8)
                    self.assertEqual(result["supports"][HUMAN],
                                     report["supports"][HUMAN][:1 if limit == 4 else 2])

    def test_opposition_and_cutoffs(self):
        for limit in range(1, 10):
            report = self.exhaustive("!" + PRIOR, ["Arius", "381", "325"], limit)
        self.assertEqual(report["full_status"], "both")
        self.assertEqual(self.exhaustive(PRIOR, ["325"], 2)["full_status"], "opposed")
        self.assertEqual(self.exhaustive("fusion", [], 1)["supports"], {"fusion": [], "!fusion": []})
        self.assertEqual(self.exhaustive("fusion", ["325", "Arius"], 4)["full_status"], "open")
        output = invoke("-B", "-m", "casaubon.supports", PRIOR, "--doc", "325", "--max-checks", "1")
        self.assertIn("TRUNCATED", output)
        self.assertNotIn("OPEN", output)

    def test_boolean_options_before_search(self):
        for key, limit, options, first in [
            ("325", 1, dict(relevant_only="false"), "relevant_only"),
            ("Leo28", 2, dict(excerpts="false"), "excerpts"),
            ("Leo28", 2, dict(excerpts="false", relevant_only="false"), "relevant_only"),
            ("325", 1, dict(relevant_only=0, excerpts=True), "relevant_only"),
            ("Leo28", 2, dict(excerpts=1), "excerpts"),
        ]:
            with (
                self.subTest(options=options),
                patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build,
                patch.object(self.api.catalog, "load", wraps=self.api.catalog.load) as load,
            ):
                with self.assertRaisesRegex(ValueError, first):
                    self.api.analyze(HUMAN, docs=[key], max_checks=limit, **options)
                build.assert_not_called()
                load.assert_not_called()

        report = self.api.analyze(HUMAN, docs=["325"], max_checks=1, relevant_only=False)
        self.assertTrue(report["truncated"])
        self.assertIsNone(report["full_status"])
        filtered = self.api.analyze(HUMAN, docs=["325"], max_checks=1, relevant_only=True)
        self.assertFalse(filtered["truncated"])
        self.assertEqual(filtered["full_status"], "open")

    def test_boolean_errors_allow_silent_retry_with_same_iterator(self):
        for key, limit, option in [("325", 1, "relevant_only"), ("Leo28", 2, "excerpts")]:
            with self.subTest(option=option):
                docs = iter([key])
                with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                    with self.assertRaisesRegex(ValueError, option):
                        self.api.analyze(HUMAN, docs=docs, max_checks=limit, **{option: "false"})
                    report = self.api.analyze(HUMAN, docs=docs, max_checks=limit, **{option: False})
                self.assertEqual((out.getvalue(), err.getvalue()), ("", ""))
                self.assertEqual(report, self.exhaustive(HUMAN, [key], limit))

    def test_validation_before_cutoff(self):
        for bound in (False, True, 0, -1, 1.5):
            with self.assertRaises(ValueError):
                self.api.analyze(PRIOR, docs=["325"], max_checks=bound)
        for query, docs in [(PRIOR, ["325", "seven"]), ("one will", ["681"]),
                            ("mind(icon)", ["431"]), (PRIOR, "325")]:
            with self.assertRaises(ValueError):
                self.api.analyze(query, docs=docs, max_checks=1)
        for args in [(), ("--doc", "325"), ("--max-checks", "1"),
                     ("--doc", "none", "--max-checks", "1")]:
            self.assertIn("error:", invoke("-B", "-m", "casaubon.supports", PRIOR, *args, ok=False))
