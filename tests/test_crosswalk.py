"""Compare the bundled question index with the original replay and Agda."""
import json
from collections import Counter
from contextlib import redirect_stderr
from importlib.util import find_spec
from io import StringIO
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import dialogue
from casaubon.registry import AGDA, CASES, DOCS, ROOT
from tests.test_sources import invoke


class CrosswalkTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.crosswalk"), "missing crosswalk")
        from casaubon import crosswalk
        self.assertTrue(hasattr(crosswalk, "build"))
        self.report = crosswalk.build()
        self.rows = {(r["case"][:2], r["line"]): r for r in self.report["rows"]}

    def test_full_reconciliation(self):
        questions = [(case.number, n) for case in CASES.values()
                     for n, text in enumerate(case.path.read_text(encoding="utf-8").splitlines(), 1)
                     if text.partition("#")[0].split()[1:2] == ["?"]]
        self.assertEqual([k for k, r in self.rows.items() if r["op"] == "?"], questions)
        totals = self.report["totals"]
        self.assertEqual((totals["questions"], totals["answered"], totals["answers"],
                          totals["scopes"]), (127, 120, 150, 50))
        self.assertEqual(totals["missing"], {"AMBIGUOUS": 4, "ILL-TYPED": 3})
        self.assertEqual(totals["question_roots"],
                         {"document": 70, "personal": 20, "derived": 22, "absent": 128})
        answers = [a for row in self.report["rows"] for a in row["answers"]]
        self.assertEqual(Counter(a["kind"] for a in answers),
                         {"question": 120, "rule": 5, "before": 23, "clash": 2})
        source = (AGDA / "Sessions.agda").read_text(encoding="utf-8").splitlines()
        samples = dialogue.examples()
        for n, (a, sample) in enumerate(zip(answers, samples, strict=True), 1):
            docs, local, query, verdict, note = sample
            self.assertEqual((a["name"], a["documents"], a["assumptions"],
                              a["query"], a["verdict"], a["note"]),
                             (f"answer-{n}", sorted(set(docs)), sorted(set(local)),
                              query, verdict, note))
            self.assertTrue(source[a["agda_line"] - 1].startswith(f"  answer-{n} : Status "))
            self.assertEqual(source[a["agda_line"]], f"  answer-{n} = {a['left']} , {a['right']}")
            for step in a["lemmas"]:
                if step["kind"] == "document":
                    self.assertEqual(DOCS[step["document"]].claims[step["literal"]], step["locator"])

    def test_document_constructor_lines(self):
        lines = (AGDA / "Councils.agda").read_text(encoding="utf-8").splitlines()
        for case, turn, side, name, constructor, number in (
                ("01", 10, "right", "answer-6", "from-325-2", 90),
                ("07", 15, "left", "answer-68", "from-681-7", 258)):
            answer, = self.rows[case, turn]["answers"]
            leaf = next(s for s in answer["lemmas"] if s["name"] == answer[side])
            self.assertIn("constructor_line", leaf)
            self.assertEqual((answer["name"], leaf["constructor"], leaf["constructor_line"]),
                             (name, constructor, number))
            self.assertTrue(lines[number - 1].startswith(f"  {constructor} : Γ (book "))
        self.assertTrue(lines[275].startswith("  from-2014-6 : Γ (book d-2014)"))
        self.assertEqual(lines[275].split(" → ")[1], lines[257].split(" → ")[1])

        expected = []
        for row in self.report["rows"]:
            for answer in row["answers"]:
                for step in answer["lemmas"]:
                    if step["kind"] != "document":
                        self.assertNotIn("constructor_line", step)
                        continue
                    self.assertIn("constructor_line", step)
                    prefix = f"  {step['constructor']} : Γ (book d-{step['document']}) → Derive Γ "
                    matches = [i for i, line in enumerate(lines, 1) if line.startswith(prefix)]
                    self.assertEqual(matches, [step["constructor_line"]])
                    expected.append(f"    {step['name']} {step['literal']} · document · "
                                    f"{step['constructor']} {step['grant']} · agda/Councils.agda:{matches[0]}")
        text = invoke("-B", "-m", "casaubon.crosswalk")
        self.assertEqual([line for line in text.splitlines() if "agda/Councils.agda:" in line], expected)

    def test_unused_direct_grants(self):
        early, later = (self.rows["07", n]["answers"][0] for n in (6, 15))
        self.assertEqual((early["documents"], later["documents"]), (["681"], ["2014", "681"]))
        self.assertEqual(later["name"], "answer-68")
        for answer in (early, later):
            leaf = next(s for s in answer["lemmas"] if s["name"] == answer["left"])
            self.assertEqual((leaf["literal"], leaf["document"], leaf["locator"],
                              leaf["constructor"], leaf["grant"]),
                             ("count(naturalwills,two)", "681", "Exposition, natural volitions and action",
                              "from-681-7", "read-681"))
            self.assertIn("unused_alternatives", leaf)
            expected = [] if answer is early else [
                {"document": "2014", "locator": "§8, natural faculties and personal will",
                 "mapping": "sources/07-wills/case.json"}]
            self.assertEqual(leaf["unused_alternatives"], expected)

        overlaps = []
        for row in self.report["rows"]:
            for answer in row["answers"]:
                for step in answer["lemmas"]:
                    if step["kind"] != "document":
                        self.assertNotIn("unused_alternatives", step)
                        continue
                    others = [key for key in answer["documents"] if key != step["document"]
                              and step["literal"] in DOCS[key].claims]
                    self.assertEqual([alt["document"] for alt in step["unused_alternatives"]], others)
                    if others:
                        overlaps.append((answer["name"], others))
        self.assertEqual(overlaps, [("answer-22", ["382"]), ("answer-68", ["2014"]),
                                    ("answer-70", ["2014"])])
        totals = self.report["totals"]
        self.assertEqual((totals["answers"], sum(totals["question_roots"].values())), (150, 240))
        text = invoke("-B", "-m", "casaubon.crosswalk", "--case", "07")
        self.assertEqual(text.count("Unused alternative · 2014 · §8, natural faculties and personal will"), 2)

    def test_signed_routes_and_shared_scope(self):
        denial = self.rows["01", 10]["answers"][0]
        leaf = next(s for s in denial["lemmas"] if s["name"] == denial["right"])
        self.assertEqual((leaf["literal"], leaf["document"], leaf["locator"], leaf["excerpts"]),
                         ("!created(word)", "325", "Profession §1", ["nicaea-son", "nicaea-latin"]))
        self.assertEqual(self.rows["04", 8]["answers"], [])
        self.assertIn("BLOCKED", self.rows["04", 8]["diagnostic"])
        self.assertIn("needs Person", self.rows["04", 13]["diagnostic"])
        before, clash = self.rows["05", 16]["answers"]
        self.assertEqual((before["assumptions"], clash["assumptions"]), ([], ["fusion"]))
        self.assertNotEqual(before["scope"], clash["scope"])
        pooled = self.rows["10", 13]["answers"][0]
        self.assertEqual(pooled["verdict"], "both")
        self.assertEqual([s["kind"] for s in pooled["lemmas"]],
                         ["personal", "personal", "derived", "personal", "derived", "personal"])
        self.assertEqual(self.rows["10", 6]["answers"][0]["scope"],
                         self.rows["10", 16]["answers"][0]["scope"])

    def test_case_selector_errors_and_recovery(self):
        from casaubon import crosswalk
        command = ("-B", "-m", "casaubon.crosswalk")
        repeated = "--case may be specified only once"
        for args, diagnostic in (
                (("--case", "99", "--case", "07"), repeated),
                (("--case", "07", "--case", "99"), repeated),
                (("--case", "07", "--case", "07"), repeated),
                (("--case", "99", "--case", "07", "--json"), repeated),
                (("--case", "04", "--case", "07", "--json"), repeated),
                (("--case", "99"), "No such case '99'. Run python3 -m casaubon list.")):
            with self.subTest(args=args):
                result = subprocess.run([sys.executable, *command, *args], cwd=ROOT,
                                        capture_output=True, encoding="utf-8")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn(diagnostic, result.stderr)
                self.assertNotIn("Traceback", result.stderr)

        report = json.loads(invoke(*command, "--case", "wills", "--json"))
        self.assertEqual(report, crosswalk.build("07"))
        for selector in ("7", "07", "07-wills"):
            with self.subTest(selector=selector):
                self.assertEqual(json.loads(invoke(*command, "--case", selector, "--json")), report)

    def test_repeated_case_rejected_before_build(self):
        from casaubon import crosswalk
        with patch.object(crosswalk, "build") as build, redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as error:
                crosswalk.main(["--case", "04", "--case", "07"])
            self.assertEqual(error.exception.code, 2)
            build.assert_not_called()

    def test_readings_and_omissions(self):
        args = ("-B", "-m", "casaubon.crosswalk", "--case", "07")
        data = json.loads(invoke(*args, "--json"))
        self.assertEqual(data["rows"], [r for r in self.report["rows"] if r["case"] == "07-wills"])
        turns = [r for r in data["rows"] if r["text"].endswith("? one will")]
        self.assertEqual(turns[0]["answers"], [])
        self.assertIn("AMBIGUOUS", turns[0]["diagnostic"])
        opposed, opened, supported = (r["answers"][0] for r in turns[1:])
        self.assertEqual([a["verdict"] for a in (opposed, opened, supported)],
                         ["opposed", "open", "supported"])
        self.assertEqual((opposed["scope"], opened["scope"]), ("Scope-15", "Scope-15"))
        self.assertEqual(turns[1]["readings"], {"A": {"will": "natural"}})
        self.assertEqual(turns[2]["readings"], {"B": {"will": "personal"}})
        self.assertEqual([s["kind"] for s in opposed["lemmas"]], ["absent", "document", "derived"])
        self.assertTrue(all(s["kind"] == "absent" for s in opened["lemmas"]))
        self.assertEqual(supported["lemmas"][0]["document"], "2014")
        text = invoke(*args)
        for part in ("AMBIGUOUS", "Scope-15.answer-66", "OPEN", "from-681-7",
                     "§8, natural faculties and personal will"):
            self.assertIn(part, text)
