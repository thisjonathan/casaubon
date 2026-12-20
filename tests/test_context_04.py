"""Check the attribution in 18.1 and the limits of the hypothetical reading."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon.dialogue import Session
from casaubon.registry import DOCS, ROOT


class IncarnationContextTests(unittest.TestCase):
    def setUp(self):
        study = ROOT / "docs/studies/04-ephesus.md"
        self.assertTrue(study.is_file())
        sections = study.read_text(encoding="utf-8").split("\n## ")
        matches = [s for s in sections if "incarnation 18.1" in s]
        self.assertEqual(len(matches), 1, "Expected one comparison with incarnation 18.1")
        self.section = matches[0]

    def test_ownership_clause_in_authorial_prose(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["incarnation"]["file"]
        self.assertEqual(filename, "tlg2035.tlg002.1st1K-grc1.xml")
        self.assertNotIn("incarnation", DOCS)
        xml = ET.parse(base / filename)
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        header = xml.find("teiHeader/fileDesc", ns)
        for field in ("titleStmt/author", "titleStmt/title", "titleStmt/editor",
                      "sourceDesc//imprint/date", "publicationStmt/publisher"):
            self.assertIn(header.findtext(field, namespaces=ns), self.section)
        self.assertIn(header.find("publicationStmt/date", ns).get("when"), self.section)
        self.assertIn(f"/blob/{manifest['commit']}/data/tlg2035/tlg002/{filename}", self.section)
        self.assertIn("](../../sources/_texts/first1k/README.md)", self.section)
        self.assertIn(f"](../../sources/_texts/first1k/{filename}#L331-L333)", self.section)
        self.assertIn("casaubon.patristics incarnation 18.1", self.section)
        paragraph = xml.find(
            "text/body/div[@type='edition']/div[@subtype='chapter'][@n='18']"
            "/div[@subtype='section'][@n='1']/p", ns)
        self.assertIsNotNone(paragraph)
        # Direct paragraph text before the page break excludes embedded quotations.
        clause = ("λέγεται δὲ περὶ αὐτοῦ ταῦτα, ἐπειδὴ καὶ τὸ σῶμα ἐσθίον καὶ "
                  "τικτόμενον καὶ πάσχον, οὐχ ἑτέρου τινός, ἀλλὰ τοῦ Κυρίου ἦν·")
        self.assertIn(clause, paragraph.text)
        self.assertEqual(re.findall(r"^> (.*)$", self.section, re.M), [clause])

    def test_suffering_does_not_supply_marys_place_in_the_birth(self):
        blocks = re.findall(r"^```\n(.*?)^```$", self.section, re.M | re.S)
        self.assertEqual(len(blocks), 1)
        session = Session()
        for line in blocks[0].splitlines():
            reply = session.turn(line)
        base = ("god(word)", "suffered(word,human)")
        birth, title = "born(word,mary,human)", "theotokos(mary)"
        self.assertEqual([row[:4] for row in session.samples], [
            ((), (), base[0], "open"),
            ((), base[:1], base[1], "open"),
            ((), base, "sameperson(child,word)", "open"),
            ((), base, birth, "open"),
            ((), base, title, "open"),
            ((), base, birth, "open"),
            ((), base + (birth,), title, "supported"),
        ])
        self.assertIn("←  title ·", reply[1])
        self.assertEqual([line.split("←")[0].strip() for line in reply[2:]],
                         [birth, "god(word)"])
