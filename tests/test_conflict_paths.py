"""Compare paired explanations with independently closed subcontexts."""
from collections.abc import Set
from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
from itertools import combinations, product
import json
import unittest
from unittest.mock import patch

from casaubon import conflicts
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.dialogue import close, flip
from casaubon.theory import closure


class ClashRequirementTests(unittest.TestCase):
    query = "suffered(word,human)"
    cross = "crucified(word,human)"
    identity = "sameperson(child,word)"
    child = "suffered(child,human)"

    def setUp(self):
        self.assertTrue(hasattr(conflicts, "clash_requirements"))
        self.trial = [("T", flip(self.query))]

    def test_cyril_pair_and_two_grant_routes(self):
        pool = dict(docs=["Cyril12"], assumptions=self.trial)
        baseline = conflicts.analyze(self.query, **pool, max_checks=4, max_pairs=4)
        row, = baseline["conflicts"]
        pair, = row["pairs"]
        self.assertEqual(pair["query"]["proof"]["document"], "Cyril12")
        self.assertNotIn("families", baseline)
        result = conflicts.clash_requirements(self.query, **pool, rules=["cross"])
        self.assertEqual(result["families"], {
            "grant": (((("Cyril12", self.query),), (), ("T",)),
                      ((("Cyril12", self.cross),), ("cross",), ("T",))),
            "passage": (((("Cyril12", "Twelve Anathemas, 12"),), (), ("T",)),),
        })

    def test_omission_inputs_and_budget(self):
        self.assertIn("omissions", signature(conflicts.clash_requirements).parameters)
        pool = dict(docs=["Cyril12"], assumptions=self.trial, rules=["cross"])
        direct = ("Cyril12", self.query)
        for bad in (None, "Cyril12", direct, [(self.query,)], [("431", self.child)],
                    [("Cyril12", flip(self.query))], [("T", flip(self.query))]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                conflicts.clash_requirements(self.query, **pool, omissions=bad)
        with self.assertRaises(ValueError):
            conflicts.clash_requirements(self.query, docs=["Leo28"], omissions=[("Leo28", self.query)])
        for limit in range(1, 8):
            args = dict(pool, max_checks=limit)
            baseline = conflicts.clash_requirements(self.query, **args)
            self.assertNotIn("omissions", baseline)
            self.assertEqual(conflicts.clash_requirements(self.query, **args, omissions=[]), baseline)
            edited = conflicts.clash_requirements(self.query, **args, omissions=iter([direct, direct]))
            self.assertEqual(edited["omissions"], [direct])
            self.assertEqual(edited["checked"], baseline["checked"])
            self.assertEqual(edited["truncated"], limit < 7)
            if limit < 7:
                self.assertIsNone(edited["families"])
        self.assertEqual(edited["families"], {
            "grant": (((("Cyril12", self.cross),), ("cross",), ("T",)),),
            "passage": (((("Cyril12", "Twelve Anathemas, 12"),), ("cross",), ("T",)),),
        })
        empty = conflicts.clash_requirements(self.query, **pool,
                                             omissions=[direct, ("Cyril12", self.cross)])
        self.assertEqual(empty["families"], dict(grant=(), passage=()))

    def test_cyril_omissions_against_signed_closure(self):
        self.assertIn("omissions", signature(conflicts.clash_requirements).parameters)
        doc = "Cyril12"
        grants = [(doc, self.query), (doc, self.cross)]
        passage = (doc, "Twelve Anathemas, 12")
        for size in range(3):
            for omitted in combinations(grants, size):
                report = conflicts.clash_requirements(self.query, docs=[doc], assumptions=self.trial,
                                                     rules=["cross"], omissions=omitted)
                for unit, evidence in (("grant", grants), ("passage", [passage])):
                    domain = evidence + ["cross", "T"]
                    for bits in product((False, True), repeat=len(domain)):
                        kept = {k for k, bit in zip(domain, bits) if bit}
                        facts = {g[1] for g in grants if g not in omitted
                                 and (g if unit == "grant" else passage) in kept}
                        if "T" in kept:
                            facts.add(flip(self.query))
                        known = closure(facts, {k: r for k, r in RULES.items()
                                                if k != "cross" or k in kept})
                        predicted = any(kept.issuperset(e + r + t)
                                        for e, r, t in report["families"][unit])
                        self.assertEqual(predicted, {self.query, flip(self.query)} <= known,
                                         (unit, omitted, kept))

    def test_gregory_omissions_preserve_direct_title(self):
        self.assertIn("omissions", signature(conflicts.clash_requirements).parameters)
        doc, title = "Gregory101", "theotokos(mary)"
        locator = "Ep. CI, attribution of the passion and the Marian title"
        omitted = [(doc, self.query), (doc, "!suffered(word,divine)")]
        for _, claim in omitted:
            self.assertEqual(DOCS[doc].claims[claim], locator)
        result = conflicts.clash_requirements(title, docs=[doc], assumptions=[("T", flip(title))],
                                              omissions=omitted)
        self.assertEqual(result["families"], {
            "grant": ((((doc, title),), (), ("T",)),),
            "passage": ((((doc, locator),), (), ("T",)),),
        })

    def test_shared_grant_absorbs_larger_joint_requirement(self):
        # Test only. Both signs can follow from crucifixion alone, so
        # pairing the direct suffering grant with this denial is redundant.
        denial = Rule((self.cross,), flip(self.query), "test only")
        with patch.dict(RULES, {"testDenial": denial}):
            result = conflicts.clash_requirements(self.query, docs=["Cyril12"])
        self.assertEqual(result["families"]["grant"], (((("Cyril12", self.cross),), (), ()),))

    def test_pool_against_every_retained_assignment(self):
        rules = {"cross", "passion"}
        docs = ["431", "Cyril12"]
        report = conflicts.clash_requirements(self.query, docs=docs, assumptions=self.trial,
                                             rules=rules)
        grants = [("431", self.identity), ("431", self.child),
                  ("Cyril12", self.query), ("Cyril12", self.cross)]
        for unit, count in (("grant", 3), ("passage", 2)):
            family = report["families"][unit]
            self.assertEqual(len(family), count)

            def key(doc, claim):
                return (doc, claim if unit == "grant" else DOCS[doc].claims[claim])

            self.assertIn((tuple(sorted(key(*g) for g in grants[:2])), ("passion",), ("T",)),
                          family)
            domain = sorted({key(*g) for g in grants}) + ["cross", "passion", "T"]
            for bits in product((False, True), repeat=len(domain)):
                kept = {k for k, bit in zip(domain, bits) if bit}
                facts = {p for d in docs for p in DOCS[d].claims if key(d, p) in kept}
                if "T" in kept:
                    facts.add(flip(self.query))
                known = closure(facts, {r: rule for r, rule in RULES.items()
                                        if r not in rules or r in kept})
                predicted = any(kept.issuperset(e + r + t) for e, r, t in family)
                self.assertEqual(predicted, {self.query, flip(self.query)} <= known, (unit, kept))

    def test_named_alternatives_and_joint_budget(self):
        trials = [("cross", self.cross), ("T", flip(self.query)), ("U", flip(self.query))]
        pool = dict(assumptions=trials, rules=["cross"])
        full = conflicts.clash_requirements(self.query, **pool)
        expected = (((), ("cross",), ("T", "cross")), ((), ("cross",), ("U", "cross")))
        self.assertEqual(full["families"], dict(grant=expected, passage=expected))
        # Four steps, one premise union, then two opposing pairs.
        self.assertEqual(full["checked"], 7)
        for limit in (1, 5, 6, 7):
            result = conflicts.clash_requirements(flip(self.query), **pool, max_checks=limit)
            self.assertLessEqual(result["checked"], limit)
            self.assertEqual(result["truncated"], limit < 7)
            self.assertEqual(result["families"], None if limit < 7 else full["families"])
        alone = conflicts.clash_requirements(self.query, assumptions=self.trial)
        self.assertEqual(alone["families"], dict(grant=(), passage=()))
        for bad in (0, True, -1, 1.5):
            with self.assertRaises(ValueError):
                conflicts.clash_requirements(self.query, **pool, max_checks=bad)
        with self.assertRaises(ValueError):
            conflicts.clash_requirements(self.query, assumptions=self.trial, rules=["unknown"])


class ConflictPathTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("max_pairs", signature(conflicts.analyze).parameters)

    def test_set_rows_rejected_before_graph_or_closure(self):
        class TrialSet(Set):
            def __init__(self, fields):
                self.fields = frozenset(fields)

            def __contains__(self, field):
                return field in self.fields

            def __len__(self):
                return len(self.fields)

            def __iter__(self):
                return iter(self.fields)

        fields = {"union", "fusion"}
        with (patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as graph,
              patch.object(conflicts, "close", wraps=close) as closure):
            for row in (fields, frozenset(fields), TrialSet(fields)):
                for api, args in ((conflicts.analyze, ("fusion",)), (conflicts.repairs, ())):
                    with self.subTest(row=type(row), api=api.__name__):
                        with self.assertRaisesRegex(ValueError, r"ordered \(name, formula\).*tuple or list"):
                            api(*args, docs=["2014"], assumptions=[row], max_checks=4)
                        graph.assert_not_called()
                        closure.assert_not_called()

    def test_cairo_trial_order_determines_repair_baseline(self):
        def inputs(pair):
            return [pair], [list(pair)], [iter(pair)], dict([pair]).items()

        for pair, verdict, baseline in ((("union", "fusion"), "both", ["fusion"]),
                                        (("fusion", "union"), "opposed", [])):
            for rows, fresh in zip(inputs(pair), inputs(pair)):
                with self.subTest(pair=pair, rows=rows):
                    query = conflicts.analyze("fusion", docs={"2014"}, assumptions=rows, max_checks=4)
                    repair = conflicts.repairs(docs={"2014"}, assumptions=fresh, max_checks=1)
                    self.assertEqual(query["full_status"], verdict)
                    self.assertEqual(repair["baseline"], baseline)

    def test_document_collection_and_trial_recovery(self):
        query = "priorabsence(word)"
        trial = [("Yes", query)]
        limits = dict(max_checks=4, max_pairs=1)
        with patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as graph:
            for docs, assumptions in (("325", []), ("", trial), ("325", [None])):
                with self.subTest(docs=docs, assumptions=assumptions):
                    with self.assertRaisesRegex(ValueError, "document keys as collections") as error:
                        conflicts.analyze(query, docs=docs, assumptions=assumptions, **limits)
                    self.assertNotIn("'2'", str(error.exception))
                    graph.assert_not_called()

        for docs in ([], (), iter(())):
            result = conflicts.analyze(query, docs=docs, assumptions=trial, **limits)
            self.assertEqual((result["full_status"], result["checked"]), ("supported", 2))
        for docs in (["325"], ("325",), {"325"}, iter(["325", "325"])):
            result = conflicts.analyze(query, docs=docs, assumptions=iter(trial), **limits)
            self.assertEqual((result["full_status"], result["checked"]), ("both", 4))
            pair, = result["conflicts"][0]["pairs"]
            self.assertEqual(pair["query"]["members"], ["trial:Yes"])
            self.assertEqual(pair["opposite"]["members"], ["doc:325"])

    def test_malformed_members_before_search(self):
        query = "priorabsence(word)"
        cases = [
            (["325", None], [None], "document key.*string"),
            (["325", []], [], "document key.*string"),
            (["325"], [(None, query)], "assumption name"),
            (["325"], [None], "name, formula"),
            (["325"], [("Yes",)], "name, formula"),
            (["325"], [("Yes", query, query)], "name, formula"),
            (["325"], ["AB"], "name, formula"),
            (["325"], [{"Yes": query}], "mapping.items"),
        ]
        with patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as graph:
            for docs, assumptions, message in cases:
                with self.subTest(docs=docs, assumptions=assumptions):
                    with self.assertRaises((TypeError, ValueError)) as error:
                        conflicts.analyze(query, docs=docs, assumptions=assumptions, max_checks=4)
                    self.assertIsInstance(error.exception, ValueError)
                    self.assertRegex(str(error.exception), message)
            graph.assert_not_called()
            result = conflicts.analyze(query, docs=["325"], assumptions=[iter(("Yes", query))],
                                       max_checks=4, max_pairs=1)
            self.assertEqual((result["full_status"], graph.call_count), ("both", 4))

    def test_limit_and_document_errors_on_cli(self):
        query = "priorabsence(word)"
        for bad in (0, -1, True, 1.5):
            with self.assertRaisesRegex(ValueError, "positive integer for --max-checks"):
                conflicts.analyze(query, docs=["325"], max_checks=bad)
        for cap, message in (("0", "positive integer for --max-pairs"), ("1", "Unknown document")):
            output, errors = StringIO(), StringIO()
            with redirect_stdout(output), redirect_stderr(errors), self.assertRaises(SystemExit) as exit:
                conflicts.main([query, "--doc", "Bad", "--max-checks", "4", "--max-pairs", cap])
            self.assertEqual(exit.exception.code, 2)
            self.assertEqual(output.getvalue(), "")
            self.assertIn(message, errors.getvalue())

    def test_paired_grounds_against_closure(self):
        trials = {"Deny": "!theotokos(mary)", "Birth": "born(word,mary,human)"}
        options = dict(docs=["431", "325", "681"], assumptions=trials.items(),
                       explain_pooling=True)
        for query in ("theotokos(mary)", "!theotokos(mary)"):
            for limit in (5, 26, 32):
                default = conflicts.analyze(query, max_checks=limit, **options)
                with patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as graph:
                    report = conflicts.analyze(query, max_checks=limit, max_pairs=2, **options)
                self.assertEqual(graph.call_count, limit)
                self.assertEqual(report.pop("max_pairs"), 2)
                for row in report["conflicts"]:
                    members = row["members"]
                    known = {}
                    for size in range(len(members) + 1):
                        for subset in combinations(members, size):
                            known[subset] = close(
                                [m[4:] for m in subset if m.startswith("doc:")],
                                {trials[m[6:]]: m[6:] for m in subset if m.startswith("trial:")})

                    def minima(sign):
                        good = [s for s in known if sign in known[s]]
                        return [s for s in good if not any(set(t) < set(s) for t in good)]

                    pairs = row.pop("pairs")
                    self.assertFalse(row.pop("pairs_truncated"))
                    self.assertEqual([(tuple(p["query"]["members"]), tuple(p["opposite"]["members"]))
                                      for p in pairs], list(product(minima(query), minima(flip(query)))))
                    for pair in pairs:
                        self.assertEqual(pair["shared_documents"], [])
                        self.assertEqual(pair["shared_urls"], [])
                        for side, sign in (("query", query), ("opposite", flip(query))):
                            self.assertEqual(pair[side]["proof"]["claim"], sign)
                self.assertEqual(report, default)

    def test_distinguish_same_page_and_same_key(self):
        # Synthetic acyclic rules exercise overlap absent from the historical grants.
        docs = ["Cyril12", "431"]
        cross = "crucified(word,human)"
        suffering = "suffered(word,human)"
        extra = {
            "testA": Rule((cross,), "!union", "test only"),
            "testB": Rule((cross, "sameperson(child,word)"), flip(suffering), "test only"),
        }

        def row(q, limit):
            return conflicts.analyze(q, docs=docs, max_checks=4, max_pairs=limit)["conflicts"][0]

        with patch.dict(RULES, extra):
            separate, = row("union", 1)["pairs"]
            self.assertEqual(separate["shared_urls"], [DOCS["431"].url])
            self.assertEqual(separate["shared_documents"], [])
            partial = row(suffering, 1)
            full = row(suffering, 2)
            self.assertTrue(partial["pairs_truncated"])
            self.assertFalse(full["pairs_truncated"])
            self.assertEqual(partial["pairs"], full["pairs"][:1])
            first, second = full["pairs"]
            self.assertEqual(first["shared_documents"], ["431"])
            self.assertEqual(second["shared_documents"], ["Cyril12"])
            self.assertEqual(first["shared_grants"], [first["query"]["proof"]["premises"][0]])
            self.assertEqual(second["shared_grants"], [])
            self.assertEqual(first["shared_urls"], [DOCS["431"].url])
            self.assertEqual(first["query"]["proof"]["rule"], "passion")
            self.assertEqual(second["query"]["proof"]["document"], "Cyril12")
            self.assertEqual(first["opposite"]["members"], ["doc:431", "doc:Cyril12"])

    def test_cli_and_invalid_limits(self):
        args = ["--doc", "325", "--doc", "Arius", "--max-checks", "4", "--max-pairs", "1"]
        query = "priorabsence(word)"
        output = StringIO()
        with redirect_stdout(output):
            conflicts.main([query, *args, "--json"])
        report = json.loads(output.getvalue())
        self.assertEqual(report, conflicts.analyze(query, docs=["325", "Arius"],
                                                   max_checks=4, max_pairs=1))
        pair, = report["conflicts"][0]["pairs"]
        self.assertEqual(pair["query"]["members"], ["doc:Arius"])
        self.assertEqual(pair["opposite"]["members"], ["doc:325"])
        for limit in (5, 6):
            partial = conflicts.analyze(query, docs=["325", "Arius", "381"],
                                        max_checks=limit, max_pairs=1)
            self.assertTrue(partial["truncated"])
            self.assertEqual(partial["conflicts"], [] if limit == 5 else report["conflicts"])
        output = StringIO()
        with redirect_stdout(output):
            conflicts.main([query, *args])
        self.assertIn("Shared URLs: none", output.getvalue())
        self.assertIn("Shared documents: none", output.getvalue())
        for bad in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                conflicts.analyze(query, docs=["325"], max_checks=2, max_pairs=bad)
        with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as error:
            conflicts.main(["--repairs", *args])
        self.assertEqual(error.exception.code, 2)
