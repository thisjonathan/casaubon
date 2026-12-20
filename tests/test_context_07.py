"""Check the Nicomedia comparison against the TEI and the printed trial."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon.dialogue import Session
from casaubon.registry import DOCS, ROOT


class NicomediaTests(unittest.TestCase):
    def setUp(self):
        study = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(study.is_file())
        self.study = study.read_text(encoding="utf-8")

    def test_address_and_words_in_chapter_one_section_one(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        self.assertIn("](../../sources/_texts/first1k/README.md)", self.study)
        self.assertIn("Constantine writes to the church at Nicomedia", self.study)
        for key, kind, address, excerpts in (
            ("decrees-grc", "edition",
             "Κωνσταντῖνος Σεβαστὸς τῇ καθολικῇ ἐκκλησίᾳ Νικομηδέων.",
             ("υἱὸν δέ, τοῦτ᾿", "τὴν τοῦ πατρὸς βούλησιν")),
            ("decrees-lat", "translation",
             "Constantinus Augustus catholicae ecclesiae Nicomedensium.",
             ("filium autem, hoc est voluntatem patris",)),
        ):
            with self.subTest(key=key):
                filename = manifest["editions"][key]["file"]
                root = ET.parse(base / filename)
                header = root.find("teiHeader/fileDesc", ns)
                for field in ("titleStmt/author", "titleStmt/title", "publicationStmt/date",
                              "sourceDesc//imprint/date"):
                    self.assertIn(header.findtext(field, namespaces=ns), self.study)
                section = root.find(
                    f"text/body/div[@type='{kind}']/div[@subtype='chapter'][@n='1']"
                    "/div[@subtype='section'][@n='1']", ns)
                self.assertIsNotNone(section)
                paragraphs = section.findall("p", ns)
                self.assertTrue(any(address in (p.text or "") for p in paragraphs))
                # The words resume after the page break, outside the Greek notes.
                page = section.find("p/pb[@n='193']", ns)
                self.assertIsNotNone(page)
                self.assertNotIn(key, DOCS)
                self.assertIn(f"casaubon.patristics {key} 1.1", self.study)
                self.assertIn(f"](../../sources/_texts/first1k/{filename})", self.study)
                upstream = f"/blob/{manifest['commit']}/data/tlg2035/tlg003/{filename}"
                self.assertIn(upstream, self.study)
                for excerpt in excerpts:
                    self.assertIn(excerpt, page.tail)
                    self.assertIn(f"“{excerpt}”", self.study)

    def test_report_and_commitment(self):
        trial = re.search(r"^python3\.12 -B dialogue\.py <<'END'\n(.*?)^END$",
                          self.study, re.MULTILINE | re.DOTALL)
        self.assertIsNotNone(trial, "Missing Nicomedia dialogue trial")
        session = Session()
        personal = "count(personalwills,one)"
        replies = [session.turn(move) for move in trial[1].splitlines()]
        self.assertEqual(replies[1], [f"REPORTED  {personal}  (no commitment)"])
        self.assertEqual([row[:4] for row in session.samples], [
            (("681",), (), personal, "open"),
            (("681",), (), personal, "open"),
            (("681",), (personal,), personal, "supported"),
            (("681",), (personal,), "count(naturalwills,one)", "opposed"),
        ])
