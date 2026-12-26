"""Unchanged Open Greek and Latin, First1KGreek excerpts (CC BY-SA 4.0).
Robertson, Incarnation 14 and Mason, Oration 31. Links in the study.
"""
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/image-model.md"


class ImageModelTests(unittest.TestCase):
    def test_route_and_readings(self):
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/image-model.md)"
        self.assertEqual(guide.count(link), 1)
        self.assertIn(link, guide.partition("## 325–382")[2].split("\n## ")[0])
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        for path in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in path:
                self.assertTrue((STUDY.parent / path).is_file(), path)
        self.assertIn("first1k/README.md#editions-and-reuse)", study)
        self.assertIn("](../studies/08-images.md)", study)
        for key, filename, excerpts in [
            ("incarnation", "tlg2035.tlg002.1st1K-grc1.xml", {
                "14.1": ("ἐν τῇ αὐτῇ ὕλῃ", "ἀνατυ"),
                "14.2": ("εἰκὼν ὦν τοῦ Πατρός", "τὸν κατ’ αὐτὸν πεποιημένον ἄνθρωπον"),
            }),
            ("oration-31", "tlg2022.tlg011.1st1K-grc1.xml", {
                "11": ("ὡς ἐπὶ σκηνῆς", "τὴν πλάσιν, ἢ τὴν τομήν"),
                "31": ("ὀφθαλμόν", "ἕν ἐστιν ἀριθμῷ"),
                "32": ("οὐχ ὑφεστώσας", "ἤκουσα δέ τινος"),
                "33": ("αἰτίαν δὲ πρεσβυτέραν οὐκ ἔχει", "πλὴν", "ἕν τι λαβὼν τῆς εἰκόνος"),
            }),
        ]:
            self.assertNotIn(key, DOCS)
            raw = (ROOT / "sources/_texts/first1k" / filename).read_text(encoding="utf-8")
            body = ET.fromstring(raw).find(".//{*}body/{*}div")
            anchors = re.findall(re.escape(filename) + r"#L(\d+)-L(\d+)\)", study)
            linked = ["\n".join(raw.splitlines()[int(a)-1:int(b)]) for a, b in anchors]
            _, urn, sections = patristics.read_edition(key)
            self.assertEqual(body.get("n"), urn)
            for ref, phrases in excerpts.items():
                self.assertIn(f"python3.12 -B -m casaubon.patristics {key} {ref}\n", study)
                node = body
                for part in ref.split("."):
                    node = node.find(f"{{*}}div[@n='{part}']")
                # Exclude embedded speech and notes, retaining the prose after them.
                runs = [s for p in node.findall("{*}p")
                        for s in (p.text, *(child.tail for child in p)) if s]
                for phrase in phrases:
                    self.assertTrue(any(phrase in s for s in runs), phrase)
                    self.assertTrue(any(phrase in s for s in linked), phrase)
                    self.assertIn(phrase, sections[ref])
                    self.assertIn(f"*{phrase}*", study)
                if ref == "31":
                    notes = node.findall("{*}p/{*}note")
                    self.assertTrue(any("the ‘mouth’" in (n.text or "") for n in notes))
                    self.assertNotIn("the ‘mouth’", sections[ref])

    def test_transfer_of_numerical_unity(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        trial = study.partition("```dialogue\n")[2].partition("\n```")[0].splitlines()
        q = "count(hypostases,one)"
        self.assertEqual(trial, ["use 362", "A ? count(essences,one)", f"A ? {q}",
                                 f"A + {q}", f"A ? {q}"])
        moves = list(dialogue.iter_history(trial))
        self.assertEqual(moves[1].reply[0], "SUPPORTED  count(essences,one)")
        self.assertEqual(moves[2].reply[0], f"OPPOSED  {q}")
        self.assertIn("hypostasesThreeExcludesOne", moves[2].reply[1])
        self.assertEqual(moves[-1].samples[0][:2], (("362",), (q,)))
        self.assertEqual(moves[-1].reply[0], f"BOTH  {q}")
        control = trial[:3] + ["A + count(essences,one)", trial[-1]]
        self.assertEqual(list(dialogue.iter_history(control))[-1].reply[0], f"OPPOSED  {q}")
        self.assertEqual(re.findall(r"`(SUPPORTED|OPPOSED|BOTH)`", study),
                         ["SUPPORTED", "OPPOSED", "BOTH"])
