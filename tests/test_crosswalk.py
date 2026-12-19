"""Compare the bundled question index with the original replay and Agda."""
import json
from collections import Counter
from importlib.util import find_spec
import unittest

from casaubon import dialogue
from casaubon.registry import AGDA, CASES, DOCS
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
