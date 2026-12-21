"""Short unchanged excerpts from Bright, Against the Arians II §§44–45.
Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Edition and reuse links
in docs/history/made-and-begotten.md.
"""
from hashlib import sha256
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/made-and-begotten.md"
CLAUSE = "κτίσμα εἰμὶ"


class MadeAndBegottenTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        self.study = STUDY.read_text(encoding="utf-8")

    def test_route_and_raw_chapters(self):
        history = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/made-and-begotten.md)"
        self.assertEqual(history.count(link), 1)
        self.assertIn(link, history.partition("## 325–382")[2].split("\n## ")[0])
        for path in re.findall(r"\]\(([^)#]+)", self.study):
            if "://" not in path:
                self.assertTrue((STUDY.parent / path).is_file(), path)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", self.study)
        self.assertIn("](../studies/01-nicaea.md#how-much-does-each-frame-supply)", self.study)

        directory = ROOT / "sources/_texts/first1k"
        manifest = json.loads((directory / "editions.json").read_text(encoding="utf-8"))
        entry = manifest["editions"]["arians-2"]
        filename = entry["file"]
        self.assertIn(f"/{manifest['commit']}/data/tlg2035/tlg131/{filename}", self.study)
        source = (directory / filename).read_bytes()
        self.assertEqual(sha256(source).hexdigest(), entry["sha256"])
        xml = ET.fromstring(source)
        lines = source.decode().splitlines()
        for ref, phrases in [
            ("44", ("Κύριος ἔκτισέ με", "εἰς ἔργα αὐτοῦ", "ἐγέννησε",
                    "Ἡ Σοφία ᾠκοδόμησεν ἑαυτῇ οἶκον", "οὐχ ὅτι ‘κτίσμα εἰμὶ",
                    "εἰς τὸ εἶναί με ἔκτισεν")),
            ("45", ("οὐκ εἶπε, ‘κτίσμα εἰμὶ", "πάντως τὸ κτίσμα κτίζεται",
                    "ἡ δὲ τοῦ ‘ἔκτισεʼ μόνη λέξις", "οὐ πάντως")),
        ]:
            chapter = xml.find(f".//{{*}}body/{{*}}div/{{*}}div[@n='{ref}']")
            self.assertIsNotNone(chapter)
            raw = " ".join("".join(chapter.itertext()).split())
            if ref == "44":
                notes = chapter.findall(".//{*}note[@type='marginal']")
                self.assertIn("Prov. viii. 22.", [note.text for note in notes])
            target = f"[II §{ref}](../../sources/_texts/first1k/{filename}"
            anchor = re.search(re.escape(target) + r"#L(\d+)-L(\d+)\)", self.study)
            self.assertIsNotNone(anchor)
            start, end = map(int, anchor.groups())
            cited = " ".join(" ".join(lines[start - 1:end]).split())
            for phrase in phrases:
                self.assertIn(phrase, raw)
                self.assertIn(phrase, cited)
                self.assertIn(phrase, self.study)
            self.assertIn(f"python3.12 -B -m casaubon.patristics arians-2 {ref}\n", self.study)

    def test_even_first_person_matches_are_disclaimed(self):
        self.assertIn(f"--concordance '{CLAUSE}' --width 64 --limit 3", self.study)
        result = patristics.concordance(CLAUSE, width=64, limit=3)
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["edition"], h["reference"], h["form"]) for h in result["hits"]],
                         [("arians-2", "44", CLAUSE), ("arians-2", "45", CLAUSE)])
        for hit, frame in zip(result["hits"], ("οὐχ ὅτι", "οὐκ εἶπε,")):
            self.assertIn(f"{frame} ‘{CLAUSE}", hit["context"])
        sections = patristics.read_edition("arians-2")[2]
        self.assertIn("Κύριος ἔκτισέ με", sections["44"])
        self.assertNotIn("Prov. viii. 22.", sections["44"])

    def test_report_and_hypothetical_commitment(self):
        self.assertNotIn("arians-2", DOCS)
        self.assertEqual(DOCS["325"].claims["!created(word)"], "Profession §1")
        moves = ["R uses 325", "R ~ created(word)", "R ? created(word)",
                 "R + created(word)", "R ? created(word)"]
        self.assertIn("\n".join(moves), self.study)
        session = dialogue.run(moves, quiet=True)
        self.assertEqual([(s[1], s[3]) for s in session.samples],
                         [((), "opposed")] * 2 + [(("created(word)",), "both")] * 2)
        before = dialogue.close(("325",))
        after = dialogue.close(("325",), session.voices["R"].claims)
        self.assertEqual(after.keys(), before.keys() | {"created(word)"})
        self.assertEqual(dialogue.status(before, "begotten(word,father)"), "supported")
        self.assertEqual(dialogue.status(after, "begotten(word,father)"), "supported")
