"""Check Gregory's exchange directly in the TEI and replay the attribution trial."""
import json
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue
from casaubon.registry import ROOT


class GregoryContextTests(unittest.TestCase):
    def setUp(self):
        guide = ROOT / "docs/studies/10-premises.md"
        self.assertTrue(guide.is_file())
        self.study = guide.read_text(encoding="utf-8")

    def test_exchange_and_edition(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["oration-29"]["file"]
        self.assertEqual(filename, "tlg2022.tlg009.1st1K-grc1.xml")
        xml = ET.parse(base / filename)
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        edition = xml.find("text/body/div[@type='edition']", ns)
        self.assertEqual(edition.get("n"), "urn:cts:greekLit:tlg2022.tlg009.1st1K-grc1")
        for ref, phrases in (
            (13, ("ὁ μὲν οὖν ἡμέτερος λόγος", "θεὸν μὲν εἶναι τὸν υἱὸν ὁμολογοῦσιν",
                  "ὁμώνυμον δὲ")),
            (14, ("Ὅταν δὲ ἀνθυποφέρωμεν αὐτοῖς", "τί γὰρ κωλύει, φασί",
                  "καὶ κυρίως ἀμφότερα λέγεσθαι", "τὰ δεύτερα νέμων αὐτῷ")),
        ):
            chapter = edition.find(f"div[@subtype='chapter'][@n='{ref}']", ns)
            # Paragraph text and child tails keep the argument outside the notes.
            parts = []
            for p in chapter.findall("p", ns):
                parts.append(p.text or "")
                parts.extend(child.tail or "" for child in p)
            body = " ".join("".join(parts).split())
            for phrase in phrases:
                self.assertIn(phrase, body)
                body = body.split(phrase, 1)[1]
            self.assertIn(f"-m casaubon.patristics oration-29 {ref}", self.study)
            for phrase in phrases[1:3]:
                self.assertIn(phrase, self.study)
        for path, value in (
            ("titleStmt/author", "Gregory of Nazianzus"),
            ("titleStmt/title", "De Filio (Orat. 29)"),
            ("titleStmt/editor", "Arthur James Mason"),
            ("imprint/date", "1899"),
            ("publicationStmt/date", "2014"),
        ):
            self.assertEqual(xml.findtext(".//" + path, namespaces=ns), value)
            self.assertIn(value, self.study)
        for detail in ("§§13–14", "../../sources/_texts/first1k/README.md",
                       f"../../sources/_texts/first1k/{filename}",
                       f"{manifest['commit']}/data/tlg2022/tlg009/{filename}",
                       xml.find(".//licence", ns).get("target")):
            self.assertIn(detail, self.study)

    def test_reports_and_suppliers(self):
        birth, god, title = "born(word,mary,human)", "god(word)", "theotokos(mary)"
        questions = [f"A ? {god}", f"B ? {god}", f"A ? {title}", f"A&B ? {title}"]
        baseline = [f"A + {birth}", f"B + {god}", f"A ~ {god}", *questions]
        self.assertIn("\n".join(["python3.12 -B dialogue.py <<'END'", *baseline, "END"]),
                      self.study)
        for a, b, answers, shared in (
            ("~", "+", "OPEN SUPPORTED OPEN SUPPORTED", set()),
            ("+", "+", "SUPPORTED SUPPORTED SUPPORTED SUPPORTED", {god}),
            ("+", "~", "SUPPORTED OPEN SUPPORTED SUPPORTED", set()),
            ("~", "~", "OPEN OPEN OPEN OPEN", set()),
        ):
            with self.subTest(a=a, b=b):
                moves = [baseline[0], f"B {b} {god}", f"A {a} {god}", *questions]
                session = dialogue.run(moves, quiet=True)
                self.assertEqual([row[3].upper() for row in session.samples[-4:]],
                                 answers.split())
                left, right, pool = [dialogue.close(*session.context(names))
                                     for names in (("A",), ("B",), ("A", "B"))]
                self.assertEqual(left.keys() & right.keys(), shared)
                self.assertEqual(pool.keys(), {birth} if a == b == "~" else {birth, god, title})
                self.assertIn(f"| `{a}` | `{b}` | " + " | ".join(answers.split()) + " |",
                              self.study)
