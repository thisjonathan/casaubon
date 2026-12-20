"""Check the portrait comparison against the TEI and the printed questions."""
import json
import re
import unittest
from xml.etree import ElementTree

from casaubon.dialogue import Session
from casaubon.registry import DOCS, ROOT


class ImageContextTests(unittest.TestCase):
    def setUp(self):
        self.study = (ROOT / "docs/studies/08-images.md").read_text(encoding="utf-8")

    def test_image_in_the_narrators_voice(self):
        directory = ROOT / "sources/_texts/first1k"
        manifest = json.loads((directory / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["incarnation"]["file"]
        self.assertEqual(filename, "tlg2035.tlg002.1st1K-grc1.xml")
        self.assertNotIn("incarnation", DOCS)
        xml = ElementTree.parse(directory / filename)
        ns = {"t": "http://www.tei-c.org/ns/1.0"}
        author = xml.findtext(".//t:titleStmt/t:author", namespaces=ns)
        self.assertEqual(author, "Athanasius of Alexandria")
        chapter = xml.find(".//t:div[@subtype='chapter'][@n='14']", ns)
        self.assertIsNotNone(chapter)
        portrait, son = [
            chapter.find(f"t:div[@subtype='section'][@n='{n}']/t:p", ns)
            for n in (1, 2)
        ]
        self.assertIn("γραφείσης ἐν ξύλῳ μορφῆς", portrait.text)
        # The page break precedes the clause. Both Gospel quotations follow it.
        self.assertEqual([node.tag.split("}")[-1] for node in son], ["pb", "q", "q"])
        clause = "Υἱός, εἰκὼν ὦν τοῦ Πατρός, παρεγένετο"
        self.assertIn(clause, son[0].tail)
        self.assertIn("ἄνθρωπον ἀνακαινίσῃ", son[0].tail)
        for item in (author, clause, "§14.2", "casaubon.patristics incarnation 14.2",
                     f"../../sources/_texts/first1k/{filename}",
                     "../../sources/_texts/first1k/README.md", manifest["commit"],
                     "Open Greek and Latin", "CC BY-SA 4.0"):
            self.assertIn(item, self.study)

    def test_second_link_of_the_proposed_transfer(self):
        trial = re.search(r"^python3\.12 -B dialogue\.py <<'IMAGE'\n(.*?)^IMAGE$",
                          self.study, re.M | re.S)
        self.assertIsNotNone(trial, "Missing image comparison")
        moves = trial[1].splitlines()
        self.assertEqual(moves, [
            "use 787", "A ? represents(icon,word)", "A ? represents(word,father)",
            "A ? represents(icon,father)", "A ? honourreaches(icon,word)",
            "A ? honourreaches(icon,father)",
        ])
        session = Session()
        _, first, second, control, word, father = [session.turn(m) for m in moves]
        self.assertEqual(first[0], "SUPPORTED  represents(icon,word)")
        self.assertEqual(second, [
            "ILL-TYPED  represents argument 1 needs Image, got word (Person)."
        ])
        self.assertEqual(control, ["OPEN  represents(icon,father)"])
        self.assertEqual(word[0], "SUPPORTED  honourreaches(icon,word)")
        self.assertEqual(father, ["OPEN  honourreaches(icon,father)"])
        self.assertEqual(len(session.samples), 4)
