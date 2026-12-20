"""Check the quoted voices in the TEI and the hypothetical Collapse trial."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue
from casaubon.registry import ROOT


class MarcellusContextTests(unittest.TestCase):
    def setUp(self):
        guide = ROOT / "docs/studies/11-counterpositions.md"
        self.assertTrue(guide.is_file())
        self.study = guide.read_text(encoding="utf-8")

    def test_quotation_boundaries(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        ns = {"": "http://www.tei-c.org/ns/1.0"}

        def edition(key, work):
            filename = manifest["editions"][key]["file"]
            self.assertEqual(filename, f"tlg2018.{work}.1st1K-grc1.xml")
            xml = ET.parse(base / filename)
            self.assertEqual(xml.findtext(".//titleStmt/author", namespaces=ns),
                             "Eusebius of Caesarea")
            self.assertEqual(xml.findtext(".//imprint/date", namespaces=ns), "1906")
            self.assertIn(f"../../sources/_texts/first1k/{filename}", self.study)
            self.assertIn(f"{manifest['commit']}/data/tlg2018/{work}/{filename}", self.study)
            return xml.find("text/body/div[@type='edition']", ns)

        letter = edition("flacillus", "tlg008").find("div[@subtype='letter'][@n='1']", ns)
        self.assertIn("Φλακίλλῳ Εὐσέβιος", letter.findtext("head", namespaces=ns))
        label = letter.find("p/quote/label", ns)
        self.assertEqual(label.text, "(Nr. 115)")
        self.assertEqual(label.tail.strip(), "διὰ τὸ ἕνα γνωρίζειν θεόν,")
        self.assertIn(label.tail.strip(), self.study)
        chapter = edition("marcellus", "tlg007").find(
            "div[@subtype='book'][@n='2']/div[@subtype='chapter'][@n='2']", ns)
        quoted, transition, argument = [
            chapter.find(f"div[@subtype='section'][@n='{n}']/p", ns)
            for n in (40, 41, 42)
        ]
        label = quoted.find("quote/label", ns)
        self.assertEqual(label.text, "(Nr. 54)")
        sentence = "πρὸ γὰρ τοῦ τὸν κόσμον εἶναι ἦν ὁ λόγος ἐν τῷ πατρί."
        self.assertTrue(label.tail.strip().startswith(sentence))
        self.assertIn(sentence, self.study)
        self.assertIn("Μάρκελλος", transition.find("quote", ns).tail)
        condition = "εἰ γὰρ ἓν καὶ ταὐτὸν ἦν ὁ θεὸς καὶ ὁ ἐν αὐτῷ λόγος,"
        self.assertTrue(argument.text.startswith(condition))
        self.assertIn(condition, self.study)
        for ref in ("flacillus 1", "marcellus 2.2.40", "marcellus 2.2.41", "marcellus 2.2.42"):
            self.assertIn(f"-m casaubon.patristics {ref}", self.study)

    def test_identity_trial_and_essence_control(self):
        block = re.search(r"^```sh\npython3.12 -B dialogue.py <<'END'\n(.*?)^END$",
                          self.study, re.M | re.S)
        self.assertIsNotNone(block)
        moves = block[1].splitlines()
        original = (ROOT / "sources/11-counterpositions/dialogue.txt").read_text(
            encoding="utf-8").splitlines()
        reduced = [original[i - 1] for i in (5, 19, 20)]
        self.assertEqual([moves[0], *moves[-2:]], reduced)
        identity = "sameperson(word,father)"
        essence = "sameessence(word,father)"
        self.assertEqual(moves[1], f"Collapse ~ {identity}")
        self.assertIn(f"`Collapse + {essence}`", self.study)
        baseline = dialogue.run(reduced, quiet=True)
        self.assertEqual([s[2:4] for s in baseline.samples],
                         [(identity, "open"), (identity, "both")])
        for claim, verdict in ((identity, "both"), (essence, "opposed")):
            with self.subTest(claim=claim):
                trial = moves[:-2] + [f"Collapse + {claim}", moves[-1]]
                session = dialogue.run(trial, quiet=True)
                self.assertEqual([s[:4] for s in session.samples], [
                    ((), (), identity, "open"),
                    (("382",), (), identity, "opposed"),
                    ((), (), claim, "open"),
                    (("382",), (claim,), identity, verdict),
                ])
                self.assertEqual(session.turn(f"Collapse ? {claim}")[0].split()[0],
                                 "SUPPORTED")
