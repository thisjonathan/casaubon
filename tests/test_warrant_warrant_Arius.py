"""Distinguish the grounds for agreement from the grounds for a clash."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT
from casaubon.theory import closure


BEGETTING = "begotten(word,father)"
ABSENCE = "priorabsence(word)"
AGES = "beforeages(word)"


class AriusWarrantTests(unittest.TestCase):
    def test_letter_and_excerpt_against_325(self):
        excerpts = {p.id: p for p in catalog.load() if p.document == "Arius"}
        self.assertIn("arius-before", excerpts)
        self.assertEqual(excerpts["arius-before"].grants, (ABSENCE,))
        linked = {g for p in excerpts.values() for g in p.grants}
        self.assertEqual(linked, {AGES, ABSENCE})
        letter = set(DOCS["Arius"].claims)
        self.assertEqual(letter, linked | {BEGETTING})
        self.assertEqual(DOCS["Arius"].claims[BEGETTING], "Church History I.4, close of letter")

        council = set(DOCS["325"].claims)
        self.assertEqual(dialogue.status(closure(council), ABSENCE), "opposed")
        for grants, common, alone, pooled in [
            (letter, {BEGETTING}, "supported", "both"),
            (linked, set(), "supported", "both"),
            (letter - {ABSENCE}, {BEGETTING}, "open", "opposed"),
        ]:
            with self.subTest(omitted=letter - grants):
                self.assertEqual(closure(grants), grants)
                self.assertEqual(closure(grants) & closure(council), common)
                self.assertEqual(closure(grants & council), common)
                self.assertEqual(dialogue.status(closure(grants), ABSENCE), alone)
                self.assertEqual(dialogue.status(closure(grants | council), ABSENCE), pooled)

    def test_replay_both_withdrawals_in_study(self):
        study = ROOT / "docs/studies/01-nicaea.md"
        self.assertTrue(study.is_file())
        blocks = re.findall(r"^```plaintext\n(.*?)^```$", study.read_text(encoding="utf-8"),
                            re.MULTILINE | re.DOTALL)
        trials = [block for block in blocks if "Catalog + " in block]
        self.assertEqual(len(trials), 1, "Expected the two readings of the letter against 325")
        moves = list(dialogue.iter_history(trials[0].splitlines()))
        questions = [m for m in moves if m.op == "?"]
        self.assertEqual([m.samples[0][:4] for m in questions], [
            ((), (AGES, ABSENCE), BEGETTING, "open"),
            ((), (AGES, ABSENCE), ABSENCE, "supported"),
            (("325",), (AGES, ABSENCE), ABSENCE, "both"),
            ((), (AGES, BEGETTING), BEGETTING, "supported"),
            ((), (AGES, BEGETTING), ABSENCE, "open"),
            (("325",), (AGES, BEGETTING), ABSENCE, "opposed"),
        ])
        for move in questions:
            self.assertEqual(move.text.partition("#")[2].strip(), move.samples[0][3].upper())
