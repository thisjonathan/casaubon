"""Check Gregory's words in the TEI body and replay the study's count trial."""

import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue
from casaubon.registry import DOCS, ROOT


class ChalcedonContextTests(unittest.TestCase):
    def setUp(self):
        study = ROOT / "docs/studies/05-chalcedon.md"
        self.assertTrue(study.is_file())
        _, heading, rest = study.read_text(encoding="utf-8").partition(
            "## Does Gregory count natures when he pairs predicates?")
        self.assertTrue(heading, "Missing Gregory comparison")
        self.section = rest.split("\n## ", 1)[0]

    def test_predications_in_masons_chapters(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        self.assertIn("](../../sources/_texts/first1k/README.md)", self.section)
        # Open Greek and Latin, First1KGreek, Mason, CC BY-SA 4.0.
        # Unchanged phrases from the chapters linked in the study.
        for number, chapter, lines, phrases in (
            (29, 20, "2324-L2326", ("προσπήγνυται", "ἀλλὰ τῷ ξύλῳ τῆς ζωῆς ἀποκαθίστησιν")),
            (29, 18, "2047-L2049", ("τῇ θεότητι", "τῷ συνθέτῳ")),
            (30, 1, "116-L118", ("τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ",)),
            (30, 8, "941-L951", ("διπλοῦς", "αἱ φύσεις", "Παύλου λέγοντος ἄκουσον")),
        ):
            key = f"oration-{number}"
            with self.subTest(key=key, chapter=chapter):
                filename = manifest["editions"][key]["file"]
                source = (base / filename).read_text(encoding="utf-8")
                xml = ET.fromstring(source)
                header = xml.find("teiHeader/fileDesc", ns)
                for field in ("titleStmt/author", "titleStmt/title", "titleStmt/editor",
                              "sourceDesc//imprint/date", "publicationStmt/date"):
                    self.assertIn(header.findtext(field, namespaces=ns), " ".join(self.section.split()))
                self.assertNotIn(key, DOCS)
                self.assertIn(f"casaubon.patristics {key} {chapter}\n", self.section)
                upstream = f"/blob/{manifest['commit']}/data/tlg2022/{filename.split('.')[1]}/"
                self.assertIn(upstream + filename, self.section)
                label = f"[`{key}` §{chapter}](../../sources/_texts/first1k/{filename}#L{lines})"
                self.assertIn(label, self.section)
                paragraph = self.section.split(label, 1)[1].split("\n\n", 1)[0]
                body = xml.find(f"text/body/div[@type='edition']/div[@subtype='chapter']"
                                f"[@n='{chapter}']/p", ns)
                self.assertIsNotNone(body)
                # Direct text and tails exclude the edition's embedded commentary.
                raw = (body.text or "") + "".join(child.tail or "" for child in body)
                start, end = map(int, lines.split("-L"))
                cited = "\n".join(source.splitlines()[start - 1:end])
                for phrase in phrases:
                    self.assertIn(phrase, raw)
                    self.assertIn(phrase, cited)
                    self.assertIn(f"“{phrase}”", paragraph)

    def test_count_requires_an_extra_premise(self):
        block = re.search(r"```dialogue\n(.*?)\n```", self.section, re.S)
        self.assertIsNotNone(block)
        lines = block[1].splitlines()
        samples = dialogue.run(lines, quiet=True).samples
        one, two = "count(natures,one)", "count(natures,two)"
        grants = ("crucified(word,human)", "god(word)", "count(subjects,one)")
        expected = [((), grants[:i], grant, "open") for i, grant in enumerate(grants)]
        expected.extend([
            ((), grants, "suffered(word,human)", "supported"),
            ((), grants, two, "open"),
            ((), grants, one, "open"),
            ((), grants, two, "open"),
            ((), grants + (two,), one, "opposed"),
            ((), grants, one, "open"),
            (("451",), (), two, "supported"),
            (("451",), (), one, "opposed"),
        ])
        self.assertEqual([s[:4] for s in samples], expected)
        self.assertEqual([line.split("#")[1].strip() for line in lines if "#" in line],
                         [row[3].upper() for row in expected])
