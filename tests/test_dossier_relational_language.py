"""Open Greek and Latin, First1KGreek (CC BY-SA 4.0), unchanged excerpts.
Klostermann, Against Marcellus 1.1.15, 17 and Mason, Oration 29 §16.
Edition links and reuse details in docs/history/relational-language.md.
"""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/relational-language.md"


class RelationalLanguageTests(unittest.TestCase):
    def test_route_and_voices(self):
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/relational-language.md)"
        self.assertEqual(guide.count(link), 1)
        self.assertIn(link, guide.partition("## 325–382")[2].split("\n## ")[0])
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in target:
                self.assertTrue((STUDY.parent / target).is_file(), target)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", study)
        root = ROOT / "sources/_texts/first1k"
        manifest = json.loads((root / "editions.json").read_text(encoding="utf-8"))
        for key, ref, phrases in [
            ("marcellus", "1.1.15", ("οὐ μέχρι φωνῆς", "τὴν προσηγορίαν",
                                      "ὁ υἱὸς ἀληθῶς υἱός")),
            ("marcellus", "1.1.17", ("ἐπισκόπων τις", "ὀνόμασιν μὲν διαφόροις",
                                      "οὐσίᾳ δὲ καὶ ὑποστάσει ἓν ὄντα")),
            ("oration-29", "16", ("οὔτε οὐσίας ὄνομα ὁ πατήρ", "σχέσεως",
                                   "αἱ κλήσεις αὗται", "ὁμοφυίαν σημαίνουσιν",
                                   "τὸ ὁμοούσιον")),
        ]:
            with self.subTest(key=key, ref=ref):
                self.assertNotIn(key, DOCS)
                self.assertIn(f"python3.12 -B -m casaubon.patristics {key} {ref}\n", study)
                name = manifest["editions"][key]["file"]
                path = "/".join(name.split(".")[:2] + [name])
                self.assertIn(f"/{manifest['commit']}/data/{path}", study)
                raw = (root / name).read_text(encoding="utf-8")
                divisions = "".join(f"/{{*}}div[@n='{n}']" for n in ref.split("."))
                section = ET.fromstring(raw).find(".//{*}body/{*}div" + divisions)
                self.assertIsNotNone(section)
                # The chosen phrases are uninterrupted paragraph text outside notes.
                runs = [s for p in section.findall("{*}p")
                        for s in (p.text, *(child.tail for child in p)) if s]
                citation = re.search(re.escape(f"{ref}](../../sources/_texts/first1k/{name}")
                                     + r"#L(\d+)-L(\d+)\)", study)
                self.assertIsNotNone(citation)
                start, end = map(int, citation.groups())
                lines = "\n".join(raw.splitlines()[start - 1:end])
                reading = patristics.read_edition(key)[2][ref]
                for phrase in phrases:
                    self.assertTrue(any(phrase in run for run in runs), phrase)
                    self.assertIn(phrase, lines)
                    self.assertIn(phrase, reading)
                    self.assertIn(f"*{phrase}*", study)
                if key == "oration-29":
                    note = "community of nature between the"
                    self.assertTrue(any(note in (n.text or "") for n in
                                        section.findall(".//{*}note[@type='footnote']")))
                    self.assertNotIn(note, reading)

    def test_distinction_is_compatible_with_shared_essence(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        person = "sameperson(word,father)"
        essence = "sameessence(word,father)"
        trial = ["use none", "R + begotten(word,father)", f"R - {person}",
                 f"R ? {essence}", f"R + {essence}", f"R ? {essence}", f"R ? {person}"]
        self.assertIn("```text\n" + "\n".join(trial) + "\n```", study)
        moves = list(dialogue.iter_history(trial))
        self.assertEqual([moves[i].samples[0][2:4] for i in (3, 5, 6)],
                         [(essence, "open"), (essence, "supported"), (person, "opposed")])
        for sign in (essence, "!" + person):
            self.assertIn(sign, DOCS["382"].claims)
        known = dialogue.close(("382",))
        self.assertEqual(dialogue.status(known, essence), "supported")
        self.assertEqual(dialogue.status(known, person), "opposed")
