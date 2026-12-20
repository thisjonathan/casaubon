"""Check Oration 30 against the TEI and replay the study's conditional."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue
from casaubon.registry import DOCS, ROOT


class GregoryContextTests(unittest.TestCase):
    def setUp(self):
        study = ROOT / "docs/studies/12-gregory.md"
        self.assertTrue(study.is_file())
        self.study = study.read_text(encoding="utf-8")

    def test_oration_passages(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["oration-30"]["file"]
        self.assertEqual(filename, "tlg2022.tlg010.1st1K-grc1.xml")
        self.assertNotIn("oration-30", DOCS)
        xml = ET.parse(base / filename)
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        for path, expected in (
            ("titleStmt/title", "De Filio (Orat. 30)"),
            ("titleStmt/author", "Gregorius Nazianzenus"),
            ("titleStmt/editor", "Arthur James Mason"),
            ("imprint/date", "1899"),
            ("publicationStmt/date", "2014"),
        ):
            self.assertEqual(xml.findtext(".//" + path, namespaces=ns), expected)
            self.assertIn(expected, self.study)
        for link in (f"../../sources/_texts/first1k/{filename}",
                     "../../sources/_texts/first1k/README.md",
                     f"{manifest['commit']}/data/tlg2022/tlg010/{filename}",
                     xml.find(".//licence", ns).get("target")):
            self.assertIn(link, self.study)

        body = xml.find("text/body/div[@type='edition']", ns)
        self.assertEqual(body.get("n"), "urn:cts:greekLit:tlg2022.tlg010.1st1K-grc1")
        for number, phrases in (
            (1, ("τῇ θεότητι", "τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ")),
            (15, ("Δέκατον αὐτοῖς", "γινώσκει μέν, ὡς θεός, ἀγνοεῖν δέ φησιν, ὡς ἄνθρωπος")),
            (21, ("τὸ κατακριθὲν ὅλον", "σῶμα, ψυχή, νοῦς")),
        ):
            chapter = body.find(f"div[@subtype='chapter'][@n='{number}']", ns)
            self.assertIsNotNone(chapter)
            # Only direct paragraph text and tails, never the apparatus.
            p = chapter.find("p", ns)
            prose = " ".join(((p.text or "") + "".join(c.tail or "" for c in p)).split())
            self.assertIn(f"-m casaubon.patristics oration-30 {number}\n", self.study)
            paragraph = next((s for s in self.study.split("\n\n")
                              if s.startswith(f"**§{number}**")), "")
            for phrase in phrases:
                self.assertIn(phrase, prose)
                self.assertIn(phrase, paragraph)

    def test_objection_with_and_without_maxim(self):
        block = re.search(r"^```dialogue\n(Trial .*?)^```$", self.study, re.M | re.S)
        self.assertIsNotNone(block)
        moves = block[1].splitlines()
        mind, healed, maxim = "mind(word)", "healed(intellect)", "requires(intellect)"
        clash = (mind, "!" + mind)
        session = dialogue.run(moves, quiet=True)
        self.assertEqual([s[:4] for s in session.samples], [
            ((), (), mind, "open"),
            ((), (mind,), "!" + mind, "opposed"),
            ((), clash, mind, "both"),
            ((), clash, healed, "open"),
            ((), clash, maxim, "open"),
            ((), clash + (maxim,), healed, "opposed"),
        ])
        known = dialogue.close(*session.context(("Trial",)))
        self.assertEqual([p.claim for p in known["!" + healed].premises],
                         [maxim, "!" + mind])
        without_objection = dialogue.run(moves[:1] + moves[2:], quiet=True)
        self.assertEqual([s[:4] for s in without_objection.samples if s[2] == healed], [
            ((), (mind,), healed, "open"),
            ((), (mind, maxim), healed, "open"),
        ])
