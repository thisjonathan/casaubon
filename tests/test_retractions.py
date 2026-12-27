"""Replay withdrawals independently of the search's relevance filter."""
from importlib.util import find_spec
import inspect
import json
import subprocess
import sys
import unittest

from casaubon.dialogue import close, status
from casaubon.registry import DOCS, ROOT
from casaubon.terms import SortError
from tests.test_sources import invoke


HUMAN = "suffered(word,human)"
TITLE = "theotokos(mary)"
DIVINE = "suffered(word,divine)"
CROSS = "crucified(word,human)"
PRIOR = "!priorabsence(word)"


class RetractionTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.retractions"), "missing withdrawal search")
        from casaubon import retractions
        self.assertTrue(callable(getattr(retractions, "analyze", None)))
        self.analyze = retractions.analyze

    def test_phrase_requires_a_typed_formula(self):
        with self.assertRaises(SortError) as raised:
            self.analyze("God suffered", docs=["Leo28"])
        error = raised.exception
        self.assertEqual((error.code, error.value), ("syntax", "God suffered"))
        self.assertIn("signed typed formula", str(error))
        self.assertNotIn("registered phrase", str(error))
        for formula in (HUMAN, DIVINE):
            self.assertIn(formula, str(error))

    def test_wrong_sort_keeps_argument_details(self):
        with self.assertRaises(SortError) as raised:
            self.analyze("suffered(word,mary)", docs=["Leo28"])
        error = raised.exception
        self.assertEqual((error.code, error.head, error.position), ("wrong_sort", "suffered", 2))
        self.assertEqual((error.expected, error.actual, error.value), ("Nature", "Person", "mary"))
        self.assertEqual(str(error), "suffered argument 2 needs Nature, got mary (Person).")

    def test_phrase_and_document_recovery(self):
        command = [sys.executable, "-B", "-m", "casaubon.retractions"]
        for mode in ([], ["--json"]):
            for query, extra, diagnostic in (
                ("God suffered", [], "signed typed formula"),
                ("God suffered", ["--doc", "leo28"], "signed typed formula"),
                (HUMAN, ["--doc", "leo28"], "Unknown document 'leo28'"),
            ):
                with self.subTest(mode=mode, query=query, extra=extra):
                    result = subprocess.run(
                        [*command, query, "--doc", "Leo28", *extra, *mode],
                        cwd=ROOT, capture_output=True, encoding="utf-8")
                    self.assertEqual((result.returncode, result.stdout), (2, ""))
                    self.assertIn(diagnostic, result.stderr)
                    self.assertNotIn("registered phrase", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)
                    if query != HUMAN:
                        self.assertNotIn("Unknown document", result.stderr)
                        for formula in (HUMAN, DIVINE):
                            self.assertIn(formula, result.stderr)

        args = ("-B", "-m", "casaubon.retractions", HUMAN, "--doc", "Leo28", "--max-checks", "1")
        text = invoke(*args)
        self.assertIn("Baseline: SUPPORTED", text)
        self.assertIn("Hypothetically withdraw [1] → OPEN", text)
        report = json.loads(invoke(*args, "--json"))
        self.assertEqual((report["baseline"], report["checked"], report["truncated"]),
                         ("supported", 1, False))
        self.assertEqual(report["solutions"], [dict(remove=report["eligible"], status="open")])

    def test_guide_distinguishes_the_two_suffering_queries(self):
        guide = (ROOT / "docs/retractions/README.md").read_text(encoding="utf-8")
        self.assertIn("suffered(word,divine)", guide)
        self.assertEqual(self.analyze("suffered(word,divine)", docs=["Leo28"])["baseline"], "open")
        self.assertIn(f"casaubon.retractions '{DIVINE}' --doc Leo28 --max-checks 1", guide)
        report = self.analyze(DIVINE, docs=["Leo28"], max_checks=1)
        self.assertEqual((report["eligible"], report["solutions"]), ([], []))
        self.assertEqual((report["checked"], report["truncated"]), (0, False))
        args = ("-B", "-m", "casaubon.retractions", DIVINE, "--doc", "Leo28", "--max-checks", "1")
        self.assertEqual(json.loads(invoke(*args, "--json")), report)
        text = invoke(*args)
        self.assertIn("Baseline: OPEN", text)
        self.assertIn("No withdrawal changes this verdict.", text)

    def test_leo_excerpt_on_eligible_and_withdrawn_grant(self):
        self.assertIn("excerpts", inspect.signature(self.analyze).parameters)
        report = self.analyze(HUMAN, docs=["Leo28"], max_checks=1, excerpts=True)
        grant = dict(document="Leo28", claim=CROSS, url=DOCS["Leo28"].url,
                     locator="Letter 28 to Flavian, V, opening paragraph",
                     excerpts=[dict(id="leo-cross", language="la",
                                    work="Leo I, Epistola ad Flavianum",
                                    locator="V, opening paragraph")])
        self.assertEqual(report["eligible"], [grant])
        self.assertEqual(report["solutions"], [dict(remove=[grant], status="open")])
        self.assertEqual((report["baseline"], report["checked"], report["truncated"]),
                         ("supported", 1, False))
        args = ("-B", "-m", "casaubon.retractions", HUMAN, "--doc", "Leo28", "--max-checks", "1")
        self.assertIn("leo-cross (la)", invoke(*args, "--excerpts"))
        self.assertEqual(json.loads(invoke(*args, "--excerpts", "--json")), report)
        self.assertNotIn("Excerpts:", invoke(*args))
        guide = (ROOT / "docs/retractions/README.md").read_text(encoding="utf-8")
        self.assertIn("--doc Leo28 --max-checks 1 --excerpts", guide)

    def test_excerpt_coverage_preserves_withdrawals_and_cutoffs(self):
        self.assertIn("excerpts", inspect.signature(self.analyze).parameters)
        docs = ["431", "Cyril12", "Leo28"]
        expected = {"431": [], "Cyril12": ["cyril-cross"], "Leo28": ["leo-cross"]}
        for limit in (0, 29, 31):
            plain = self.analyze(HUMAN, docs=docs, max_checks=limit)
            linked = self.analyze(HUMAN, docs=docs, max_checks=limit, excerpts=True)
            # JSON separates the eligible row from each copy in a solution.
            stripped = json.loads(json.dumps(linked))
            rows = stripped["eligible"] + [g for s in stripped["solutions"] for g in s["remove"]]
            for grant in rows:
                self.assertEqual([r["id"] for r in grant.pop("excerpts")],
                                 expected[grant["document"]])
            self.assertEqual(stripped, plain)
        signed = self.analyze(PRIOR, docs=["325", "Arius"], excerpts=True)
        self.assertEqual([(g["claim"], g["excerpts"][0]["id"]) for g in signed["eligible"]],
                         [(PRIOR, "nicaea-before"), ("priorabsence(word)", "arius-before")])

    def test_direct_and_independent_routes(self):
        docs = ["Leo28", "431", "Cyril12", "Leo28"]
        result = self.analyze(HUMAN, docs=iter(docs), max_checks=31)
        self.assertEqual(result["baseline"], "supported")
        self.assertEqual(result["documents"], ["431", "Cyril12", "Leo28"])
        self.assertEqual(result["checked"], 31)
        self.assertFalse(result["truncated"])
        common = {("Cyril12", HUMAN), ("Cyril12", CROSS), ("Leo28", CROSS)}
        expected = [common | {("431", p)}
                    for p in ("sameperson(child,word)", "suffered(child,human)")]
        self.assertEqual(len(result["solutions"]), 2)
        for row, removed in zip(result["solutions"], expected):
            self.assertEqual(row["status"], "open")
            self.assertEqual(row["remove"], [
                dict(document=d, claim=p, locator=DOCS[d].claims[p], url=DOCS[d].url)
                for d, p in sorted(removed)])
            # Replay every proper subset, including the loss of either copy alone.
            for mask in range(1 << len(removed)):
                drop = {pair for i, pair in enumerate(sorted(removed)) if mask & (1 << i)}
                survivors = {p: d for d in docs for p in DOCS[d].claims if (d, p) not in drop}
                self.assertEqual(status(close(local=survivors), HUMAN),
                                 "open" if drop == removed else "supported")

    def test_cyril_passage_withdraws_both_routes_at_once(self):
        self.assertIn("passages", inspect.signature(self.analyze).parameters)
        default = self.analyze(HUMAN, docs=["Cyril12"])
        self.assertEqual([g["claim"] for g in default["eligible"]], [CROSS, HUMAN])
        self.assertEqual(default["solutions"], [dict(remove=default["eligible"], status="open")])
        self.assertEqual((default["checked"], default["truncated"]), (3, False))
        grouped = self.analyze(HUMAN, docs=["Cyril12"], passages=True, max_checks=1)
        self.assertEqual((grouped["baseline"], grouped["checked"], grouped["truncated"]),
                         ("supported", 1, False))
        passage = dict(document="Cyril12", locator="Twelve Anathemas, 12",
                       grants=default["eligible"])
        self.assertEqual(grouped["eligible"], [passage])
        self.assertEqual(grouped["solutions"], [dict(remove=[passage], status="open")])

    def test_pooled_passages_and_surviving_denial(self):
        self.assertIn("passages", inspect.signature(self.analyze).parameters)
        docs = ["431", "Cyril12", "Leo28"]
        case = json.loads((ROOT / "sources/04-ephesus/case.json").read_text(encoding="utf-8"))
        groups = {(d, loc): claims for d in docs
                  for loc, claims in case["documents"][d]["passages"].items()}
        suffering = ("431", "Cyril II, suffering")
        union = ("431", "Cyril II, union and birth")
        common = [("Cyril12", "Twelve Anathemas, 12"),
                  ("Leo28", "Letter 28 to Flavian, V, opening paragraph")]
        report = self.analyze(HUMAN, docs=[*reversed(docs), "431"], passages=True,
                              max_checks=15, excerpts=True)
        self.assertEqual((report["baseline"], report["checked"], report["truncated"]),
                         ("supported", 15, False))
        rows = report["eligible"]
        self.assertEqual([(r["document"], r["locator"]) for r in rows],
                         [suffering, union, *common])
        refs = {"431": [], "Cyril12": ["cyril-cross"], "Leo28": ["leo-cross"]}
        for row in rows:
            d, loc = row["document"], row["locator"]
            self.assertEqual([g["claim"] for g in row["grants"]], sorted(groups[d, loc]))
            for grant in row["grants"]:
                self.assertEqual((grant["document"], grant["locator"], grant["url"]),
                                 (d, loc, case["documents"][d]["url"]))
                expected = ["cyril-birth"] if grant["claim"] == "!originates(mary,divine)" else refs[d]
                self.assertEqual([e["id"] for e in grant["excerpts"]], expected)
        self.assertEqual(report["solutions"], [
            dict(remove=[row, *rows[2:]], status="open") for row in rows[:2]])
        self.assertEqual(status(close(docs), DIVINE), "opposed")
        for solution in report["solutions"]:
            removed = {(r["document"], r["locator"]) for r in solution["remove"]}
            surviving = {p: d for (d, loc), claims in groups.items()
                         if (d, loc) not in removed for p in claims}
            known = close(local=surviving)
            self.assertEqual(status(known, HUMAN), solution["status"])
            self.assertEqual(status(known, DIVINE), "open" if suffering in removed else "opposed")

        args = ("-B", "-m", "casaubon.retractions", HUMAN, "--doc", "431", "--doc",
                "Cyril12", "--doc", "Leo28", "--passages", "--excerpts", "--max-checks")
        prefix = self.analyze(HUMAN, docs=docs, passages=True, excerpts=True, max_checks=10)
        self.assertEqual(prefix, dict(report, max_checks=10, checked=10, truncated=True, solutions=[]))
        for result in (prefix, report):
            self.assertEqual(json.loads(invoke(*args, str(result["max_checks"]), "--json")), result)
        text = invoke(*args, "15")
        for fragment in ("Eligible passages", "!" + DIVINE, "leo-cross (la)",
                         "Hypothetically withdraw [1, 3, 4] → OPEN"):
            self.assertIn(fragment, text)

    def test_signed_passage_trials(self):
        self.assertIn("passages", inspect.signature(self.analyze).parameters)
        report = self.analyze(PRIOR, docs=["325", "Arius"], passages=True)
        self.assertEqual((report["baseline"], report["checked"]), ("both", 3))
        self.assertEqual([(s["remove"][0]["document"], s["status"]) for s in report["solutions"]],
                         [("325", "opposed"), ("Arius", "supported")])
        with self.assertRaises(ValueError):
            self.analyze(PRIOR, docs=[], passages="false")

    def test_passage_guide_example(self):
        guide = (ROOT / "docs/retractions/README.md").read_text(encoding="utf-8")
        self.assertIn("--doc 431 --doc Cyril12 --doc Leo28 --passages --max-checks 15", guide)
        self.assertIn("passages=True", guide)

    def test_joint_passion_and_title_grants(self):
        self.assertIn("second_query", inspect.signature(self.analyze).parameters)
        report = self.analyze(HUMAN, second_query=TITLE, docs=["431"], max_checks=15)
        self.assertEqual((report["query"], report["second_query"]), (HUMAN, TITLE))
        self.assertEqual((report["baseline"], report["second_baseline"]), ("supported", "supported"))
        self.assertEqual((report["checked"], report["truncated"]), (15, False))
        rows = report["eligible"]
        self.assertEqual([g["claim"] for g in rows], [
            "born(child,mary,human)", "god(word)", "sameperson(child,word)", "suffered(child,human)"])
        birth, god, identity, suffering = rows
        self.assertEqual(report["solutions"], [
            dict(remove=withdrawal, status="open", second_status="open")
            for withdrawal in ([identity], [birth, suffering], [god, suffering])])
        args = ("-B", "-m", "casaubon.retractions", HUMAN, "--second-query", TITLE,
                "--doc", "431", "--max-checks", "15")
        self.assertEqual(json.loads(invoke(*args, "--json")), report)
        self.assertIn("Hypothetically withdraw [3] → OPEN, OPEN", invoke(*args))

    def test_joint_passion_and_title_passages(self):
        self.assertIn("second_query", inspect.signature(self.analyze).parameters)
        args = ("-B", "-m", "casaubon.retractions", HUMAN, "--second-query", TITLE,
                "--doc", "431", "--passages", "--max-checks")
        for limit in (1, 2, 3):
            report = self.analyze(HUMAN, second_query=TITLE, docs=["431"], passages=True,
                                  max_checks=limit)
            self.assertEqual((report["checked"], report["truncated"]), (limit, limit < 3))
            rows = report["eligible"]
            self.assertEqual([r["locator"] for r in rows],
                             ["Cyril II, suffering", "Cyril II, union and birth"])
            self.assertEqual(report["solutions"], [] if limit == 1 else [
                dict(remove=[rows[1]], status="open", second_status="open")])
            self.assertEqual(json.loads(invoke(*args, str(limit), "--json")), report)

    def test_second_query_signed_routes_and_validation(self):
        self.assertIn("second_query", inspect.signature(self.analyze).parameters)
        docs = ["431", "325", "Arius"]
        report = self.analyze(HUMAN, second_query=PRIOR, docs=docs)
        self.assertEqual((report["baseline"], report["second_baseline"]), ("supported", "both"))
        self.assertEqual([(s["status"], s["second_status"]) for s in report["solutions"]],
                         [("open", "opposed")] * 2 + [("open", "supported")] * 2)
        with self.assertRaisesRegex(SortError, "signed typed formula"):
            self.analyze(HUMAN, second_query="God suffered", docs=docs)
        single = self.analyze(HUMAN, docs=docs)
        self.assertNotIn("second_query", single)
        self.assertNotIn("second_baseline", single)
        self.assertTrue(all("second_status" not in s for s in single["solutions"]))

    def test_joint_guide_example(self):
        guide = (ROOT / "docs/retractions/README.md").read_text(encoding="utf-8")
        self.assertIn(f"--second-query '{TITLE}' --doc 431", guide)
        self.assertIn('second_query="theotokos(mary)"', guide)

    def test_different_minimal_sizes_through_birth_and_title(self):
        report = self.analyze("theotokos(mary)", docs=["431", "Nestorius"], max_checks=15)
        self.assertEqual([[(g["document"], g["claim"]) for g in row["remove"]]
                          for row in report["solutions"]], [
            [("431", "born(child,mary,human)")],
            [("431", "sameperson(child,word)")],
            [("431", "god(word)"), ("Nestorius", "god(word)")],
        ])

    def test_duplicate_and_exact_cutoff(self):
        docs = ["Leo28", "Cyril12"]
        prefix = self.analyze(CROSS, docs=docs, max_checks=2)
        self.assertTrue(prefix["truncated"])
        self.assertEqual(prefix["solutions"], [])
        full = self.analyze(CROSS, docs=docs, max_checks=3)
        self.assertFalse(full["truncated"])
        only, = full["solutions"]
        self.assertEqual([g["document"] for g in only["remove"]], ["Cyril12", "Leo28"])
        self.assertEqual(only["status"], "open")

    def test_both_signed_orientation_and_cli(self):
        args = ("-B", "-m", "casaubon.retractions", PRIOR, "--doc", "Arius", "--doc", "325",
                "--max-checks")
        for limit in range(4):
            report = self.analyze(PRIOR, docs=["325", "Arius"], max_checks=limit)
            self.assertEqual(report["baseline"], "both")
            self.assertEqual(report["checked"], limit)
            self.assertEqual(report["truncated"], limit < 3)
            self.assertEqual([(s["remove"][0]["document"], s["status"])
                              for s in report["solutions"]],
                             [("325", "opposed"), ("Arius", "supported")][:limit])
        self.assertEqual(json.loads(invoke(*args, "3", "--json")), report)
        text = invoke(*args, "1")
        for fragment in ("BOTH", "325", "Closing anathemas §2", PRIOR, "OPPOSED", "TRUNCATED"):
            self.assertIn(fragment, text)
        self.assertIn("error:", invoke(*args, "-1", ok=False))

    def test_open_opposed_and_validation(self):
        empty = self.analyze("fusion", docs=["325"], max_checks=0)
        self.assertEqual((empty["baseline"], empty["checked"], empty["truncated"],
                          empty["solutions"]), ("open", 0, False, []))
        opposed = self.analyze(PRIOR, docs=["Arius"], max_checks=1)
        self.assertEqual(opposed["baseline"], "opposed")
        self.assertEqual(opposed["solutions"][0]["status"], "open")
        for limit in (True, -1, 0.5):
            with self.assertRaises(ValueError):
                self.analyze(PRIOR, docs=[], max_checks=limit)
        for query, docs in [(PRIOR, "325"), (PRIOR, ["325", "seven"]), ("one will", ["681"])]:
            with self.assertRaises(ValueError):
                self.analyze(query, docs=docs, max_checks=0)
        guide = ROOT / "docs/retractions/README.md"
        self.assertTrue(guide.is_file())
        self.assertIn("casaubon.retractions", guide.read_text(encoding="utf-8"))
