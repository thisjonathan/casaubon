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

    def test_section_15_reply_and_editorial_readings(self):
        xml = ET.parse(ROOT / "sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml")
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        p = xml.find("text/body/div[@type='edition']/div[@subtype='chapter'][@n='15']/p", ns)
        self.assertIsNotNone(p)
        prose = " ".join(((p.text or "") + "".join(c.tail or "" for c in p)).split())
        notes = [" ".join("".join(n.itertext()).split())
                 for n in p.findall("note[@type='footnote']", ns)
                 if (n.text or "").startswith("11. τὸ φαῖν’.")]
        self.assertEqual(len(notes), 1)
        first, pivot, alternative = notes[0].partition("But it might be possible")
        self.assertTrue(pivot)
        self.assertIn("the Lord's human nature, and by τὸ νοούμ. the divine. So Elias takes it.", first)
        self.assertIn("‘ the look ’ of the saying, and τὸ νοούμ. = ‘ the meaning?", alternative)
        self.assertIn("absolute ignorance was predicated", alternative)

        section = self.study.partition("**§15**")[2].partition("**§21**")[0]
        reply, attribution, readings = " ".join(section.split()).partition("Mason’s editorial footnote")
        self.assertTrue(attribution)
        preferred, pivot, rival = readings.partition("The note’s alternative")
        self.assertTrue(pivot)
        self.assertIn("Gregory’s reply", reply)
        for phrase in ("ἄν τις τὸ φαινόμενον χωρίσῃ τοῦ νοουμένου", "τῷ ἀνθρωπίνῳ, μὴ τῷ θείῳ"):
            self.assertIn(phrase, prose)
            self.assertIn(phrase, reply)
        self.assertIn("tlg2022.tlg010.1st1K-grc1.xml#L1820-L1834", preferred)
        self.assertIn("human nature as what is seen", preferred)
        self.assertIn("divine nature as what is unseen", preferred)
        self.assertIn("Mason reports that Elias", preferred)
        self.assertIn("appearance of the saying", rival)
        self.assertIn("meaning", rival)
        self.assertIn("absolute ignorance", rival)
        self.assertIn("Neither reading alone warrants `mind(word)`", rival)

    def test_section_15_absolute_title(self):
        filename = "tlg2022.tlg010.1st1K-grc1.xml"
        xml = ET.parse(ROOT / "sources/_texts/first1k" / filename)
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        p = xml.find("text/body/div[@type='edition']/div[@subtype='chapter'][@n='15']/p", ns)
        self.assertIsNotNone(p)
        prose = " ".join(((p.text or "") + "".join(c.tail or "" for c in p)).split())
        self.assertIn("τὸ γὰρ ἀπόλυτον εἶναι τὴν τοῦ υἱοῦ προσηγορίαν", prose)
        self.assertIn("οὐ προσκειμένου τῳ υἱῷ τοῦ τίνος, ταύτην ἡμῖν δίδωσι τὴν ὑπόνοιαν", prose)
        self.assertTrue(prose.endswith("τῷ ἀνθρωπίνῳ, μὴ τῷ θείῳ, ταύτην λογιζομένους."))
        notes = [" ".join("".join(n.itertext()).split())
                 for n in p.findall("note[@type='footnote']", ns)
                 if (n.text or "").startswith("12. τὸ γὰρ ἀπόλυτον")]
        self.assertEqual(len(notes), 1)
        gloss, pivot, objection = notes[0].partition("In the light of later criticism")
        self.assertTrue(pivot)
        self.assertIn("nothing being added to say whose Son", gloss)
        self.assertIn("attribute it to the human nature, not to the divine", gloss)
        self.assertIn("may be thought to tell in the opp. direction", objection)
        self.assertIn("the absolute title seems to denote the eternal relation, "
                      "not the temporary condition", objection)

        section = self.study.partition("**§15**")[2].partition("**§21**")[0]
        link = f"../../sources/_texts/first1k/{filename}"
        self.assertIn(f"[Mason’s separate note on line 12]({link}#L1835-L1861)", section)
        argument, _, note = " ".join(section.split()).partition("[Mason’s separate note on line 12]")
        self.assertIn(f"{link}#L1794", argument)
        self.assertIn(f"{link}#L1864-L1867", argument)
        self.assertIn("Gregory takes the unqualified title", argument)
        self.assertIn("whose Son", argument)
        self.assertIn("assign the ignorance to the human", argument)
        self.assertIn("raises a possibility", note)
        self.assertIn("may denote the eternal relation", note)
        self.assertIn("temporary condition", note)
        self.assertIn("neither `mind(word)` nor `!mind(word)`", note)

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
        without_affirmation = dialogue.run(moves[1:], quiet=True)
        self.assertEqual([s[:4] for s in without_affirmation.samples if s[2] == healed], [
            ((), ("!" + mind,), healed, "open"),
            ((), ("!" + mind, maxim), healed, "opposed"),
        ])
        without_either = dialogue.run(moves[2:], quiet=True)
        self.assertEqual([s[:4] for s in without_either.samples if s[2] == healed], [
            ((), (), healed, "open"),
            ((), (maxim,), healed, "open"),
        ])
