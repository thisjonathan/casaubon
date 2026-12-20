"""Check the Florence citations and replay the guide in a fresh session."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/09-florence.md"


class FlorenceStudyTests(unittest.TestCase):
    def test_passages_and_grants(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passages = {p.id: p for p in catalog.load()}
        for key, entry in (("381", "constantinople-spirit"), ("1439", "florence-principle")):
            passage = passages[entry]
            self.assertEqual(passage.document, key)
            for detail in (entry, passage.edition, passage.url, passage.locator,
                           passage.excerpt, passage.gloss, DOCS[key].url):
                self.assertIn(detail, guide)
            for grant in passage.grants:
                self.assertIn(grant, guide)
                self.assertIn(DOCS[key].claims[grant], guide)
        common = dialogue.close(("381",)).keys() & dialogue.close(("1439",)).keys()
        self.assertEqual(common, {"proceeds(spirit,father)"})

    def test_exclusive_reading_in_381_and_john(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        target = "13-procession.md#withhold-one-premise-at-a-time"
        self.assertIn(target, re.findall(r"\]\(([^)]+)\)", guide))
        study = GUIDE.with_name(target.split("#")[0])
        self.assertTrue(study.is_file(), study)
        article = study.read_text(encoding="utf-8")
        headings = re.findall(r"^## (.+)$", article, re.MULTILINE)
        self.assertIn(target.split("#")[1], [h.lower().replace(" ", "-") for h in headings])

        father, son = "proceeds(spirit,father)", "proceeds(spirit,word)"
        sole, one = "soleorigin(spirit,father)", "count(principles,one)"
        john = {p.id: p for p in catalog.load()}["john-spirit"]
        self.assertEqual(john.document, "John1526")
        self.assertEqual(set(john.grants), {father})
        self.assertIn(john.excerpt, article)
        for key in ("381", john.document):
            with self.subTest(document=key):
                self.assertIn(key, guide)
                self.assertIn(father, DOCS[key].claims)
                for local, expected in (({}, "open"), ({sole: "trial"}, "opposed")):
                    known = dialogue.close((key,), local)
                    self.assertEqual(dialogue.status(known, father), "supported")
                    self.assertEqual(dialogue.status(known, son), expected)
                    self.assertEqual(dialogue.status(known, one), "open")

    def test_printed_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        session = dialogue.Session()
        for line in blocks[0].splitlines():
            reply = session.turn(line)
            move, _, expected = line.partition("#")
            if any(op in move for op in (" ? ", " + ", " - ")):
                self.assertEqual(reply[0].removeprefix("BEFORE COMMITMENT  ").split()[0],
                                 expected.strip(), line)

        creed, union, pool = ("381",), ("1439",), ("381", "1439")
        father, son = "proceeds(spirit,father)", "proceeds(spirit,word)"
        sole, joint = "soleorigin(spirit,father)", "jointorigin(spirit,father,word)"
        one, two = "count(principles,one)", "count(principles,two)"
        self.assertEqual([row[:4] for row in session.samples], [
            (creed, (), father, "supported"),
            (union, (), father, "supported"),
            (creed, (), sole, "open"),
            (creed, (), son, "open"),
            (union, (), son, "supported"),
            (union, (), sole, "opposed"),
            (union, (), joint, "supported"),
            (union, (), one, "supported"),
            (union, (), two, "opposed"),
            (pool, (), joint, "supported"),
            (creed, (), sole, "open"),
            (creed, (sole,), son, "opposed"),
            (creed, (sole,), joint, "opposed"),
            (pool, (sole,), joint, "both"),
            (pool, (), joint, "supported"),
            (creed, (), "!" + sole, "open"),
            (creed, ("!" + sole,), joint, "open"),
            (creed, (), "!" + son, "open"),
            (creed, ("!" + son,), son, "opposed"),
            (creed, ("!" + son,), sole, "open"),
            (creed, ("!" + son,), joint, "open"),
            (pool, ("!" + son,), son, "both"),
            (pool, ("!" + son,), joint, "supported"),
            (creed, (), son, "open"),
            ((), (), joint, "open"),
            ((), (joint,), son, "supported"),
            ((), (joint,), one, "open"),
            ((), (joint,), two, "open"),
            ((), (), one, "open"),
            ((), (one,), joint, "open"),
            ((), (one,), two, "opposed"),
        ])
        self.assertEqual(session.context(("GreekText",)), (creed, {}))
        self.assertEqual(session.context(("UnionText",)), (union, {}))
        self.assertEqual(tuple(session.context(("CountOnly",))[1]), (one,))
        self.assertEqual(session.stack, [])
