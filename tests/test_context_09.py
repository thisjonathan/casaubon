"""Compare the Florence study with the numbered TEI chapters and signed closures."""
import json
import unittest
from xml.etree import ElementTree

from casaubon import dialogue
from casaubon.registry import DOCS, ROOT


class FlorenceContextTests(unittest.TestCase):
    def setUp(self):
        study = ROOT / "docs/studies/09-florence.md"
        self.assertTrue(study.is_file())
        self.study = study.read_text(encoding="utf-8")

    def test_gregory_in_context(self):
        directory = ROOT / "sources/_texts/first1k"
        manifest = json.loads((directory / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["oration-31"]["file"]
        self.assertEqual(filename, "tlg2022.tlg011.1st1K-grc1.xml")
        xml = ElementTree.parse(directory / filename)
        author = xml.findtext(".//{*}titleStmt/{*}author")
        self.assertEqual(author, "Gregory of Nazianzus")
        self.assertEqual(xml.findtext(".//{*}titleStmt/{*}title"), "De Spiritu Sancto (Orat. 31)")
        self.assertEqual(xml.findtext(".//{*}imprint/{*}date"), "1899")
        self.assertEqual(xml.findtext(".//{*}publicationStmt/{*}date"), "2014")
        for item in (author, "Oration 31", "1899", "2014", "Open Greek and Latin",
                     "CC BY-SA 4.0", manifest["commit"], "../../sources/_texts/first1k/README.md"):
            self.assertIn(item, self.study)

        for number, lines, phrase in (
            (7, "663-L672", "ἢ ἀγέννητον πάντως, ἢ γεννητόν"),
            (8, "730-L802", "ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται"),
            (8, "730-L802", "οὐ γεννητόν, οὐχ υἱός"),
            (9, "805-L872", "τὸ γεγεννῆσθαι, καὶ τὸ ἐκπορεύεσθαι"),
            (14, "1257-L1320", "τὴν πρώτην αἰτίαν, καὶ τὴν μοναρχίαν"),
            (30, "2922-L2930", "μὴ τρεῖς ἀρχαὶ μεμερισμέναι πολυθέως παραδεχθῶσιν"),
        ):
            with self.subTest(chapter=number, phrase=phrase):
                path = f".//{{*}}body/{{*}}div/{{*}}div[@subtype='chapter'][@n='{number}']/{{*}}p"
                paragraph = xml.find(path)
                self.assertIsNotNone(paragraph)
                # The continuation after a note or page break belongs to the paragraph.
                body = (paragraph.text or "") + "".join(c.tail or "" for c in paragraph)
                self.assertIn(phrase, " ".join(body.split()))
                if number == 8:
                    notes = [" ".join(n.itertext()) for n in paragraph.findall("{*}note")]
                    self.assertTrue(any("John xv 26." in " ".join(n.split()) for n in notes))
                    self.assertIn("John 15:26", self.study)
                self.assertIn(f"[§{number}](../../sources/_texts/first1k/{filename}#L{lines})",
                              self.study)
                self.assertIn(phrase, self.study)

    def test_hypothetical_denial_of_three(self):
        session = dialogue.Session()
        three = "count(principles,three)"
        queries = (
            (three, "opposed"),
            ("count(principles,one)", "open"),
            ("count(principles,two)", "open"),
            ("jointorigin(spirit,father,word)", "open"),
        )
        lines = [f"Reader - {three}  # OPEN"]
        lines.extend(f"Reader ? {claim}  # {status.upper()}" for claim, status in queries)
        self.assertIn("```dialogue\n" + "\n".join(lines) + "\n```", self.study)
        for line in lines:
            session.turn(line)
        self.assertEqual([row[:4] for row in session.samples], [
            ((), (), "!" + three, "open"),
            *(((), ("!" + three,), claim, status) for claim, status in queries),
        ])

    def test_relations_and_counts(self):
        self.assertNotIn("oration-31", DOCS)
        for key, claim, expected in (
            ("381", "begotten(word,father)", "supported"),
            ("381", "begotten(spirit,father)", "open"),
            ("381", "count(principles,one)", "open"),
            ("382", "count(essences,one)", "supported"),
            ("382", "count(principles,one)", "open"),
            ("1439", "count(principles,one)", "supported"),
        ):
            with self.subTest(key=key, claim=claim):
                self.assertEqual(dialogue.status(dialogue.close((key,)), claim), expected)
                self.assertEqual(claim in DOCS[key].claims, expected == "supported")
                command = f"python3.12 -B -m casaubon source {key} '{claim}'"
                self.assertIn(f"{command}  # {expected.upper()}", self.study.splitlines())
