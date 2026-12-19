"""Replay the Chalcedon study from its printed dialogue."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


GUIDE = ROOT / "docs/studies/05-chalcedon.md"


class ChalcedonStudyTests(unittest.TestCase):
    def test_local_passages(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passages = {p.id: p for p in catalog.load()}
        for key in ("vincent-union", "chalcedon-natures"):
            passage = passages[key]
            for detail in (key, passage.document, passage.edition, passage.url,
                           passage.locator, passage.excerpt, passage.gloss, *passage.grants):
                self.assertIn(detail, guide)
        self.assertIn("Definition, final confession", guide)

    def assert_greek_grants(self, table):
        pairs = []
        for row in table.splitlines()[2:]:
            cells = row.split("|")
            self.assertEqual(len(cells), 5, row)
            pairs.append((cells[1].strip(), cells[2].strip()))
        self.assertCountEqual(pairs, [
            ("ἐν δύο φύσεσιν", "`count(natures,two)`"),
            ("ἀσυγχύτως", "`!fusion`"),
            ("ἀτρέπτως", "`!changed`"),
            ("ἀδιαιρέτως", "`!divided`"),
            ("ἀχωρίστως", "`!separated`"),
        ])

    def test_greek_grants(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        table = guide.partition("\n| Greek |")[2].partition("\n\n")[0]
        self.assert_greek_grants(table)

        exchange = {"!divided": "!separated", "!separated": "!divided"}
        swapped, changes = re.subn(r"!divided|!separated", lambda m: exchange[m[0]], table)
        self.assertEqual(changes, 2)
        with self.assertRaises(AssertionError):
            self.assert_greek_grants(swapped)

    def test_change_with_and_without_the_direct_denial(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        rows = re.findall(r"^\| `(\w+ \? !?changed)` \| `([A-Z]+)` \|$", guide, re.M)
        self.assertEqual(len(rows), 6)
        opening = guide.partition("```text\n")[2].partition("```")[0]
        session = dialogue.run(opening.splitlines() + [move for move, _ in rows], quiet=True)
        expected = []
        for docs, grants, verdicts in (
            (("Vincent14",), (), ("opposed", "supported")),
            (("451",), (), ("opposed", "supported")),
            ((), ("union", "!fusion"), ("open", "open")),
        ):
            for claim, verdict in zip(("changed", "!changed"), verdicts):
                expected.append((docs, grants, claim, verdict))
        self.assertEqual([sample[:4] for sample in session.samples[-6:]], expected)
        self.assertEqual([result for _, result in rows], [row[3].upper() for row in expected])

    def test_interpreter_vocabulary_citation(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        link = re.search(
            r"\[interpreter’s vocabulary\]\(\.\./\.\./casaubon/dialogue\.py#L(\d+)-L(\d+)\)",
            guide,
        )
        self.assertIsNotNone(link)
        first, last = map(int, link.groups())
        source = ROOT / "casaubon/dialogue.py"
        self.assertTrue(source.is_file(), source)
        lines = source.read_text(encoding="utf-8").splitlines()
        self.assertTrue(1 <= first <= last <= len(lines))
        cited = [line.strip() for line in lines[first - 1:last]]
        for entry in (
            '"nature": {',
            '"union": "united",',
            '"number": "count(natures,one)",',
            '"fusion": "fusion",',
            '"one nature": ("nature", "one"),',
            '"one incarnate nature": ("nature", "one"),',
        ):
            self.assertIn(entry, cited)

    def test_printed_readings_and_trials(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 2)
        lines = blocks[0].splitlines()
        samples = dialogue.run(lines, quiet=True).samples

        vincent, council = ("Vincent14",), ("451",)
        two = "count(natures,two)"
        expected = []
        for docs, result in ((vincent, "open"), (council, "supported")):
            for claim in ("union", "!fusion", "!changed"):
                expected.append((docs, (), claim, "supported"))
            for claim in (two, "!divided", "!separated", "united"):
                expected.append((docs, (), claim, result))
        expected.extend([
            (council, (), "count(natures,one)", "opposed"),
            (council, (), "fusion", "opposed"),
            (vincent, (), two, "open"),
            (vincent, (two,), "united", "open"),
            (vincent, (), "!divided", "open"),
            (vincent, ("!divided",), "united", "supported"),
            (vincent, ("!divided",), two, "open"),
            (vincent, (), "united", "open"),
            ((), (), "union", "open"),
            ((), ("union",), "!fusion", "open"),
            ((), ("union", "!fusion"), "!changed", "open"),
        ])
        self.assertEqual([sample[:4] for sample in samples], expected)
        moves = [line for line in lines if " ? " in line or " + " in line]
        self.assertEqual([line.partition("#")[2].strip() for line in moves],
                         [row[3].upper() for row in expected])
        self.assertEqual(sum(" ? one nature" in line for line in moves), 4)

        reduced = blocks[1].splitlines()
        original = (ROOT / "sources/05-chalcedon/dialogue.txt").read_text(encoding="utf-8")
        self.assertEqual(reduced, [original.splitlines()[i] for i in (1, 6)])
        replay = dialogue.run(reduced, quiet=True)
        self.assertEqual([s[:4] for s in replay.samples], [(council, (), "divided", "opposed")])
