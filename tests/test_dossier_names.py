"""Mason, Oration 30 §§20–21, Open Greek and Latin First1KGreek, CC BY-SA 4.0.
Unchanged Greek excerpts and edition links in docs/history/names.md.
"""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/names.md"
TEXTS = ROOT / "sources/_texts/first1k"


class NamesTests(unittest.TestCase):
    def test_history_route_and_edition(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/names.md)"
        self.assertEqual(guide.count(link), 1)
        self.assertIn(link, guide.partition("## 325–382")[2].split("\n## ")[0])
        study = STUDY.read_text(encoding="utf-8")
        for path in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in path:
                self.assertTrue((STUDY.parent / path).is_file(), path)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", study)
        manifest = json.loads((TEXTS / "editions.json").read_text(encoding="utf-8"))
        key = "oration-30"
        self.assertNotIn(key, DOCS)
        filename = manifest["editions"][key]["file"]
        self.assertIn(f"/{manifest['commit']}/data/tlg2022/tlg010/{filename}", study)
        raw = (TEXTS / filename).read_bytes()
        lines = raw.decode().splitlines()
        spans = re.findall(r"\]\(../../sources/_texts/first1k/" + re.escape(filename)
                           + r"#L(\d+)-L(\d+)\)", study)
        linked = ["\n".join(lines[int(a)-1:int(b)]) for a, b in spans]
        body = ET.fromstring(raw).find(".//{*}body/{*}div")
        _, urn, sections = patristics.read_edition(key)
        self.assertEqual(urn, body.get("n"))
        for ref, phrases in {
            "20": ("ἀνάστασις", "ἡμᾶς ἀπανιστάς", "ζωὴν ἐπανάγων",
                   "νενεκρωμένους ὑπὸ τῆς ἁμαρτίας"),
            "21": ("ἔτι κοινὰ", "ὑπὲρ ἡμᾶς", "δι’ ἡμᾶς", "ἰδίως ἡμέτερα",
                   "ποιμὴν", "τὸ ἀπολωλὸς", "ἐπανάγων", "τὸ συντετριμμένον καταδεσμῶν"),
        }.items():
            self.assertIn(f"python3.12 -B -m casaubon.patristics {key} {ref}\n", study)
            chapter = body.find(f"{{*}}div[@n='{ref}']")
            # Only paragraph prose, never the contents of embedded notes.
            runs = [s for p in chapter.findall("{*}p")
                    for s in (p.text, *(child.tail for child in p)) if s]
            for phrase in phrases:
                with self.subTest(ref=ref, phrase=phrase):
                    self.assertTrue(any(phrase in s for s in runs))
                    self.assertTrue(any(phrase in s for s in linked))
                    self.assertIn(phrase, sections[ref])
                    self.assertIn(f"*{phrase}*", study)
        note = "word as neut."
        self.assertTrue(any(note in (n.text or "") for n in body.findall(".//{*}note")))
        self.assertTrue(any(note in s for s in linked))
        self.assertNotIn(note, sections["21"])

    def test_bringing_back_crosses_the_division(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        sections = patristics.read_edition("oration-30")[2]
        before, marker, after = (sections["20"] + " " + sections["21"]).partition("ἔτι κοινὰ")
        self.assertTrue(marker)
        self.assertLess(after.index("ἰδίως ἡμέτερα"), after.index("ποιμὴν"))
        resurrection = before.split("ἀνάστασις δέ,")[1]
        shepherd = after.split("ποιμὴν δέ,")[1].split("πρόβατον δέ,")[0]
        matches = [clause for clause in (resurrection, shepherd) if "ἐπανάγων" in clause]
        self.assertEqual(len(matches), 2)
        self.assertEqual(["πρὸς τὴν ζωὴν" in clause for clause in matches], [True, False])
        self.assertEqual(["τὸ ἀπολωλὸς" in clause for clause in matches], [False, True])
