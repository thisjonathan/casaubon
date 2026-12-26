"""Check the guide's change of wording against the speakers in case 06."""
import re
import unittest

from casaubon import dialogue, dialogue_diff
from casaubon.registry import ROOT, get_case


class DialogueDiffGuideTests(unittest.TestCase):
    def test_one_nature_preserves_three_distinct_proofs(self):
        page = ROOT / "docs/dialogue-diff/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        case = get_case("06").path
        links = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", guide)
        self.assertIn(case.resolve(), [(page.parent / link).resolve() for link in links])

        lines = case.read_text(encoding="utf-8").splitlines()
        original = [lines[1], *lines[3:9]]
        edited = [line.replace("incarnate ", "") if "incarnate" in line
                  else line.replace("one nature", "one incarnate nature")
                  for line in original]
        examples = []
        for block in re.findall(r"```(?:text|dialogue)\n(.*?)```", guide, re.S):
            commands = [line.partition("#")[0].strip() for line in block.splitlines()]
            examples.append([line for line in commands if line])
        self.assertIn(original, examples)
        self.assertIn(edited, examples)
        questions = [m for m in dialogue.iter_history(lines) if m.line in (5, 7, 9)]
        rows = dialogue_diff.compare(original, edited)
        for move, row in zip(questions, rows, strict=True):
            docs, local, formula, verdict, _ = move.samples[0]
            self.assertEqual((docs, local), (("553",), ()))
            self.assertEqual((row["kind"], row["changes"]), ("typed", []))
            left, right = row["left"], row["right"]
            self.assertNotEqual(left["wording"], right["wording"])
            self.assertEqual(left["proofs"], right["proofs"])
            proof = [step for steps in left["proofs"].values() if steps for step in steps]
            self.assertEqual(proof, [line.removeprefix("  ") for line in move.reply[1:]])
            for question in (left, right):
                self.assertEqual(question["actor"], move.actors[0])
                self.assertEqual((question["documents"], question["local"]), (list(docs), {}))
                self.assertEqual((question["formula"], question["verdict"]),
                                 (formula, verdict.upper()))

        # B can retain OPPOSED while changing the proposition under discussion.
        rival = edited.copy()
        rival[rival.index("B read nature fusion")] = "B read nature number"
        row = dialogue_diff.compare(edited, rival)[1]
        self.assertEqual(row["kind"], "meaning")
        self.assertEqual([(row[s]["formula"], row[s]["verdict"]) for s in ("left", "right")],
                         [("fusion", "OPPOSED"), ("count(natures,one)", "OPPOSED")])
        self.assertEqual([r["kind"] for r in dialogue_diff.compare(original, rival)],
                         ["typed", "deletion", "typed", "insertion"])
