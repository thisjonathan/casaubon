"""Open Greek and Latin, First1KGreek, CC BY-SA 4.0, unchanged excerpts.
Klostermann, Letter 1 and Against Marcellus 1.4.23, 28–29. Links in the study.
"""
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/two-speakers.md"


class TwoSpeakersTests(unittest.TestCase):
    def test_route_and_quotation_boundary(self):
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/two-speakers.md)"
        self.assertEqual(guide.count(link), 1)
        self.assertIn(link, guide.partition("## 325–382")[2].split("\n## ")[0])
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        for path in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in path:
                self.assertTrue((STUDY.parent / path).is_file(), path)
        self.assertIn("first1k/README.md#editions-and-reuse", study)

        def section(key, work, ref, lines):
            name = f"tlg2018.tlg{work}.1st1K-grc1.xml"
            self.assertIn(f"](../../sources/_texts/first1k/{name}#{lines})", study)
            self.assertIn(f"python3.12 -B -m casaubon.patristics {key} {ref}\n", study)
            raw = (ROOT / "sources/_texts/first1k" / name).read_bytes()
            node = ET.fromstring(raw).find(".//{*}body/{*}div")
            for number in ref.split("."):
                node = node.find(f"{{*}}div[@n='{number}']")
            start, end = map(int, lines[1:].split("-L"))
            linked = "\n".join(raw.decode().splitlines()[start - 1:end])
            reading = patristics.read_edition(key)[2][ref]

            def check(run, *phrases):
                for phrase in phrases:
                    self.assertIn(phrase, run)
                    self.assertIn(phrase, linked)
                    self.assertIn(phrase, reading)
                    self.assertIn(f"*{phrase}*", study)

            return node, reading, check

        letter, reading, check = section("flacillus", "008", "1", "L130-L134")
        self.assertIn("Φλακίλλῳ Εὐσέβιος", letter.findtext("{*}head"))
        self.assertNotIn("Φλακίλλῳ", reading)
        check(letter.findtext("{*}p"), "μόνῃ τῇ παραθέσει", "δίχα πάσης ἀντιρρήσεως")
        check(letter.find("{*}p/{*}quote").tail, "κρίνειας ἂν αὐτὸς ἐντυγχάνων")
        named, _, check = section("marcellus", "007", "1.4.23", "L477-L478")
        check(named.find("{*}p/{*}quote").tail, "ὁ Μάρκελλος")
        previous, _, check = section("marcellus", "007", "1.4.28", "L492-L493")
        previous_label = previous.find("{*}p/{*}quote/{*}label")
        self.assertEqual(previous_label.text, "(Nr. 15)")
        reported = "πρὸ τῶν αἰώνων γεγενῆσθαι τὸν λόγον"
        check(previous_label.tail, "Ἀστερίου γὰρ εἰρηκότος", reported,
              "μὴ μόνον αὐτὸν τοῦ πράγματος, ἀλλὰ καὶ τοῦ γράμματος διαμαρτεῖν")
        current, reading, check = section("marcellus", "007", "1.4.29", "L495-L496")
        paragraph = current.find("{*}p")
        summary = "πρὸ τῶν αἰώνων γεγενῆσθαι τὸν υἱόν"
        self.assertNotIn(summary, previous_label.tail)
        self.assertNotIn(reported, paragraph.text)
        self.assertIn("εἰς ἀνατροπὴν τοῦ " + summary, paragraph.text)
        check(paragraph.text, "προσθεὶς ἕτερα", "εἰς ἀνατροπὴν", summary,
              "ἐπιλέγει αὐτοῖς ῥήμασιν")
        quote = paragraph.find("{*}quote")
        label = quote.find("{*}label")
        self.assertEqual(label.text, "(Nr. 79)")
        check(label.tail, "ἀξιῶ", "πλείονας ἀποδείξεις προσθεῖναι")
        # Searching the paragraph finds the proposition even outside the excerpt.
        self.assertIn(summary, reading)
        self.assertNotIn(summary, "".join(quote.itertext()))

    def test_hypothetical_denial(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        self.assertTrue({"flacillus", "marcellus"}.isdisjoint(DOCS))
        trial = study.partition("```text\n")[2].partition("\n```")[0].splitlines()
        q = "beforeages(word)"
        self.assertEqual(trial, ["use none", f"A ? {q}", f"A - {q}", f"A ? {q}",
                                 "A ? priorabsence(word)"])
        moves = list(dialogue.iter_history(trial))
        self.assertEqual(re.findall(r"`(OPEN|OPPOSED)`", study), ["OPEN", "OPPOSED", "OPEN"])
        self.assertEqual(moves[1].samples[0][:2], ((), ()))
        self.assertEqual(moves[3].samples[0][:2], ((), ("!" + q,)))
        self.assertEqual([moves[i].reply[0] for i in (1, 3, 4)],
                         [f"OPEN  {q}", f"OPPOSED  {q}", "OPEN  priorabsence(word)"])
