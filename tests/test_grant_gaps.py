"""Transcription priorities follow selected proofs in actual judgment contexts."""
import json
import unittest

from casaubon import catalog, coverage, dialogue, registry
from tests.test_sources import invoke


class GrantGapTests(unittest.TestCase):
    def test_document_sets_cannot_choose_a_witness(self):
        passages = catalog.load()
        grant = "count(naturalwills,two)"
        first = (("681",), (), grant, "supported", "trial line 2, B")
        for compare in (False, True):
            for kind in (set, frozenset):
                with self.subTest(compare=compare, kind=kind):
                    bad = (kind(("681", "2014")), (), grant, "supported", "trial line 4, B")
                    with self.assertRaisesRegex(ValueError, "sample 2.*ordered") as caught:
                        coverage.worklist(passages, [first, bad], include_comparisons=compare)
                    self.assertIn(bad[-1], str(caught.exception))

    def test_ordered_documents_credit_the_first_direct_witness(self):
        passages = catalog.load()
        grant = "count(naturalwills,two)"
        for compare in (False, True):
            for docs in (("681", "2014"), ("2014", "681")):
                with self.subTest(compare=compare, docs=docs):
                    sample = (docs, (), grant, "supported", "trial line 2, B")
                    report = coverage.worklist(passages, [sample], include_comparisons=compare)
                    gaps = {r["document"]: r for r in report["worklist"] if r["grant"] == grant}
                    selected, other = (gaps[key] for key in docs)
                    use = dict(sample=1, source=sample[-1], query=grant, verdict="supported")
                    self.assertEqual(selected["routes"], [dict(root=grant, rules=[], uses=[use])])
                    self.assertEqual(selected["alternative_witnesses"], [])
                    self.assertEqual(other["routes"], [])
                    self.assertEqual(other["alternative_witnesses"],
                                     [dict(use, selected_document=docs[0])])

    def test_repeated_documents_keep_only_the_first_occurrence(self):
        passages = catalog.load()
        grant = "count(naturalwills,two)"
        fields = ((), grant, "supported", "trial line 3, B")
        for compare in (False, True):
            for docs, unique in [(("681", "681", "2014"), ("681", "2014")),
                                 (("2014", "681", "2014"), ("2014", "681"))]:
                with self.subTest(compare=compare, docs=docs):
                    report = coverage.worklist(passages, [(docs, *fields)],
                                               include_comparisons=compare)
                    expected = coverage.worklist(passages, [(unique, *fields)],
                                                 include_comparisons=compare)
                    gaps = {r["document"]: r for r in report["worklist"] if r["grant"] == grant}
                    first, second = unique
                    self.assertEqual(gaps[first]["alternative_witnesses"], [])
                    self.assertEqual([a["selected_document"]
                                      for a in gaps[second]["alternative_witnesses"]], [first])
                    if compare:
                        self.assertEqual([r["document"] for r in report["comparisons"]], list(unique))
                    self.assertEqual(report, expected)

    def test_stale_open_cannot_label_a_direct_denial(self):
        passages = catalog.load()
        stale = (("681",), (), "opposition", "open", "trial line 2, A")
        for compare in (False, True):
            with self.subTest(compare=compare):
                with self.assertRaisesRegex(
                    ValueError, "sample 1.*supplied.*open.*derived.*opposed"
                ) as caught:
                    coverage.worklist(passages, [stale], include_comparisons=compare)
                self.assertIn(stale[-1], str(caught.exception))

    def test_sample_errors_in_order_and_recovery(self):
        passages = catalog.load()
        lines = ["use 681", "A ? opposition", "A ? opposition"]
        first, second = dialogue.run(lines, label="trial", quiet=True).samples
        for compare in (False, True):
            for key, query, error in [
                ("68l", "oppositon", "unknown document.*68l"),
                ("681", "oppositon", "query.*oppositon"),
                ("681", "Opposition", "query.*Noncanonical"),
            ]:
                with self.subTest(compare=compare, key=key, query=query):
                    bad = ((key,), (), query, "opposed", second[-1])
                    with self.assertRaises((ValueError, KeyError)) as caught:
                        coverage.worklist(passages, [first, bad], include_comparisons=compare)
                    self.assertIsInstance(caught.exception, ValueError)
                    self.assertRegex(str(caught.exception), "sample 2.*" + error)
                    self.assertIn(second[-1], str(caught.exception))
            with self.subTest(compare=compare, recovered=True):
                report = coverage.worklist(passages, [first, second], include_comparisons=compare)
                row, = [r for r in report["worklist"] if r["judgments"]]
                self.assertEqual((row["document"], row["grant"], row["judgments"]),
                                 ("681", "!opposition", 2))
                self.assertEqual(row["routes"], [dict(root="!opposition", rules=[], uses=[
                    dict(sample=n, source=s[-1], query="opposition", verdict="opposed")
                    for n, s in enumerate((first, second), 1)])])

    def test_opposition_score_depends_on_the_saved_context(self):
        passages = catalog.load()
        for document, verdict, score in [("681", "opposed", (1, 1)), ("none", "open", (0, 0))]:
            samples = dialogue.run([f"use {document}", "A ? opposition"],
                                   label="trial", quiet=True).samples
            self.assertEqual([s[3] for s in samples], [verdict])
            for compare in (False, True):
                with self.subTest(document=document, compare=compare):
                    report = coverage.worklist(passages, samples, include_comparisons=compare)
                    row, = [r for r in report["worklist"]
                            if (r["document"], r["grant"]) == ("681", "!opposition")]
                    self.assertEqual((row["judgments"], row["proof_routes"]), score)

    def test_genuine_open_has_no_selected_route(self):
        samples = dialogue.run(["use none", "A ? opposition", "use 681",
                                "A ? count(personalwills,one)"], quiet=True).samples
        self.assertEqual([s[3] for s in samples], ["open", "open"])
        for compare in (False, True):
            with self.subTest(compare=compare):
                report = coverage.worklist(catalog.load(), samples, include_comparisons=compare)
                self.assertFalse(any(row["routes"] for row in report["worklist"]))

    def test_requested_title_keeps_direct_score(self):
        self.assertTrue(hasattr(coverage, "history_worklist"))
        passages = catalog.load()
        lines = ["use 553", "A by title"]
        samples = dialogue.run(lines, label="trial", quiet=True).samples
        question = ["use 553", "A ? theotokos(mary)"]
        self.assertEqual(samples, dialogue.run(question, label="trial", quiet=True).samples)
        report = coverage.history_worklist(passages, dialogue.iter_history(lines, "trial"))
        text = coverage.format_text(report)
        self.assertEqual(text.count("Requested route · theotokos(mary) · title"), 2)
        self.assertIn("#1 trial line 2, A · SUPPORTED theotokos(mary)", text)
        rows = json.loads(json.dumps(report))["worklist"]
        requested = {(r["document"], r["grant"]): r["requested_routes"]
                     for r in rows if r["requested_routes"]}
        use = dict(sample=1, source="trial line 2, A", query="theotokos(mary)",
                   verdict="supported")
        route = dict(root=use["query"], rules=["title"], uses=[use])
        self.assertEqual(requested, {("553", "born(word,mary,human)"): [route],
                                     ("553", "god(word)"): [route]})
        scores = {r["grant"]: (r["judgments"], r["proof_routes"])
                  for r in rows if r["document"] == "553"}
        self.assertEqual(scores["born(word,mary,human)"], (0, 0))
        self.assertEqual(scores["god(word)"], (0, 0))
        self.assertEqual(scores["theotokos(mary)"], (1, 1))
        for row in report["worklist"]:
            del row["requested_routes"]
        self.assertEqual(report, coverage.worklist(passages, samples))

    def test_only_different_successful_requests_count(self):
        self.assertTrue(hasattr(coverage, "history_worklist"))
        for lines in (["use 553", "A ? theotokos(mary)"],
                      ["use Nestorius", "A by title"], ["use 431", "A by title"]):
            with self.subTest(lines=lines):
                report = coverage.history_worklist(catalog.load(), dialogue.iter_history(lines))
                self.assertFalse(any(r["requested_routes"] for r in report["worklist"]))
                self.assertNotIn("Requested route", coverage.format_text(report))

    def test_requested_denial_after_two_judgments_on_one_line(self):
        self.assertTrue(hasattr(coverage, "history_worklist"))
        lines = ["use 681", "A - mind(word)", "A - count(naturalwills,one)",
                 "A by naturalwillsTwoExcludesOne # explicit", "A by naturalwillsTwoExcludesOne"]
        report = coverage.history_worklist(catalog.load(), dialogue.iter_history(lines))
        row, = [r for r in report["worklist"] if r["requested_routes"]]
        self.assertEqual((row["document"], row["grant"]), ("681", "count(naturalwills,two)"))
        route, = row["requested_routes"]
        self.assertEqual(route["root"], "!count(naturalwills,one)")
        self.assertEqual(route["rules"], ["naturalwillsTwoExcludesOne"])
        self.assertEqual([(u["sample"], u["source"]) for u in route["uses"]],
                         [(4, "session line 4, A"), (5, "session line 5, A")])

    def test_alternatives_are_separate_from_selected_uses(self):
        args = ("-B", "-m", "casaubon.coverage", "--worklist")
        rows = json.loads(invoke(*args, "--json"))["worklist"]
        gaps = {(r["document"], r["grant"]): r for r in rows}
        grant = "count(naturalwills,two)"
        cairo = gaps["2014", grant]
        self.assertIn("alternative_witnesses", cairo)
        self.assertEqual((cairo["judgments"], cairo["proof_routes"], cairo["routes"]),
                         (0, 0, []))
        council = gaps["681", grant]
        self.assertEqual(council["alternative_witnesses"], [])
        direct = next(r for r in council["routes"] if not r["rules"])
        expected = [dict(use, selected_document="681") for use in direct["uses"]
                    if use["source"] in ("07-wills/dialogue.txt line 15, B",
                                         "07-wills/dialogue.txt line 17, A & B")]
        self.assertEqual(len(expected), 2)
        self.assertEqual(cairo["alternative_witnesses"], expected)
        operations = gaps["2014", "count(operations,two)"]
        self.assertEqual(operations["judgments"], 0)
        self.assertEqual(operations["alternative_witnesses"], [])
        text = invoke(*args)
        self.assertIn("Alternative direct witnesses (2)", text)
        self.assertIn(f"#{expected[0]['sample']} 07-wills/dialogue.txt line 15, B · "
                      "selected [681]", text)

    def test_alternative_follows_document_order_even_under_a_rule(self):
        grant = "count(naturalwills,two)"
        for first, second in (("681", "2014"), ("2014", "681")):
            samples = dialogue.run([f"use {first} {second}", f"A ? {grant}",
                                    "A ? count(naturalwills,one)"], quiet=True).samples
            rows = coverage.worklist(catalog.load(), samples)["worklist"]
            gaps = {r["document"]: r for r in rows if r["grant"] == grant}
            self.assertIn("alternative_witnesses", gaps[second])
            self.assertEqual(gaps[first]["judgments"], 2)
            self.assertEqual(gaps[first]["alternative_witnesses"], [])
            self.assertEqual(gaps[second]["judgments"], 0)
            self.assertEqual([(a["sample"], a["selected_document"], a["verdict"])
                              for a in gaps[second]["alternative_witnesses"]],
                             [(1, first, "supported"), (2, first, "opposed")])

    def test_ranked_replay_and_parallel_links(self):
        self.assertTrue(hasattr(coverage, "worklist"))
        args = ("-B", "-m", "casaubon.coverage", "--worklist")
        report = json.loads(invoke(*args, "--json"))
        inventory = coverage.audit(registry.DOCS, catalog.load())
        self.assertEqual({k: report[k] for k in inventory}, inventory)
        gaps = report["worklist"]
        expected = [(doc["key"], g["grant"]) for doc in inventory["documents"]
                    for g in doc["grants"] if not g["count"]]
        keys = [(r["document"], r["grant"]) for r in gaps]
        self.assertCountEqual(keys, expected)
        scores = {}
        for key, row in zip(keys, gaps):
            uses = {u["sample"] for route in row["routes"] for u in route["uses"]}
            scores[key] = (row["judgments"], row["proof_routes"])
            self.assertEqual(scores[key], (len(uses), len(row["routes"])))
        self.assertEqual(keys, sorted(expected, key=scores.get, reverse=True))
        self.assertNotIn(("325", "!created(word)"), keys)
        self.assertEqual(scores["2014", "count(naturalwills,two)"], (0, 0))
        self.assertEqual(scores["681", "count(naturalwills,two)"], (6, 2))
        row = gaps[keys.index(("681", "count(naturalwills,two)"))]
        self.assertEqual(row["locator"], "Exposition, natural volitions and action")
        exclusion, direct = row["routes"]
        self.assertEqual(exclusion["rules"], ["naturalwillsTwoExcludesOne"])
        self.assertEqual(exclusion["root"], "!count(naturalwills,one)")
        self.assertEqual(exclusion["uses"][0]["source"], "07-wills/dialogue.txt line 5, A")
        self.assertEqual(direct["rules"], [])
        self.assertIn("both", [u["verdict"] for u in direct["uses"]])
        text = invoke(*args)
        for part in ("Proof-selection bias", "naturalwillsTwoExcludesOne",
                     "nicaea-son (grc)", "nicaea-latin (la)", "No selected proof"):
            self.assertIn(part, text)
        self.assertIn("Proof-selection bias", report["policy"])

    def test_local_only_and_two_judgments_on_one_line(self):
        self.assertTrue(hasattr(coverage, "worklist"))
        session = dialogue.run(["A + mind(word)", "A ? mind(word)", "use 681",
                                "A - mind(word)"], quiet=True)
        rows = coverage.worklist(catalog.load(), session.samples)["worklist"]
        mind = {r["document"]: r for r in rows if r["grant"] == "mind(word)"}
        self.assertEqual(mind["451"]["judgments"], 0)
        row = mind["681"]
        self.assertEqual((row["judgments"], row["proof_routes"]), (2, 1))
        self.assertEqual([(u["sample"], u["query"], u["verdict"])
                          for u in row["routes"][0]["uses"]],
                         [(3, "!mind(word)", "opposed"), (4, "mind(word)", "both")])

    def test_nested_route(self):
        self.assertTrue(hasattr(coverage, "worklist"))
        samples = dialogue.run(["C uses 431", "C by title"], quiet=True).samples
        rows = coverage.worklist(catalog.load(), samples)["worklist"]
        row = next(r for r in rows if r["document"] == "431"
                   and r["grant"] == "sameperson(child,word)")
        self.assertEqual(row["routes"][0]["rules"], ["title", "birth"])
        self.assertEqual(row["routes"][0]["root"], "theotokos(mary)")
