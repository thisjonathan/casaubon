"""Trial premises stay qualified when a reader filters the speaker panels."""
import unittest
from xml.etree import ElementTree

from casaubon import replay_html


TRIAL = "Monothelite + count(naturalwills,one)"
QUESTION = "Third&Monothelite ? count(naturalwills,two)"


class TrialResponseTests(unittest.TestCase):
    def final_move(self, lines):
        page = replay_html.render("Trial", "How many natural wills?", replay_html.trace(lines))
        main = ElementTree.fromstring(page[page.index("<main"):page.index("</main>") + 7])
        return main.find(f"article[@id='line-{len(lines)}']/div[@class='move']")

    def test_commitment_at_depth_zero(self):
        move = self.final_move([TRIAL])
        self.assertEqual(move.findtext("p/strong"), "OPEN")
        notes = ["".join(p.itertext()) for p in move.findall("p")]
        self.assertIn("Hypothetical local commitment · count(naturalwills,one)", notes)
        self.assertIn("Trial claims are hypothetical even at depth zero", " ".join(notes))

    def test_pooled_proofs_keep_trial_qualification(self):
        move = self.final_move(["Third uses 681", TRIAL, QUESTION])
        self.assertEqual(move.findtext("h2/code"), QUESTION)
        self.assertEqual(move.findtext("p/strong"), "BOTH")
        direct, opposite = move.findall("pre")
        self.assertIn("count(naturalwills,two)  ←  681 · Exposition", direct.text)
        self.assertIn("!count(naturalwills,two)  ←  naturalwillsOneExcludesTwo", opposite.text)
        self.assertIn("count(naturalwills,one)  ←  Monothelite, turn 2", opposite.text)
        notes = " ".join("".join(p.itertext()) for p in move.findall("p"))
        self.assertIn("Trial claims are hypothetical", notes)
        self.assertIn("Speaker names do not establish historical attribution", notes)

    def test_document_only_question(self):
        for lines in (["Third uses 681"], ["Third uses 681", TRIAL]):
            with self.subTest(lines=lines):
                move = self.final_move([*lines, "Third ? count(naturalwills,two)"])
                self.assertEqual(move.findtext("p/strong"), "SUPPORTED")
                self.assertNotIn("hypothetical", "".join(move.itertext()).lower())
