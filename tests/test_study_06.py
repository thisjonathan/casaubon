"""Replay the printed Constantinople II reading exercise."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/06-one-nature.md"


class OneNatureStudyTests(unittest.TestCase):
    def test_cited_phrase_definitions_share_the_nature_setting(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        link = re.search(r"\]\(([^()#]+/dialogue\.py)#L(\d+)-L(\d+)\)", guide)
        self.assertIsNotNone(link)
        source = (GUIDE.parent / link[1]).resolve()
        self.assertEqual(source, ROOT / "casaubon/dialogue.py")
        lines = source.read_text(encoding="utf-8").splitlines()
        first, last = int(link[2]), int(link[3])
        self.assertTrue(1 <= first <= last <= len(lines))
        selected = "\n".join(lines[first - 1:last])
        for phrase in ("one nature", "one incarnate nature"):
            with self.subTest(phrase=phrase):
                self.assertRegex(selected, rf'"{phrase}"\s*:\s*\("nature",\s*"one"\)')
                self.assertEqual(dialogue.PHRASES[phrase], ("nature", "one"))

    def test_mixture_adds_a_sign_without_displacing_the_denial(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        block = re.search(r"^```dialogue\n(.*?)^```$", guide, re.M | re.S)
        self.assertIsNotNone(block, "Missing pooled Mixture example")
        lines = block[1].splitlines()
        moves = [line.partition("#")[0].strip() for line in lines]
        original = ROOT / "sources/11-counterpositions/dialogue.txt"
        transcript = original.read_text(encoding="utf-8").splitlines()
        self.assertEqual(moves, [transcript[i - 1] for i in (8, 33, 35)] +
                         ["Second&Mixture ? united"])

        session = dialogue.run(lines, quiet=True)
        self.assertEqual([row[:4] for row in session.samples], [
            ((), (), "fusion", "open"),
            (("553",), ("fusion",), "fusion", "both"),
            (("553",), ("fusion",), "united", "supported"),
        ])
        known = dialogue.close(*session.context(("Second", "Mixture")))
        self.assertEqual(known["!fusion"].origin, "553 · Anathemas 7–8")
        self.assertIn(known["!fusion"], known["united"].premises)

    def test_hypothetical_fusion_denial_changes_two_answers(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        block = re.search(r"^```dialogue\n(T .*?)^```$", guide, re.M | re.S)
        self.assertIsNotNone(block, "Missing hypothetical trial of the fusion denial")
        lines = [line for line in block[1].splitlines() if line.strip()]
        questions = ["T ? united", "T ? fusion", "T ? count(natures,one)"]
        self.assertEqual([line.partition("#")[0].strip() for line in lines], [
            "T + union", "T - divided", "T + count(natures,two)",
            *questions, "T - fusion", *questions,
        ])

        session = dialogue.Session()
        answers = []
        for line in lines:
            reply = session.turn(line)
            if " ? " in line:
                verdict = reply[0].split()[0]
                self.assertEqual(verdict, line.partition("#")[2].strip(), line)
                answers.append(verdict)
        self.assertEqual(answers[:3], ["OPEN", "OPEN", "OPPOSED"])
        self.assertEqual(answers[3:], ["SUPPORTED", "OPPOSED", "OPPOSED"])

    def test_local_evidence(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passages = catalog.load()
        self.assertFalse(any(p.document == "553" for p in passages))
        comparison = next(p for p in passages if p.id == "chalcedon-natures")
        for detail in (comparison.id, comparison.document, comparison.locator,
                       comparison.url, comparison.excerpt, comparison.gloss,
                       DOCS["553"].url, "Anathemas 4–5", "Anathemas 7–8"):
            self.assertIn(detail, guide)

    def test_printed_readings(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        lines = blocks[0].splitlines()
        moves = [line.partition("#")[0].strip() for line in lines]
        original = ROOT / "sources/06-one-nature/dialogue.txt"
        self.assertEqual(moves[:10], original.read_text(encoding="utf-8").splitlines()[1:11])
        self.assertEqual(moves[-4:], ["A ? one nature", "B ? one nature",
                                      "C ? one incarnate nature", "A ? divided"])

        session = dialogue.Session()
        for number, line in enumerate(lines):
            reply = session.turn(line)
            if " ? " in line:
                self.assertEqual(reply[0].split()[0], line.partition("#")[2].strip(), line)
            if number == 1:
                self.assertTrue(reply[0].startswith("AMBIGUOUS"))
                self.assertEqual(session.samples, [])

        readings = [("united", "supported"), ("fusion", "opposed"),
                    ("count(natures,one)", "opposed")]
        counts = [("count(natures,two)", "supported"), ("count(subjects,two)", "opposed")]
        expected = readings + counts + readings + [("divided", "opposed")]
        self.assertEqual([row[:4] for row in session.samples],
                         [(("553",), (), claim, status) for claim, status in expected])
        self.assertFalse(session.stack)
