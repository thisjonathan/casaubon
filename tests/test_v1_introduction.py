"""Exercise the worked disputes and the primary evidence behind the reading routes."""
import json
import re
import unittest

from casaubon import dialogue
from casaubon.registry import ROOT


class FirstReading(unittest.TestCase):
    def test_worked_disputes(self):
        guide = (ROOT / "docs/research/first-reading.md").read_text(encoding="utf-8")
        examples = dict(re.findall(
            r"<!-- dialogue: (\w+) -->\s*```text\n(.*?)\n```", guide, re.S))

        def answers(name, change=None):
            session = dialogue.Session()
            script = examples[name]
            if change:
                before, after = change
                self.assertEqual(script.count(before), 1)
                script = script.replace(before, after)
            result = []
            for line in script.splitlines():
                session.turn(line)
                if " ? " in line:
                    result.append(session.samples[-1][:4])
            return result

        three = "count(hypostases,three)"
        self.assertEqual(answers("alexandria"), [
            ((), ("count(essences,one)",), three, "open"),
            ((), ("count(essences,one)", three), three, "supported")])
        self.assertEqual(answers("alexandria", ("essence", "person"))[-1],
                         ((), ("count(hypostases,one)", three), three, "both"))
        two = "count(naturalwills,two)"
        self.assertEqual(answers("will"), [
            (("681",), ("count(naturalwills,one)",), two, "both")])
        personal = "count(personalwills,one)"
        self.assertEqual(answers("will", ("read will natural", "read will personal")), [
            (("681",), (personal,), two, "supported")])
        self.assertEqual(dialogue.status(dialogue.close(["681"]), personal), "open")
        claim = "priorabsence(word)"
        self.assertEqual(answers("nicaea"), [
            (("Arius",), (), claim, "supported"), (("325",), (), claim, "opposed"),
            (("Arius", "325"), (), claim, "both")])

    def test_local_evidence(self):
        # Evidence follows the finding even when the short introduction changes.
        def data(name):
            return json.loads((ROOT / "sources" / name).read_text(encoding="utf-8"))

        rows = data("catalog.json") + data("_editions/passages.json")
        for key, document in {"cyril-cross": "Cyril12", "vincent-union": "Vincent14",
                              "E04": "Gregory101", "E06": "Gregory101",
                              "E08": "553", "E12": "Gregory101"}.items():
            with self.subTest(key=key):
                row, = [r for r in rows if r["id"] == key]
                self.assertEqual(row["document"], document)
                self.assertTrue(row["excerpt"] and row["url"] and row["locator"])
        self.assertEqual(set(data("_editions/alternative.json")),
                         {"553", "Gregory101", "681", "1994"})
        dossier = data("_reception/command-and-touch.json")
        self.assertIn("one kindred operation", dossier["source"]["excerpt"])
        self.assertEqual(len(dossier["acts"]), 4)
