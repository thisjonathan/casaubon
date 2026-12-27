from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
import inspect
import io
import json
import os
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import catalog, dialogue, readings
from casaubon.theory import closure


class ReadingPassageTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("with_passages", inspect.signature(readings.reading_table).parameters)

    def cli(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            readings.main(args)
        return output.getvalue()

    def test_flesh_links_only_the_grant_used_in_each_proof(self):
        docs = ["Cyril12", "Leo28"]
        args = ("!God suffered", *docs, "--reading", "flesh")
        table = readings.reading_table(args[0], docs, reading="flesh", with_passages=True)
        self.assertEqual(json.loads(self.cli(*args, "--with-passages", "--json")), table)
        flesh, divine = table["rows"]
        self.assertEqual(flesh["claim"], "!suffered(word,human)")
        self.assertEqual([c["verdict"] for c in flesh["cells"]], ["opposed", "opposed"])
        cyril, leo = (c["proofs"][0] for c in flesh["cells"])
        self.assertEqual(cyril["claim"], "suffered(word,human)")
        self.assertEqual(cyril["premises"], [])
        self.assertTrue(leo["origin"].startswith("cross ·"))
        self.assertNotIn("passages", leo)
        premise, = leo["premises"]
        self.assertEqual(premise["claim"], "crucified(word,human)")
        report = self.cli(*args, "--with-passages")
        sources = {p.id: p for p in catalog.load()}
        for leaf, key in [(cyril, "cyril-cross"), (premise, "leo-cross")]:
            passage, = leaf["passages"]
            self.assertEqual(passage["id"], key)
            for field in ("excerpt", "reading"):
                self.assertEqual(passage[field], getattr(sources[key], field))
                self.assertIn(passage[field], report)
            self.assertEqual(report.count(key), 1)
        self.assertEqual([c["proofs"] for c in divine["cells"]], [[], []])
        del cyril["passages"], premise["passages"]
        with patch.object(catalog, "load", side_effect=AssertionError):
            self.assertEqual(readings.reading_table(args[0], docs, reading="flesh"), table)
            self.assertNotIn("cyril-cross", self.cli(*args))

    def test_catalog_order_and_exact_sign_with_hypothetical_conflict(self):
        source = next(p for p in catalog.load() if p.id == "chalcedon-natures")
        # Hypothetical second transcription and contrary grant, in memory only.
        with patch.object(catalog, "load", return_value=(source, replace(source, id="another"))), \
                patch.dict(dialogue.DOCS["451"].claims, {"fusion": "trial"}):
            table = readings.reading_table("!one nature", "451", with_passages=True)
        cell, = table["rows"][1]["cells"]
        denial, affirmation = cell["proofs"]
        self.assertEqual(cell["verdict"], "both")
        self.assertEqual([p["id"] for p in denial["passages"]], [source.id, "another"])
        self.assertEqual(affirmation["passages"], [])

    def test_unlinked_grant_remains_distinct_from_open(self):
        table = readings.reading_table("one will", "681", with_passages=True)
        natural, personal = (r["cells"][0] for r in table["rows"])
        self.assertEqual(natural["verdict"], "opposed")
        self.assertEqual(natural["proofs"][0]["premises"][0]["passages"], [])
        self.assertEqual(personal, {"document": "681", "verdict": "open", "proofs": []})
        report = self.cli("one will", "681", "--with-passages")
        self.assertEqual(report.count("No linked transcription"), 1)
        self.assertIn("OPEN", report)


class ReadingOmissionTests(unittest.TestCase):
    def setUp(self):
        parameters = inspect.signature(readings.reading_table).parameters
        self.assertIn("omissions", parameters)
        self.assertEqual(parameters["omissions"].kind, inspect.Parameter.KEYWORD_ONLY)
        self.docs = ["Cyril12", "Gregory101"]
        self.event = "suffered(word,human)"
        self.edit = [(key, self.event) for key in self.docs]

    def table(self, **options):
        return readings.reading_table("God suffered", self.docs, direct=True,
                                      with_passages=True, **options)

    def test_retained_crucifixion_and_divine_denial(self):
        table = self.table(omissions=iter(self.edit[::-1] + self.edit))
        self.assertEqual(table["omissions"], self.edit)
        flesh, divine = table["rows"]
        cyril, gregory = flesh["cells"]
        self.assertEqual((cyril["direct_verdict"], cyril["verdict"]), ("open", "supported"))
        proof, = cyril["proofs"]
        self.assertTrue(proof["origin"].startswith("cross ·"))
        self.assertNotIn("passages", proof)
        leaf, = proof["premises"]
        self.assertEqual(leaf["claim"], "crucified(word,human)")
        self.assertTrue(leaf["origin"].startswith("Cyril12 ·"))
        self.assertEqual([p["id"] for p in leaf["passages"]], ["cyril-cross"])
        self.assertEqual(gregory, {"document": "Gregory101", "direct_verdict": "open",
                                   "verdict": "open", "proofs": []})
        denial = divine["cells"][1]
        self.assertEqual((denial["direct_verdict"], denial["verdict"]), ("opposed", "opposed"))
        self.assertEqual(denial["proofs"][0]["passages"][0]["id"], "gregory-passion")
        whole = self.table(omissions=self.edit + [("Cyril12", "crucified(word,human)"),
                                                  ("Gregory101", "!suffered(word,divine)")])
        for row in whole["rows"]:
            for cell in row["cells"]:
                self.assertEqual((cell["direct_verdict"], cell["verdict"], cell["proofs"]),
                                 ("open", "open", []))

    def test_local_restoration_cannot_borrow_a_passage(self):
        grants = {k: dict(dialogue.DOCS[k].claims) for k in self.docs}
        baseline = self.table()
        cyril, gregory = baseline["rows"][0]["cells"]
        documentary = gregory["proofs"][0]["origin"]
        for options, origin in [({"premise": self.event}, "hypothetical local premise"),
                                ({"local": {self.event: documentary}}, documentary)]:
            trial = self.table(omissions=[self.edit[1]], **options)
            retained, restored = trial["rows"][0]["cells"]
            self.assertEqual(retained, cyril)
            self.assertEqual((restored["direct_verdict"], restored["verdict"]),
                             ("open", "supported"))
            self.assertEqual(restored["proofs"], [
                {"claim": self.event, "origin": origin, "premises": []}])
        self.assertEqual(grants, {k: dialogue.DOCS[k].claims for k in self.docs})
        self.assertEqual(self.table(), baseline)

    def test_empty_and_invalid_omissions(self):
        self.assertEqual(self.table(omissions=[]), self.table())
        for invalid in ["Cyril12", [self.event], [("431", self.event)],
                        [("Cyril12", "!" + self.event)], [("Gregory101", "fusion")]]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.table(omissions=invalid)
        with self.assertRaises(ValueError):
            readings.reading_table("God suffered", "Leo28", omissions=[("Leo28", self.event)])


class ReadingRuleTests(unittest.TestCase):
    def setUp(self):
        parameters = inspect.signature(readings.reading_table).parameters
        self.assertIn("without_rules", parameters)
        self.assertEqual(parameters["without_rules"].kind, inspect.Parameter.KEYWORD_ONLY)
        self.event = "suffered(word,human)"
        self.child = "suffered(child,human)"

    def test_selection_is_local_and_empty_is_unchanged(self):
        rules = list(dialogue.RULES.items())
        args = ("God suffered", ["553", "Cyril12"])
        baseline = readings.reading_table(*args)
        self.assertNotIn("without_rules", baseline)
        self.assertEqual(readings.reading_table(*args, without_rules=[]), baseline)
        for invalid in ("cross", "", ["cross", "unknown"]):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                readings.reading_table(*args, without_rules=invalid)
        trial = readings.reading_table(*args, without_rules=iter(["passion", "cross", "cross"]))
        self.assertEqual(trial["without_rules"], ["cross", "passion"])
        self.assertEqual(list(dialogue.RULES.items()), rules)
        self.assertEqual(readings.reading_table(*args), baseline)

    def test_alternative_proofs_and_joint_loss(self):
        for cut, route in [((), "passion"), (("cross",), "passion"),
                           (("passion",), "cross"), (("cross", "passion"), None)]:
            with self.subTest(cut=cut):
                table = readings.reading_table("God suffered", "553", premise=self.child,
                                               direct=True, with_passages=True, without_rules=cut)
                cell = table["rows"][0]["cells"][0]
                self.assertEqual(cell["direct_verdict"], "open")
                if route is None:
                    self.assertEqual((cell["verdict"], cell["proofs"]), ("open", []))
                    continue
                self.assertEqual(cell["verdict"], "supported")
                proof, = cell["proofs"]
                self.assertTrue(proof["origin"].startswith(route + " ·"))
                if route == "passion":
                    identity, child = proof["premises"]
                    self.assertEqual(identity["origin"], "553 · Anathemas 2–3")
                    self.assertEqual(child, {"claim": self.child, "premises": [],
                                             "origin": "hypothetical local premise"})
                else:
                    cross, = proof["premises"]
                    self.assertEqual(cross["origin"], "553 · Anathema 10")

    def test_cyril_retained_omitted_and_restored(self):
        def flesh(**options):
            table = readings.reading_table("God suffered", "Cyril12", without_rules=["cross"],
                                           direct=True, with_passages=True, **options)
            return table["rows"][0]["cells"][0]

        full = flesh()
        self.assertEqual((full["direct_verdict"], full["verdict"]), ("supported", "supported"))
        proof, = full["proofs"]
        self.assertEqual(proof["passages"][0]["id"], "cyril-cross")
        self.assertEqual(flesh(hypotheses=[self.event]), full)
        edit = [("Cyril12", self.event)]
        self.assertEqual(flesh(omissions=edit), {"document": "Cyril12", "direct_verdict": "open",
                                                "verdict": "open", "proofs": []})
        restored = flesh(omissions=edit, local={self.event: "trial"})
        self.assertEqual((restored["direct_verdict"], restored["verdict"]), ("open", "supported"))
        self.assertEqual(restored["proofs"], [{"claim": self.event, "origin": "trial", "premises": []}])

    def test_signed_question_keeps_only_surviving_sign(self):
        for cut, verdict, signs in [(["passion"], "both", ["!" + self.event, self.event]),
                                    (["cross"], "supported", ["!" + self.event])]:
            table = readings.reading_table("!God suffered", "553", hypotheses=["!" + self.event],
                                           without_rules=cut)
            cell = table["rows"][0]["cells"][0]
            self.assertEqual(cell["verdict"], verdict)
            self.assertEqual([p["claim"] for p in cell["proofs"]], signs)


class ReadingRequirementTests(unittest.TestCase):
    def setUp(self):
        parameters = inspect.signature(readings.reading_table).parameters
        for name in ("requirements", "max_checks"):
            self.assertIn(name, parameters)
            self.assertIs(parameters[name].kind, inspect.Parameter.KEYWORD_ONLY)
        self.event = "suffered(word,human)"
        self.cross = "crucified(word,human)"
        self.edit = [("Cyril12", self.event)]

    def flesh(self, **options):
        table = readings.reading_table("God suffered", "Cyril12", requirements=["cross"],
                                       **options)
        return table["rows"][0]["cells"][0]["requirements"]

    def test_edit_before_passage_minimization(self):
        passage = (("Cyril12", "Twelve Anathemas, 12"),)
        direct = ((("Cyril12", self.event),), ())
        inferred = ((("Cyril12", self.cross),), ("cross",))
        full = self.flesh()["families"]
        self.assertEqual(full[self.event], {"grant": (direct, inferred),
                                            "passage": ((passage, ()),)})
        empty = {"grant": (), "passage": ()}
        self.assertEqual(full["!" + self.event], empty)
        edited = self.flesh(omissions=self.edit)["families"][self.event]
        self.assertEqual(edited, {"grant": (inferred,), "passage": ((passage, ("cross",)),)})
        cut = self.flesh(omissions=self.edit, without_rules=["cross"])
        self.assertEqual(cut["families"][self.event], empty)

    def test_every_cyril_selection_against_signed_closure(self):
        grants = dialogue.DOCS["Cyril12"].claims
        self.assertEqual(set(grants), {self.event, self.cross})
        baseline = self.flesh()["families"]
        for mask in range(4):
            kept = {g for i, g in enumerate(grants) if mask & (1 << i)}
            edit = [("Cyril12", g) for g in grants.keys() - kept]
            for cut in ([], ["cross"]):
                rules = {k: r for k, r in dialogue.RULES.items() if k not in cut}
                known = closure(kept, rules)
                actual = self.flesh(omissions=edit, without_rules=cut)["families"]
                for sign, scales in baseline.items():
                    with self.subTest(kept=kept, cut=cut, sign=sign):
                        fits = any(all(doc == "Cyril12" and g in kept for doc, g in evidence)
                                   and set(labels) <= rules.keys()
                                   for evidence, labels in scales["grant"])
                        self.assertEqual(fits, sign in known)
                        for unit in ("grant", "passage"):
                            self.assertEqual(bool(actual[sign][unit]), sign in known)

    def test_signed_columns_and_fixed_hypotheses(self):
        args = ("!God suffered", ["Cyril12", "Gregory101"])
        ordinary = readings.reading_table(*args)
        table = readings.reading_table(*args, requirements=iter(["cross", "cross"]))
        for row, sign in zip(table["rows"], (self.event, "!suffered(word,divine)"), strict=True):
            cyril, gregory = (cell.pop("requirements")["families"] for cell in row["cells"])
            self.assertEqual(gregory[sign]["grant"], (((("Gregory101", sign),), ()),))
            self.assertEqual(gregory[dialogue.flip(sign)]["grant"], ())
            if sign == self.event:
                self.assertEqual(len(cyril[sign]["grant"]), 2)
            else:
                self.assertEqual(cyril[sign]["grant"], ())
        self.assertEqual(table.pop("requirements")["rules"], ["cross"])
        self.assertEqual(table, ordinary)
        for edit in ([], self.edit):
            trial = readings.reading_table(*args, requirements=[], omissions=edit,
                                           local={self.event: "Cyril12 · Twelve Anathemas, 12"})
            self.assertEqual(trial["requirements"]["fixed_premises"], [self.event])
            for cell in trial["rows"][0]["cells"]:
                routes = cell["requirements"]["families"][self.event]
                self.assertEqual(routes, {"grant": (((), ()),), "passage": (((), ()),)})

    def test_budget_and_unlisted_withdrawal(self):
        full = self.flesh(max_checks=4)
        self.assertEqual((full["checked"], full["truncated"]), (4, False))
        for limit in (0, 3):
            limited = self.flesh(max_checks=limit)
            self.assertEqual(limited, {"checked": limit, "truncated": True, "families": None})
        trial = readings.reading_table("God suffered", ["Cyril12", "Gregory101"],
                                       requirements=[], max_checks=1)
        cyril, gregory = trial["rows"][0]["cells"]
        self.assertEqual(cyril["verdict"], "supported")
        self.assertTrue(cyril["requirements"]["truncated"])
        self.assertFalse(gregory["requirements"]["truncated"])
        args = ("God suffered", "Cyril12")
        cut = readings.reading_table(*args, requirements=[], omissions=self.edit,
                                     without_rules=["cross"])
        cell = cut["rows"][0]["cells"][0]
        self.assertEqual(cell["requirements"]["families"][self.event]["grant"], ())
        for bad in ({"max_checks": True}, {"max_checks": -1}, {"requirements": "cross"},
                    {"requirements": ["unknown"]}):
            with self.assertRaises(ValueError):
                readings.reading_table(*args, **bad)


class ReadingDeltaTests(unittest.TestCase):
    def test_will_keeps_original_occurrences_and_skips_controls(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        questions = ["count(naturalwills,two)", " One   WILL ", "one nature",
                     "!two wills", " One   WILL "]
        left, right = {"will": "natural"}, {"will": "personal"}
        rows = readings.reading_delta(questions, "681", left, right)
        self.assertEqual([(r["position"], r["question"]) for r in rows],
                         [(2, " One   WILL "), (4, "!two wills"), (5, " One   WILL ")])
        self.assertEqual(rows[0]["left"], {"claim": "count(naturalwills,one)",
                                          "verdict": "opposed", "ambiguous": False})
        self.assertEqual(rows[0]["right"], {"claim": "count(personalwills,one)",
                                           "verdict": "open", "ambiguous": False})
        self.assertEqual(rows[1]["left"]["claim"], "!count(naturalwills,two)")
        self.assertEqual(rows[1]["left"]["verdict"], "opposed")
        self.assertEqual(rows[1]["right"]["claim"], "!count(personalwills,two)")
        self.assertEqual(readings.reading_delta(questions, "681", left, left), [])

    def test_nature_changes_even_with_equal_verdicts(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        fusion = {"nature": "fusion"}
        row, = readings.reading_delta(["one nature"], "553", fusion, {"nature": "number"})
        self.assertEqual([(row[s]["claim"], row[s]["verdict"]) for s in ("left", "right")],
                         [("fusion", "opposed"), ("count(natures,one)", "opposed")])
        row, = readings.reading_delta(["one incarnate nature"], "553",
                                      {"nature": "union"}, fusion)
        self.assertEqual(row["left"]["claim"], "united")
        self.assertEqual(row["left"]["verdict"], "supported")

    def test_missing_reading_on_either_side_is_distinct_from_open(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        left, right = {"nature": "union"}, {"will": "personal"}
        will, nature = readings.reading_delta(["one will", "one nature"], "681", left, right)
        unresolved = {"claim": None, "verdict": None, "ambiguous": True}
        self.assertEqual(will["left"], unresolved)
        self.assertEqual(will["right"]["verdict"], "open")
        self.assertEqual(nature["right"], unresolved)
        self.assertEqual((left, right), ({"nature": "union"}, {"will": "personal"}))
        cairo, = readings.reading_delta(["one will"], "2014", {}, right)
        self.assertEqual(cairo["right"]["verdict"], "supported")

    def test_validate_both_environments_even_for_unused_axes(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        for bad in ({"wills": "natural"}, {"nature": "personal"}, {"will": None}):
            for left, right in ((bad, {}), ({}, bad)):
                with self.subTest(left=left, right=right), self.assertRaises(ValueError):
                    readings.reading_delta(["one will"], "681", left, right)
        for questions, document in [(["one will"], "missing"), (["mind(icon)"], "681"),
                                    ("one will", "681"), ([None], "681")]:
            with self.subTest(questions=questions, document=document), self.assertRaises(ValueError):
                readings.reading_delta(questions, document, {}, {})


class JointComparisonTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(readings, "reading_premise_comparison"))
        self.compare = readings.reading_premise_comparison
        parameters = inspect.signature(self.compare).parameters
        self.assertIn("joint", parameters)
        self.assertIs(parameters["joint"].kind, inspect.Parameter.KEYWORD_ONLY)
        self.assertIs(parameters["joint"].default, False)
        self.left = {"suffering": "divinity"}
        self.right = {"suffering": "flesh"}

    def test_same_three_verdicts_leave_the_joint_answer_undetermined(self):
        question = "God suffered"
        for premise, expected in [("suffered(child,human)", "supported"), ("!mind(word)", "open")]:
            for document, verdict in [("451", expected), ("Nestorius", "open"), ("431", "supported")]:
                with self.subTest(document=document, premise=premise):
                    row, = self.compare([question], document, self.left, self.right, premise,
                                        joint=True)
                    if document == "451":
                        columns = ("baseline", "reading_only", "premise_only")
                        self.assertEqual([row[c]["verdict"] for c in columns],
                                         ["opposed", "open", "opposed"])
                    claim = dialogue.elaborate(question, self.right)
                    known = dialogue.close([document], local={premise: "trial"})
                    self.assertEqual(dialogue.status(known, claim), verdict)
                    self.assertEqual(row["reading_and_premise"],
                                     {"claim": claim, "verdict": verdict, "ambiguous": False})

    def test_joint_preserves_occurrences_controls_and_default_schema(self):
        questions = [" God suffered ", "god(word)", "!God suffered", " God suffered ", "one will"]
        args = (questions, "451", dict(self.left, will="natural"), self.right, "suffered(child,human)")
        default = self.compare(*args)
        rows = self.compare(*args, joint=True)
        self.assertEqual([(r["position"], r["question"]) for r in rows],
                         list(enumerate(questions, 1)))
        columns = ["baseline", "reading_only", "premise_only"]
        for old, new in zip(default, rows, strict=True):
            self.assertEqual(list(old), ["position", "question", *columns])
            self.assertEqual(old, {k: new[k] for k in old})
            self.assertEqual(list(new), [*old, "reading_and_premise"])
        joint = [r["reading_and_premise"] for r in rows]
        self.assertEqual(joint[0], joint[3])
        self.assertEqual(joint[1], {"claim": "god(word)", "verdict": "supported", "ambiguous": False})
        for column in columns:
            self.assertEqual(rows[1][column], joint[1])
        self.assertEqual(joint[2], {"claim": "!suffered(word,human)", "verdict": "opposed",
                                   "ambiguous": False})
        self.assertEqual(joint[4], {"claim": None, "verdict": None, "ambiguous": True})
        self.assertEqual(rows[4]["reading_only"], joint[4])


class ReadingBatchTests(unittest.TestCase):
    def setUp(self):
        self.request = {"questions": ["one will"], "left": {"will": "natural"},
                        "right": {"will": "personal"}}

    def invoke(self, body, *args):
        out, err = io.StringIO(), io.StringIO()
        stream = io.StringIO(body) if isinstance(body, str) else body
        with patch("sys.stdin", stream), redirect_stdout(out), redirect_stderr(err):
            try:
                readings.main(args)
            except SystemExit as error:
                status = error.code
            else:
                status = 0
        return status, out.getvalue(), err.getvalue()

    def compare(self, document, request):
        status, out, err = self.invoke(json.dumps(request), "--batch", document)
        self.assertEqual((status, err), (0, ""))
        rows = json.loads(out)
        self.assertEqual(rows, readings.reading_delta(document=document, **request))
        return rows

    def test_batch_module_and_identical_readings(self):
        for left in (self.request["left"], self.request["right"]):
            request = dict(self.request, left=left)
            result = subprocess.run(
                [sys.executable, "-B", "-m", "casaubon.readings", "--batch", "681"],
                input=json.dumps(request), capture_output=True, text=True)
            self.assertEqual((result.returncode, result.stderr), (0, ""))
            rows = json.loads(result.stdout)
            self.assertEqual(rows, readings.reading_delta(document="681", **request))
            if left == request["right"]:
                self.assertEqual(rows, [])
            else:
                self.assertEqual(len(rows), 1)
                self.assertEqual(set(rows[0]), {"position", "question", "left", "right"})
                self.assertEqual([rows[0][s]["verdict"] for s in ("left", "right")],
                                 ["opposed", "open"])

    def test_batch_utf8_preserves_spacing_with_ascii_standard_streams(self):
        request = dict(self.request, questions=[" One\u00a0WILL "])
        result = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon.readings", "--batch", "681"],
            env=dict(os.environ, PYTHONIOENCODING="ascii"),
            input=json.dumps(request, ensure_ascii=False).encode("utf-8"), capture_output=True)
        self.assertEqual((result.returncode, result.stderr), (0, b""))
        rows = json.loads(result.stdout.decode("utf-8"))
        self.assertEqual(rows, readings.reading_delta(document="681", **request))
        self.assertEqual([row["question"] for row in rows], request["questions"])

    def test_changed_occurrences_and_equal_verdicts(self):
        questions = [" One   WILL ", "count(naturalwills,two)", " One   WILL "]
        rows = self.compare("681", dict(self.request, questions=questions, left={}))
        self.assertEqual([(r["position"], r["question"]) for r in rows],
                         [(1, questions[0]), (3, questions[2])])
        self.assertEqual(rows[0]["left"], {"ambiguous": True, "claim": None, "verdict": None})
        self.assertEqual(rows[0]["right"]["verdict"], "open")
        row, = self.compare("553", {"questions": ["one nature"], "left": {"nature": "fusion"},
                                    "right": {"nature": "number"}})
        self.assertEqual([(row[s]["claim"], row[s]["verdict"]) for s in ("left", "right")],
                         [("fusion", "opposed"), ("count(natures,one)", "opposed")])

    def reject(self, body, message, *args):
        status, out, err = self.invoke(body, "--batch", *args)
        self.assertEqual((status, out), (2, ""))
        self.assertNotIn("Traceback", err)
        self.assertIn(message, err.splitlines()[-1])
        self.assertEqual(len(self.compare("681", self.request)), 1)

    def test_unavailable_stdin_reports_batch_error_and_recovers(self):
        try:
            self.reject(None, "stdin is unavailable", "681")
        except AttributeError as error:
            self.fail(f"Missing stdin escaped batch validation: {error}")
        self.reject("", "Invalid --batch JSON", "681")

    def test_batch_stdin_read_error_reports_cause_and_recovers(self):
        stream = io.StringIO()
        with patch.object(stream, "read", side_effect=OSError("input failure")):
            try:
                self.reject(stream, "Cannot read --batch request from stdin: input failure", "681")
            except OSError as error:
                self.fail(f"Stdin read error escaped batch validation: {error}")

    def test_table_and_cost_do_not_require_stdin(self):
        for options in ((), ("--cost",)):
            with self.subTest(options=options):
                args = ("one will", "681", *options)
                status, out, err = self.invoke(None, *args)
                self.assertEqual((status, err), (0, ""))
                self.assertTrue(out)
                self.assertEqual((status, out, err), self.invoke("", *args))

    def test_invalid_requests_emit_no_partial_list_and_recover(self):
        for body, message in [
            ("{", "JSON"), ("{} {}", "JSON"), ("[]", "questions"), ("{}", "right"),
            ('{"questions": [], "left": {}, "right": {}, "right": {}}', "right"),
            (json.dumps(dict(self.request, extra=True)), "exactly"),
            (json.dumps(dict(self.request, joint=True)), "exactly"),
            (json.dumps(dict(self.request, without_rules=["cross"])), "exactly"),
            (json.dumps(dict(self.request, questions="one will")), "questions"),
            (json.dumps(dict(self.request, left=[])), "left"),
            (json.dumps(dict(self.request, left={"bad": 1}, right={"wills": 2})), "on left"),
            (json.dumps(dict(self.request, right={"nature": "natural"})), "on right"),
            (json.dumps(dict(self.request, questions=["one will", None])), "Question 2"),
            (json.dumps(dict(self.request, questions=["one will", "mind(icon)"])), "mind argument"),
        ]:
            with self.subTest(body=body):
                self.reject(body, message, "681")
        self.reject(json.dumps(self.request), "Unknown document", "missing")
        self.assertEqual(len(self.compare("681", self.request)), 1)

    def test_batch_rejects_table_and_cost_arguments_before_reading_stdin(self):
        for options in [("one will",), ("--batch", "553"), ("--reading", "natural"),
                        ("--d",), ("--with-passages",), ("--credits",), ("--json",),
                        ("--cost",), ("--max-checks", "0"), ("--all-minima",)]:
            with self.subTest(options=options):
                self.reject("", "--batch", "681", *options)

    def test_table_still_validates_every_selection_and_marks_the_last(self):
        args = ("one will", "681", "--json")
        for flags, kwargs in [((), {}), (("--d",), {"direct": True}),
                              (("--reading", "natural", "--reading", "personal"),
                               {"reading": "personal"})]:
            status, out, err = self.invoke("", *args, *flags)
            self.assertEqual((status, err), (0, ""))
            self.assertEqual(json.loads(out), readings.reading_table("one will", "681", **kwargs))
        status, out, err = self.invoke("", *args, "--reading", "bad", "--reading", "personal")
        self.assertEqual((status, out), (2, ""))
        self.assertIn("Unknown reading 'bad'", err)
