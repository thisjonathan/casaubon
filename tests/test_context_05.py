"""Check Gregory's words against the TEI body and replay both trials."""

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

    def test_new_adam_continuation_and_masons_note(self):
        filename = "tlg2022.tlg010.1st1K-grc1.xml"
        source = (ROOT / "sources/_texts/first1k" / filename).read_text(encoding="utf-8")
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        paragraph = ET.fromstring(source).find(
            "text/body/div[@type='edition']/div[@subtype='chapter'][@n='1']/p", ns)
        self.assertIsNotNone(paragraph)
        raw = (paragraph.text or "") + "".join(child.tail or "" for child in paragraph)
        # Oration 30 §1, same edition and license as above. The page breaks after κατὰ.
        continuation = "καὶ θεῷ παθητῷ κατὰ τῆς ἁμαρτίας"
        self.assertIn("τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ " + continuation, " ".join(raw.split()))
        notes = [n.text for n in paragraph.findall("note[@type='footnote']", ns)
                 if n.text.startswith("ib. θεῷ παθητῷ]")]
        self.assertEqual(len(notes), 1)
        self.assertIn(notes[0], "\n".join(source.splitlines()[151:157]))
        self.assertIn("the Godhead of Christ", notes[0])
        self.assertIn("the Divine Person", notes[0])
        self.assertNotIn("the Divine Person", raw)
        self.assertIn(f"“{continuation}”", self.section)
        self.assertIn(f"{filename}#L160)", self.section)
        self.assertIn(f"[Mason’s note](../../sources/_texts/first1k/{filename}#L152-L157)",
                      self.section)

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

    def test_divine_person_and_respect(self):
        blocks = re.findall(r"```dialogue\n(.*?)\n```", self.section, re.S)
        self.assertEqual(len(blocks), 2, "Expected a continuation of the count trial")
        first, trial = (block.splitlines() for block in blocks)
        session = dialogue.run(first, quiet=True)
        start = len(session.samples)
        for line in trial:
            session.turn(line)
        grants = ("crucified(word,human)", "god(word)", "count(subjects,one)")
        claim = "suffered(word,divine)"
        added = grants + (claim,)
        council = ("451",)
        expected = [
            ((), grants, claim, "open"),
            (council, (), claim, "opposed"),
            ((), grants, claim, "open"),
            ((), added, claim, "supported"),
            ((), added, "count(natures,two)", "open"),
            (council, added, claim, "both"),
            ((), grants, claim, "open"),
            (council, grants, claim, "opposed"),
        ]
        self.assertEqual([s[:4] for s in session.samples[start:]], expected)
        self.assertEqual([line.partition("#")[2].strip() for line in trial if "#" in line],
                         [row[3].upper() for row in expected])

    def mason_control(self):
        study = (ROOT / "docs/studies/05-chalcedon.md").read_text(encoding="utf-8")
        _, heading, rest = study.partition("\n## Mason control ")
        self.assertTrue(heading, "Missing Mason control heading")
        control = re.search(r"^```dialogue\n(.*?)\n```", rest.split("\n## ", 1)[0], re.M | re.S)
        self.assertIsNotNone(control, "Missing standalone Mason control")
        return control[1]

    def test_mason_control_locates_the_clash(self):
        control = self.mason_control()
        original = re.findall(r"```dialogue\n(.*?)\n```", self.section, re.S)
        claim = "suffered(word,divine)"
        denial = "!" + claim
        grants = ("crucified(word,human)", "god(word)", "count(subjects,one)")
        pooled = ["opposed", "both", "opposed"]
        pooled_signs = []
        for transcript, extra, private in (
            ("\n".join(original), (), ["open", "supported", "open"]),
            (control, (denial,), pooled),
        ):
            with self.subTest(extra=extra):
                session = dialogue.Session()
                signs = []
                answers, pools, common, commitments = [], [], [], []
                for line in transcript.splitlines():
                    move = line.partition("#")[0].strip()
                    start = len(session.samples)
                    session.turn(line)
                    rows = session.samples[start:]
                    if extra and rows:
                        self.assertEqual(line.partition("#")[2].split(),
                                         [row[3].upper() for row in rows])
                    if move == f"P + {claim}":
                        commitments.extend(row[:4] for row in rows)
                    if move == f"P ? {claim}":
                        answers.append(rows[0][3])
                        self.assertEqual(session.context(("C",)), (("451",), {}))
                        p = dialogue.close(*session.context(("P",)))
                        c = dialogue.close(*session.context(("C",)))
                        common.append(p.keys() & c.keys() & {claim, denial})
                        pool = dialogue.close(*session.context(("P", "C")))
                        signs.append(set(pool))
                        pools.append(dialogue.status(pool, claim))
                pooled_signs.append(signs)
                self.assertFalse(session.stack)
                expected = [((), grants + extra, claim, private[0])]
                if extra:
                    expected.append(((), grants + extra + (claim,), claim, "both"))
                self.assertEqual(commitments, expected)
                self.assertEqual(answers, private)
                self.assertEqual(pools, pooled)
                self.assertEqual(common, [set(extra)] * 3)
                if extra:
                    count = "count(natures,two)"
                    self.assertEqual([s[:4] for s in session.samples if s[2] == count],
                                     [((), grants + extra + (claim,), count, "open")])
                    self.assertEqual([s[3] for s in session.samples if s[0] and s[1]], pooled)
        self.assertEqual(pooled_signs[0], pooled_signs[1])

    def test_mason_private_and_pooled_denial_sources(self):
        claim = "suffered(word,divine)"
        denial = "!" + claim
        session = dialogue.Session()
        reports = []
        for line in self.mason_control().splitlines():
            move = line.partition("#")[0].strip()
            reply = session.turn(line)
            if session.stack and move.endswith(f" ? {claim}"):
                reports.append((move, reply))
        self.assertEqual([move for move, _ in reports],
                         [f"{who} ? {claim}" for who in ("P", "C", "P&C")])
        private, council, pooled = [reply for _, reply in reports]
        self.assertEqual(council[0], f"OPPOSED  {claim}")
        self.assertEqual(private[0], pooled[0])
        self.assertEqual(private[0], f"BOTH  {claim}")
        self.assertIn(f"  {claim}  ←  P, turn ", "\n".join(private))
        self.assertIn(f"  {denial}  ←  P, turn ", "\n".join(private))
        self.assertIn(f"  {denial}  ←  451 · Definition, exclusions", council)
        self.assertEqual(pooled, [private[0], private[1], council[1]])
