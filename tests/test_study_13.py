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

    def test_florence_comparison(self):
        guide = self.guide()
        target = "09-florence.md"
        self.assertIn(target, re.findall(r"\]\(([^)]+)\)", guide))
        study = GUIDE.with_name(target)
        self.assertTrue(study.is_file(), study)
        passages = {p.id: p for p in catalog.load()}
        self.assertIn("florence-principle", passages)
        florence = passages["florence-principle"]
        self.assertIn(florence.excerpt, study.read_text(encoding="utf-8"))
        for phrase in ("ex utroque", "tamquam ab uno principio"):
            self.assertIn(phrase, florence.excerpt)
            self.assertIn(phrase, guide)
        self.assertEqual(florence.document, "1439")
        self.assertEqual(set(florence.grants), {JOINT, ONE})
        for key in (florence.document, "Augustine5"):
            self.assertEqual(set(DOCS[key].claims), {JOINT, ONE})
            known = dialogue.close((key,))
            self.assertEqual(known[SON].premises, (known[JOINT],))
            self.assertEqual(known["!" + TWO].premises, (known[ONE],))

    def replay(self, block):
        session = dialogue.Session()
        for line in block.splitlines():
            reply = session.turn(line)
            move, _, comment = line.partition("#")
            if " ? " in move or " + " in move:
                self.assertEqual(reply[0], comment.strip(), line)
        self.assertEqual(session.snapshot().depth, 0)
        return [row[:4] for row in session.samples]

    def transcripts(self):
        blocks = re.findall(r"^```text\n(.*?)^```$", self.guide(), re.M | re.S)
        self.assertEqual(len(blocks), 4)
        return blocks

    def test_document_readings(self):
        blocks = self.transcripts()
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

    def test_reversible_exclusivity(self):
        session = dialogue.Session()
        lines = (line for line in self.transcripts()[3].splitlines()
                 if line.partition("#")[0].strip())

        def turn(expected, judgment=None):
            line = next(lines, "")
            move, _, comment = line.partition("#")
            self.assertEqual(move.strip(), expected)
            reply = session.turn(line)
            if judgment:
                self.assertEqual(reply[0], judgment)
                self.assertEqual(comment.strip(), judgment)
            return [r for r in reply if r.startswith("BOTH  ")]

        turn("Q uses Quicumque")
        turn("C + !created(spirit)", "BEFORE COMMITMENT  OPEN  !created(spirit)")
        turn(f"C + {JOINT}", f"BEFORE COMMITMENT  OPEN  {JOINT}")
        before = session.snapshot()
        turn("push")
        q = turn(f"Q + {SOLE}", f"BEFORE COMMITMENT  OPEN  {SOLE}")
        c = turn(f"C + {SOLE}", f"BEFORE COMMITMENT  OPPOSED  {SOLE}")
        self.assertEqual(q, [f"BOTH  {SON}"])
        self.assertCountEqual(c, [f"BOTH  {p}" for p in (SON, JOINT, SOLE)])
        turn(f"Q ? {JOINT}", f"OPPOSED  {JOINT}")
        turn(f"C ? {JOINT}", f"BOTH  {JOINT}")
        turn("pop")
        after = session.snapshot()
        self.assertEqual(after.depth, 0)
        self.assertEqual(after.books, before.books)
        self.assertEqual(after.voices, before.voices)
        turn(f"Q ? {JOINT}", f"OPEN  {JOINT}")
        turn(f"C ? {JOINT}", f"SUPPORTED  {JOINT}")
        self.assertIsNone(next(lines, None))
