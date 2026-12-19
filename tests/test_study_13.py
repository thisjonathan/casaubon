"""Replay the Latin procession study and check the grounds of each attribution."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/13-procession.md"
FATHER, SON = "proceeds(spirit,father)", "proceeds(spirit,word)"
SOLE, JOINT = "soleorigin(spirit,father)", "jointorigin(spirit,father,word)"
ONE, TWO = "count(principles,one)", "count(principles,two)"


class ProcessionStudyTests(unittest.TestCase):
    def guide(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        return GUIDE.read_text(encoding="utf-8")

    def test_latin_and_direct_grants(self):
        guide = self.guide()
        passages = {p.document: p for p in catalog.load() if p.case == "13-procession"}
        for key, grants in (("John1526", {FATHER}),
                            ("Quicumque", {FATHER, SON, "!created(spirit)"}),
                            ("Augustine5", {ONE, JOINT})):
            passage = passages[key]
            self.assertEqual(passage.language, "la")
            self.assertEqual(set(passage.grants), grants)
            self.assertEqual(DOCS[key].claims.keys(), grants)
            for detail in (key, passage.id, passage.edition, passage.url, passage.locator,
                           passage.excerpt, passage.gloss, *DOCS[key].claims.values(), *grants):
                self.assertIn(detail, guide)

        creed = dialogue.close(("Quicumque",))
        augustine = dialogue.close(("Augustine5",))
        self.assertEqual(creed.keys() & augustine.keys(), {FATHER, SON})
        for claim, rule in ((FATHER, "jointfather"), (SON, "jointson")):
            self.assertFalse(creed[claim].premises)
            self.assertEqual(augustine[claim].origin.split(" · ")[0], rule)
            self.assertEqual(augustine[claim].premises, (augustine[JOINT],))
        self.assertEqual(augustine["!" + TWO].premises, (augustine[ONE],))

    def replay(self, block):
        session = dialogue.Session()
        for line in block.splitlines():
            reply = session.turn(line)
            move, _, comment = line.partition("#")
            if " ? " in move or " + " in move:
                self.assertEqual(reply[0], comment.strip(), line)
        self.assertEqual(session.snapshot().depth, 0)
        return [row[:4] for row in session.samples]

    def test_document_readings(self):
        blocks = re.findall(r"^```text\n(.*?)^```$", self.guide(), re.M | re.S)
        self.assertEqual(len(blocks), 3)
        john, creed, augustine = ("John1526",), ("Quicumque",), ("Augustine5",)
        pool = creed + augustine
        self.assertEqual(self.replay(blocks[0]), [
            (john, (), FATHER, "supported"),
            (john, (), SOLE, "open"),
            (john, (), SON, "open"),
            (creed, (), FATHER, "supported"),
            (creed, (), SON, "supported"),
            (creed, (), JOINT, "open"),
            (creed, (), ONE, "open"),
            (creed, (), TWO, "open"),
            (augustine, (), FATHER, "supported"),
            (augustine, (), SON, "supported"),
            (augustine, (), JOINT, "supported"),
            (augustine, (), ONE, "supported"),
            (augustine, (), TWO, "opposed"),
            (creed, (), TWO, "open"),
            (pool, (TWO,), TWO, "both"),
            (pool, (), TWO, "opposed"),
        ])
        self.assertEqual(self.replay(blocks[1]), [
            ((), (), ONE, "open"),
            ((), (ONE,), FATHER, "open"),
            ((), (ONE,), SON, "open"),
            ((), (ONE,), JOINT, "open"),
            ((), (ONE,), ONE, "supported"),
            ((), (ONE,), TWO, "opposed"),
            ((), (), JOINT, "open"),
            ((), (JOINT,), FATHER, "supported"),
            ((), (JOINT,), SON, "supported"),
            ((), (JOINT,), ONE, "open"),
            ((), (JOINT,), TWO, "open"),
            (john, (), SOLE, "open"),
            (john, (SOLE,), SON, "opposed"),
            (john, (SOLE,), ONE, "open"),
        ])

        denial = "!created(spirit)"
        collective = (denial, JOINT)
        comparison = self.replay(blocks[2])
        self.assertEqual(comparison, [
            (creed, (), FATHER, "supported"),
            (creed, (), SON, "supported"),
            (creed, (), ONE, "open"),
            (creed, (), TWO, "open"),
            (creed, (), SOLE, "open"),
            ((), (), denial, "open"),
            ((), (denial,), JOINT, "open"),
            ((), collective, FATHER, "supported"),
            ((), collective, SON, "supported"),
            ((), collective, ONE, "open"),
            ((), collective, TWO, "open"),
            ((), collective, SOLE, "opposed"),
        ])
        docs, local, _, _ = comparison[-1]
        known = dialogue.close(docs, dict.fromkeys(local, "C"))
        for claim, rule in ((FATHER, "jointfather"), (SON, "jointson"),
                            ("!" + SOLE, "jointnotsole")):
            self.assertEqual(known[claim].origin.split(" · ")[0], rule)
            self.assertEqual(known[claim].premises, (known[JOINT],))
