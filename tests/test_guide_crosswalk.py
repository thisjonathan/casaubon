"""Follow the spoken question to Cyril's premises and compare Leo's proof."""
import re
import unittest

from casaubon import crosswalk, dialogue
from casaubon.registry import ROOT, get_case


class CrosswalkGuideTests(unittest.TestCase):
    def test_suffering_in_the_flesh(self):
        page = ROOT / "docs/crosswalk/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        case = get_case("04")
        lines = case.path.read_text(encoding="utf-8").splitlines()
        turns = [m for m in dialogue.iter_history(lines) if m.text == "C ? God suffered"]
        first, second = turns
        self.assertTrue(first.reply[0].startswith("AMBIGUOUS"))
        self.assertFalse(first.samples)
        sample, = second.samples
        self.assertEqual(sample[:4], (("431",), (), "suffered(word,human)", "supported"))

        rows = {r["line"]: r for r in crosswalk.build("04")["rows"]}
        for move in turns:
            self.assertIn(f"](../../sources/{case.name}/dialogue.txt#L{move.line})", guide)
        reductions = [block for block in re.findall(r"```text\n(.*?)```", guide, re.S)
                      if second.text in block]
        self.assertTrue(reductions)
        reduced = [m for m in dialogue.iter_history(reductions[0].splitlines()) if m.op == "?"]
        self.assertEqual([m.reply[0].split()[0] for m in reduced],
                         ["AMBIGUOUS", "SUPPORTED", "OPPOSED"])
        self.assertEqual(reduced[1].samples[0][:4], sample[:4])

        row = rows[second.line]
        self.assertEqual(row["readings"]["C"]["suffering"], "flesh")
        answer, = row["answers"]
        self.assertIn(f"[{answer['scope']}.{answer['name']}]"
                      f"(../../agda/Sessions.agda#L{answer['agda_line']})", guide)
        self.assertEqual((answer["query"], answer["verdict"]), sample[2:4])
        steps = {s["name"]: s for s in answer["lemmas"]}
        root = steps[answer["left"]]
        self.assertEqual(steps[answer["right"]]["kind"], "absent")
        leaves = [steps[name] for name in root["premises"]]

        # Compare the two routes in the table with independent forward proofs.
        routes = [line for line in guide.splitlines() if line.startswith("|")]
        mapping = (case.path.parent / "case.json").read_text(encoding="utf-8").splitlines()
        for key in ("431", "Leo28"):
            known = dialogue.close([key])
            self.assertEqual(dialogue.status(known, answer["query"]), "supported")
            proof = known[answer["query"]]
            rule = proof.origin.split()[0]
            premises = [p.claim for p in proof.premises]
            route, = [line for line in routes if f"`{key}`" in line]
            self.assertIn(f"`{rule}`", route)
            link = re.search(rf"\(\.\./\.\./sources/{case.name}/case\.json#L(\d+)-L(\d+)\)", route)
            self.assertIsNotNone(link)
            start, end = map(int, link.groups())
            for premise in premises:
                self.assertIn(f"`{premise}`", route)
                self.assertIn(f'"{premise}"', "\n".join(mapping[start - 1:end]))
            if key == "431":
                self.assertEqual(root["constructor"], "rule-" + rule)
                self.assertEqual([(s["document"], s["literal"]) for s in leaves],
                                 [(key, p) for p in premises])
            else:
                self.assertEqual((rule, premises), ("cross", ["crucified(word,human)"]))
                self.assertNotIn(key, answer["documents"])
