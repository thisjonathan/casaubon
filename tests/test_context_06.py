"""Check the two voices in Against the Arians III and the study's count trial."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue
from casaubon.registry import DOCS, ROOT


class OneNatureContextTests(unittest.TestCase):
    def setUp(self):
        study = ROOT / "docs/studies/06-one-nature.md"
        self.assertTrue(study.is_file())
        _, heading, rest = study.read_text(encoding="utf-8").partition(
            "## What does Athanasius count?")
        self.assertTrue(heading, "Missing comparison with Against the Arians III")
        self.section = rest.split("\n## ", 1)[0]

    def test_quotation_and_explanation_in_brights_chapters(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["arians-3"]["file"]
        source = (base / filename).read_text(encoding="utf-8")
        xml = ET.fromstring(source)
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        header = xml.find("teiHeader/fileDesc", ns)
        for path in ("titleStmt/author", "titleStmt/title", "titleStmt/editor",
                     "sourceDesc//imprint/date", "publicationStmt/date"):
            self.assertIn(header.findtext(path, namespaces=ns), " ".join(self.section.split()))
        self.assertIn("](../../sources/_texts/first1k/README.md)", self.section)
        self.assertIn(f"/blob/{manifest['commit']}/data/tlg2035/tlg132/{filename}", self.section)
        self.assertIn(header.find("publicationStmt/availability/licence", ns).get("target"),
                      self.section)
        self.assertNotIn("arians-3", DOCS)

        # Unchanged excerpts from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
        # Edition, upstream link and licence are given in the study.
        for chapter, start, end, phrases in (
            (3, 211, 214, ("ἐγὼ καὶ ὁ Πατὴρ ἕν ἐσμεν", "ἑνότητα τῆς οὐσίας")),
            (4, 218, 243, ("δύο μέν εἰσιν", "Μία δὲ ἡ φύσις")),
        ):
            with self.subTest(chapter=chapter):
                label = f"[`arians-3` §{chapter}](../../sources/_texts/first1k/{filename}#L{start}-L{end})"
                self.assertIn(label, self.section)
                self.assertIn(f"casaubon.patristics arians-3 {chapter}\n", self.section)
                paragraph = self.section.split(label, 1)[1].split("\n\n", 1)[0]
                body = xml.find(f"text/body/div[@type='edition']/div[@subtype='chapter']"
                                f"[@n='{chapter}']/p", ns)
                self.assertIsNotNone(body)
                # Keep the prose on either side of marginal references.
                prose = (body.text or "") + "".join(child.tail or "" for child in body)
                cited = "\n".join(source.splitlines()[start - 1:end])
                if chapter == 3:
                    self.assertIn('type="marginal">John x. 30.</note>', cited)
                    self.assertIn('type="marginal">Ib. xiv. 10.</note>', cited)
                else:
                    self.assertIn("χωρὶς τοῦ λέγεσθαι ‘Πατήρ·’", prose)
                    self.assertIn("χωρὶς τοῦ λέγεσθαι ‘Πατήρ·’", cited)
                for phrase in phrases:
                    self.assertIn(phrase, prose)
                    self.assertIn(phrase, cited)
                    self.assertIn(f"“{phrase}”", paragraph)

    def test_only_the_added_count_excludes_two(self):
        block = re.search(r"```dialogue\n(.*?)\n```", self.section, re.S)
        self.assertIsNotNone(block)
        lines = block[1].splitlines()
        session = dialogue.run(lines, quiet=True)
        relation = ("sameessence(word,father)",)
        one, two = "count(natures,one)", "count(natures,two)"
        self.assertEqual([row[:4] for row in session.samples], [
            ((), (), relation[0], "open"),
            ((), relation, "united", "open"),
            ((), relation, "fusion", "open"),
            ((), relation, one, "open"),
            ((), relation, two, "open"),
            ((), relation, one, "open"),
            ((), relation + (one,), two, "opposed"),
            ((), relation, two, "open"),
        ])
        self.assertEqual([line.partition("#")[2].strip() for line in lines if " ? " in line],
                         ["OPEN", "OPEN", "OPEN", "OPEN", "OPPOSED", "OPEN"])
        self.assertFalse(session.stack)

    def test_one_essence_and_one_nature_in_separate_suppositions(self):
        relation = "sameessence(word,father)"
        essence, nature = "count(essences,one)", "count(natures,one)"
        two = "count(natures,two)"
        self.assertEqual(DOCS["553"].claims[essence], "Anathema 1")
        self.assertEqual(DOCS["553"].claims[two], "Anathemas 7–8")
        self.assertNotIn(nature, DOCS["553"].claims)

        blocks = re.findall(r"```dialogue\n(.*?)\n```", self.section, re.S)
        controls = [block for block in blocks if essence in block]
        self.assertEqual(len(controls), 1, "Expected a separate one-essence control")
        moves = list(dialogue.iter_history(controls[0].splitlines()))
        questions = [move for move in moves if move.op == "?"]
        self.assertEqual([row[:4] for move in questions for row in move.samples], [
            ((), (relation, essence), two, "open"),
            ((), (relation, nature), two, "opposed"),
            ((), (relation,), two, "open"),
        ])
        self.assertEqual([move.text.partition("#")[2].strip() for move in questions],
                         ["OPEN", "OPPOSED", "OPEN"])
        restored = [move.after for move in moves if move.op == "pop"]
        self.assertEqual(len(restored), 2)
        for state in restored:
            self.assertEqual(state.depth, 0)
            self.assertEqual(state.books, ())
            self.assertEqual(state.voices, moves[0].after.voices)
            self.assertEqual(tuple(state.voices["R"].claims), (relation,))
