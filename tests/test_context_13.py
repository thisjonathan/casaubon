"""Check the citation against the TEI and isolate the force of 'alone'."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue
from casaubon.registry import DOCS, ROOT


class ProcessionContextTests(unittest.TestCase):
    def setUp(self):
        path = ROOT / "docs/studies/13-procession.md"
        self.assertTrue(path.is_file())
        self.study = path.read_text(encoding="utf-8")

    def test_citation_and_two_volumes(self):
        texts = ROOT / "sources/_texts"
        base = texts / "first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        name = manifest["editions"]["oration-31"]["file"]
        self.assertEqual(name, "tlg2022.tlg011.1st1K-grc1.xml")
        self.assertNotIn("oration-31", DOCS)
        xml = ET.parse(base / name)
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        for path, value in (
            ("titleStmt/title", "De Spiritu Sancto (Orat. 31)"),
            ("titleStmt/author", "Gregory of Nazianzus"),
            ("titleStmt/editor", "Arthur James Mason"),
            ("imprint/date", "1899"),
            ("publicationStmt/date", "2014"),
        ):
            self.assertEqual(xml.findtext(".//" + path, namespaces=ns), value)
            self.assertIn(value, self.study)

        edition = xml.find("text/body/div[@type='edition']", ns)
        self.assertEqual(edition.get("n"), "urn:cts:greekLit:tlg2022.tlg011.1st1K-grc1")
        p = edition.find("div[@subtype='chapter'][@n='8']/p", ns)
        self.assertIsNotNone(p)
        notes = [" ".join(n.text.split()) for n in p.findall("note", ns)]
        self.assertIn("ib. τὸ πν.... ἐκπορεύεται] John xv 26.", notes)
        self.assertTrue(any(note.endswith("16 om ἐκπορεύεται f") for note in notes))
        # Keep paragraph text across line breaks, excluding the apparatus.
        prose = " ".join((p.text + "".join(child.tail or "" for child in p)).split())
        citation = "Τὸ πνεῦμα τὸ ἅγιον, ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται"
        argument = "ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα"
        self.assertIn(citation + "· " + argument, prose)
        for item in ("τοῦ σωτῆρος ἡμῶν", citation, argument):
            self.assertIn(item, prose)
            self.assertIn(item, self.study)
        for item in ("Oration 31 §8", "oration-31 8", "John xv 26",
                     f"../../sources/_texts/first1k/{name}",
                     "../../sources/_texts/first1k/README.md",
                     f"{manifest['commit']}/data/tlg2022/tlg011/{name}",
                     xml.find(".//licence", ns).get("target")):
            self.assertIn(item, self.study)

        for file, sending, procession in (
            ("john-wh.txt", "ον εγω πεμψω υμιν παρα του πατρος",
             "το πνευμα της αληθειας ο παρα του πατρος εκπορευεται"),
            ("john-clementine.txt", "quem ego mittam vobis a Patre",
             "Spiritum veritatis, qui a Patre procedit"),
        ):
            lines = (texts / file).read_text(encoding="utf-8").splitlines()
            verse, = (line for line in lines if line.startswith("15:26 "))
            self.assertLess(verse.index(sending), verse.index(procession))
            for item in (file, sending, procession):
                self.assertIn(item, self.study)

    def test_denial_and_exclusivity(self):
        block = re.search(r"^```dialogue\n(Trial .*?)^```$", self.study, re.M | re.S)
        self.assertIsNotNone(block)
        moves = block[1].splitlines()
        john = ("John1526",)
        self.assertEqual(set(DOCS["John1526"].claims), {"proceeds(spirit,father)"})
        denial, sole = "!created(spirit)", "soleorigin(spirit,father)"
        son, one = "proceeds(spirit,word)", "count(principles,one)"
        baseline = dialogue.close(john)
        for query in (denial, sole, son, one):
            self.assertEqual(dialogue.status(baseline, query), "open")
        session = dialogue.run(moves, quiet=True)
        self.assertEqual([s[:4] for s in session.samples], [
            (john, (), denial, "open"),
            (john, (denial,), son, "open"),
            (john, (denial,), sole, "open"),
            (john, (denial, sole), son, "opposed"),
            (john, (denial, sole), one, "open"),
        ])
        known = dialogue.close(*session.context(("Trial",)))
        self.assertEqual(known["!" + son].premises, (known[sole],))
        self.assertTrue(known["!" + son].origin.startswith("solenotson · "))
        for omitted, expected in ((sole, "open"), (denial, "opposed")):
            reduced = [m for m in moves if m != f"Trial + {omitted}"]
            trial = dialogue.run(reduced, quiet=True)
            self.assertEqual([s[2:4] for s in trial.samples[-2:]],
                             [(son, expected), (one, "open")])
