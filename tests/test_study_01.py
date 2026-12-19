"""Replay the worked Nicaea reading directly from the guide."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


GUIDE = ROOT / "docs/studies/01-nicaea.md"


class NicaeaStudyTests(unittest.TestCase):
    def test_passages(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        self.assert_passages(GUIDE.read_text(encoding="utf-8"))

    def test_rejects_arius_link_to_nicene_anathema(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        links = dict(re.findall(r"^\*\*\[([\w-]+)\]\(([^)]+)\)", guide, re.MULTILINE))
        self.assertIn("arius-before", links)
        self.assertIn("nicaea-before", links)
        original = f'[arius-before]({links["arius-before"]})'
        redirected = guide.replace(original, f'[arius-before]({links["nicaea-before"]})', 1)
        self.assertNotEqual(redirected, guide)
        with self.assertRaisesRegex(AssertionError, "arius-before"):
            self.assert_passages(redirected)

    def assert_passages(self, guide):
        path = ROOT / "sources/catalog.json"
        lines = path.read_text(encoding="utf-8").splitlines()
        passages = {p.id: p for p in catalog.search(catalog.load(path), case="01")}
        blocks = re.findall(
            r"^\*\*\[([\w-]+)\]\(\.\./\.\./sources/catalog\.json#L(\d+)\) · (.+)\*\*\n"
            r"(?:\(.*\)\n)?\n> (.+)\n>\n> (.+)$",
            guide, re.MULTILINE,
        )
        self.assertEqual(len(blocks), 5)
        self.assertCountEqual([block[0] for block in blocks], passages.keys())
        for key, anchor, locator, excerpt, gloss in blocks:
            passage = passages[key]
            line = int(anchor)
            self.assertTrue(1 <= line <= len(lines), key)
            self.assertEqual(lines[line - 1].strip(), f'"id": "{key}",', key)
            self.assertEqual(locator, passage.locator, key)
            self.assertEqual(excerpt, passage.excerpt, key)
            self.assertEqual(gloss, passage.gloss, key)
            self.assertIn(passage.url, guide)

    def quotation_trial(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        trial = re.search(r"^```plaintext\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertIsNotNone(trial, "Missing trial of the quoted proposition")
        return trial.group(1).splitlines()

    def test_report_assent_and_denial(self):
        self.assert_quotation_trial(self.quotation_trial())

    def test_rejects_unclosed_denial(self):
        lines = self.quotation_trial()
        self.assertEqual(lines[-1].partition("#")[0].strip(), "pop")
        with self.assertRaisesRegex(AssertionError, "Unclosed supposition"):
            self.assert_quotation_trial(lines[:-1])

    def assert_quotation_trial(self, lines):
        session = dialogue.Session()
        claim = "priorabsence(word)"
        reports = []
        for line in lines:
            move, _, expected = line.partition("#")
            reply = session.turn(move)
            if reply and reply[0].startswith("REPORTED "):
                reports.append(reply[0].split()[1])
            if expected.strip():
                self.assertEqual(reply[0].removeprefix("BEFORE COMMITMENT  ").split()[0],
                                 expected.strip(), move)
        self.assertEqual(reports, [claim])
        self.assertEqual([s[:4] for s in session.samples], [
            ((), (), claim, "open"),
            ((), (), claim, "open"),
            ((), (claim,), claim, "supported"),
            ((), (), "!" + claim, "open"),
            ((), ("!" + claim,), claim, "opposed"),
        ])
        self.assertFalse(session.stack, "Unclosed supposition after denial")
        self.assertEqual(session.turn(f"Voice ? {claim}"), [f"OPEN  {claim}"])
        self.assertEqual(session.samples[-1][:4], ((), (), claim, "open"))

    def test_hypothetical_creation_trial(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```plaintext\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        trials = [block for block in blocks if "Reader + created(word)" in block]
        self.assertEqual(len(trials), 1, "Expected one hypothetical creation trial")
        moves = list(dialogue.iter_history(trials[0].splitlines()))
        claim = "created(word)"
        reader, pool = ("Arius",), ("Arius", "325")
        self.assertEqual([move.op for move in moves], [
            "uses", "uses", "?", "?", "push", "+", "?", "?", "pop", "?", "?",
        ])
        self.assertEqual(moves[5].actors, ("Reader",))
        self.assertEqual(moves[5].reply[0], f"BEFORE COMMITMENT  OPEN  {claim}")
        expected = [
            (reader, (), claim, "open"),
            (pool, (), claim, "opposed"),
            (reader, (), claim, "open"),
            (reader, (claim,), claim, "supported"),
            (pool, (claim,), claim, "both"),
            (pool, (), claim, "opposed"),
            (reader, (), claim, "open"),
        ]
        self.assertEqual([s[:4] for move in moves for s in move.samples], expected)
        self.assertEqual([move.text.partition("#")[2].strip() for move in moves if move.samples],
                         [row[3].upper() for row in expected])
        self.assertEqual(moves[-1].post_context(("Reader", "Defender")), (pool, {}))

    def test_worked_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        lines = blocks[0].splitlines()
        samples = dialogue.run(lines, quiet=True).samples
        letter, creed = ("Arius",), ("325",)
        ages, absence = "beforeages(word)", "priorabsence(word)"
        expected = [
            (letter, (), "begotten(word,father)", "supported"),
            (creed, (), "begotten(word,father)", "supported"),
            (letter, (), ages, "supported"),
            (creed, (), ages, "open"),
            (letter, (), absence, "supported"),
            (creed, (), absence, "opposed"),
            (creed, (), "!" + absence, "supported"),
            (letter, (), "created(word)", "open"),
            (creed, (), "created(word)", "opposed"),
            (creed, (), "sameessence(word,father)", "supported"),
            (letter + creed, (), absence, "both"),
            ((), (), ages, "open"),
            ((), (ages,), absence, "open"),
        ]
        self.assertEqual([sample[:4] for sample in samples], expected)
        annotations = [line.partition("#")[2].strip() for line in lines
                       if " ? " in line or " + " in line]
        self.assertEqual(annotations, [row[3].upper() for row in expected])
