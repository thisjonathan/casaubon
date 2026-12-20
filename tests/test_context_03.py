"""Check Gregory's quotation and inference against §8 and the separate grants."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


class ProcessionContextTests(unittest.TestCase):
    def test_greek_quotations_against_local_sources(self):
        editions = ROOT / "sources/_texts/first1k"
        manifest = json.loads((editions / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["oration-31"]["file"]
        self.assertEqual(filename, "tlg2022.tlg011.1st1K-grc1.xml")
        xml = ET.parse(editions / filename)
        self.assertEqual(xml.findtext(".//{*}titleStmt/{*}author"), "Gregory of Nazianzus")
        self.assertEqual(xml.findtext(".//{*}titleStmt/{*}title"), "De Spiritu Sancto (Orat. 31)")
        chapter = xml.find(".//{*}body/{*}div/{*}div[@subtype='chapter'][@n='8']")
        self.assertIsNotNone(chapter)
        # Both clauses occur in the main text before the apparatus.
        line = chapter.find("./{*}p/{*}lb[@n='15']")
        self.assertIsNotNone(line)
        clauses = ("ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται· "
                   "ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα·")
        self.assertTrue(" ".join(line.tail.split()).startswith(clauses))
        notes = [n.text.split() for n in chapter.findall("./{*}p/{*}note") if n.text]
        self.assertIn(["John", "xv", "26."], [words[-3:] for words in notes])

        study = (ROOT / "docs/studies/03-constantinople.md").read_text(encoding="utf-8")
        creed = next(p.excerpt for p in catalog.load() if p.id == "constantinople-spirit")
        quotes = re.findall(r"^> ([\u0370-\u03ff\u1f00-\u1fff].*)$", study, re.M)
        self.assertIn(creed, quotes)
        self.assertIn(clauses, quotes)
        for quote in quotes:
            self.assertIn(quote, (creed, clauses))
        self.assertIn("Oration 31 §8", study)
        self.assertIn(f"../../sources/_texts/first1k/{filename}#L730", study)
        self.assertIn("casaubon.patristics oration-31 8", study)

    def test_procession_alone_and_letter_alone(self):
        proceeds = "proceeds(spirit,father)"
        created = "created(spirit)"
        self.assertEqual(set(DOCS["John1526"].claims), {proceeds})
        self.assertEqual(set(dialogue.close(["John1526"])), {proceeds})
        self.assertIn("!" + created, DOCS["382"].claims)
        for key, origin, creation in (("John1526", "supported", "open"),
                                      ("381", "supported", "open"),
                                      ("382", "open", "opposed")):
            with self.subTest(key=key):
                known = dialogue.close([key])
                self.assertEqual(dialogue.status(known, proceeds), origin)
                self.assertEqual(dialogue.status(known, created), creation)
