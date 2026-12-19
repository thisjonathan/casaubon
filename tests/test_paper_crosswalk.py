"""Follow the Nicene profession to the certificate and vary one premise."""
import json
import re
import unittest

from casaubon import crosswalk, dialogue
from casaubon.registry import DOCS, ROOT


class PaperCrosswalkTests(unittest.TestCase):
    def test_profession_with_and_without_the_denial(self):
        page = ROOT / "docs/crosswalk/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        record = re.search(r"\[nicaea-son\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide)
        self.assertIsNotNone(record)
        first, last = map(int, record.groups())
        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        passage = json.loads("\n".join(lines[first - 1:last]).rstrip(","))
        self.assertEqual((passage["id"], passage["document"]), ("nicaea-son", "325"))
        self.assertIn("οὐ ποιηθέντα", passage["excerpt"])
        self.assertIn(passage["excerpt"], guide)

        query = "created(word)"
        row, = [r for r in crosswalk.build("01")["rows"] if r["text"] == f"Defender ? {query}"]
        answer, = row["answers"]
        self.assertIn(f"../../sources/{row['case']}/dialogue.txt#L{row['line']}", guide)
        self.assertIn(f"[{answer['scope']}.{answer['name']}]"
                      f"(../../agda/Sessions.agda#L{answer['agda_line']})", guide)
        self.assertEqual((answer["documents"], answer["assumptions"], answer["verdict"]),
                         (["325"], [], "opposed"))
        steps = {s["name"]: s for s in answer["lemmas"]}
        self.assertEqual(steps[answer["left"]]["kind"], "absent")
        denial = steps[answer["right"]]
        self.assertEqual((denial["document"], denial["locator"], denial["literal"]),
                         (passage["document"], "Profession §1", "!" + query))
        self.assertIn(denial["literal"], passage["grants"])
        self.assertIn(passage["id"], denial["excerpts"])

        trial = re.search(r"^```plaintext\n(.*?)^```$", guide, re.M | re.S)
        self.assertIsNotNone(trial)
        moves = dialogue.iter_history(trial.group(1).splitlines())
        questions = [m.samples[0][:4] for m in moves if m.op == "?"]
        grants = set(DOCS[passage["document"]].claims)
        self.assertEqual([(books, set(local), claim, verdict)
                          for books, local, claim, verdict in questions], [
            ((), grants - {denial["literal"]}, query, "open"),
            ((), grants, query, "opposed"),
        ])
