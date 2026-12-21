"""Unchanged excerpts from Mason, Oration 31 §29, Open Greek and Latin
First1KGreek, CC BY-SA 4.0. Edition links in docs/history/spirit-names.md.
"""
import hashlib
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.corpus import RULES
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/spirit-names.md"
TEXTS = ROOT / "sources/_texts/first1k"


class SpiritNamesTests(unittest.TestCase):
    def assert_citations(self, study):
        filename = patristics.editions()["oration-31"]["file"]
        lines = (TEXTS / filename).read_text(encoding="utf-8").splitlines()
        # The titles share a paragraph citation. The two activities link directly.
        sanctifying = "ἁγιάζον, οὐχ ἁγιαζόμενον"
        activity = "ἐνεργοῦν ὅσα θεός"
        citations = [
            ("list of names in *Oration 31* §29", 2703, 2707,
             ("πνεῦμα κυρίου", "αὐτὸ κύριος")),
            ("opening of §29", 2639, 2650, ("ἡ τοῦ πνεύματος θεότης",)),
            (f"*{sanctifying}*", 2711, 2714, (sanctifying,)),
            (f"*{activity}*", 2782, 2786, (activity,)),
        ]
        for label, start, end, phrases in citations:
            link = f"[{label}](../../sources/_texts/first1k/{filename}#L{start}-L{end})"
            self.assertEqual(study.count(link), 1, link)
            paragraph = next(p for p in study.split("\n\n") if link in p)
            for phrase in phrases:
                self.assertIn(f"*{phrase}*", paragraph)
                self.assertIn(phrase, "\n".join(lines[start - 1:end]), link)

    def assert_mapping_and_rule_citations(self, study):
        # The mapping label wraps across two lines in the study.
        prose = " ".join(study.split())

        def cited_lines(label, path, start, end):
            link = f"[{label}](../../{path}#L{start}-L{end})"
            self.assertEqual(prose.count(link), 1, link)
            lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
            self.assertLessEqual(end, len(lines), link)
            return [line.strip() for line in lines[start - 1:end]]

        mapping = cited_lines("mapping of the synodal letter of 382",
                              "sources/03-constantinople/case.json", 21, 31)
        confession = "Letter to the western bishops, confession of the Trinity"
        self.assertIn('"382": {', mapping)
        self.assertIn(f'"{confession}": [', mapping)
        self.assertIn('"!created(spirit)",', mapping)
        self.assertEqual(DOCS["382"].claims.get("!created(spirit)"), confession)

        rules = cited_lines("rule", "casaubon/corpus.py", 62, 105)
        self.assertIn("RULES = {", rules)
        self.assertIn('for axis in SORTS["Axis"]:', rules)
        self.assertIn("RULE_ORDER = validate_rules(RULES)", rules)

    def test_swapped_mapping_and_rule_anchors_are_rejected(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        self.assert_mapping_and_rule_citations(study)
        first, second = "#L21-L31", "#L62-L105"
        exchanged = {first: second, second: first}
        swapped, count = re.subn("|".join(exchanged), lambda m: exchanged[m[0]], study)
        self.assertEqual(count, 2)
        with self.assertRaisesRegex(AssertionError, first):
            self.assert_mapping_and_rule_citations(swapped)

    def test_swapped_activity_anchors_are_rejected(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        self.assert_citations(study)
        first, second = "#L2711-L2714", "#L2782-L2786"
        exchanged = {first: second, second: first}
        swapped, count = re.subn("|".join(exchanged), lambda m: exchanged[m[0]], study)
        self.assertEqual(count, 2)
        with self.assertRaisesRegex(AssertionError, first):
            self.assert_citations(swapped)

    def test_history_route_and_greek(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        history = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/spirit-names.md)"
        self.assertEqual(history.count(link), 1)
        self.assertIn(link, history.partition("## 325–382")[2].split("\n## ")[0])
        study = STUDY.read_text(encoding="utf-8")
        for path in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in path:
                self.assertTrue((STUDY.parent / path).is_file(), path)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", study)
        self.assertIn("python3.12 -B -m casaubon.patristics oration-31 29\n", study)
        manifest = json.loads((TEXTS / "editions.json").read_text(encoding="utf-8"))
        edition = manifest["editions"]["oration-31"]
        filename = edition["file"]
        self.assertIn(f"/{manifest['commit']}/data/tlg2022/tlg011/{filename}", study)
        raw = (TEXTS / filename).read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), edition["sha256"])
        chapter = ET.fromstring(raw).find(".//{*}body/{*}div/{*}div[@n='29']")
        runs = [s for p in chapter.findall("{*}p")
                for s in (p.text, *(child.tail for child in p)) if s]
        lines = raw.decode().splitlines()
        self.assert_citations(study)
        spans = re.findall(re.escape("](../../sources/_texts/first1k/" + filename)
                           + r"#L(\d+)-L(\d+)\)", study)
        linked = ["\n".join(lines[int(a)-1:int(b)]) for a, b in spans]
        phrases = re.findall(r"\*([^*\n]*[Α-ωἀ-῾][^*\n]*)\*", study)
        for phrase in ("πνεῦμα κυρίου", "αὐτὸ κύριος", "ἡ τοῦ πνεύματος θεότης",
                       "ἁγιάζον, οὐχ ἁγιαζόμενον", "ἐνεργοῦν ὅσα θεός"):
            self.assertIn(phrase, phrases)
        reading = patristics.read_edition("oration-31")[2]["29"]
        for phrase in phrases:
            with self.subTest(phrase=phrase):
                self.assertTrue(any(phrase in run for run in runs))
                self.assertTrue(any(phrase in span for span in linked))
                self.assertIn(phrase, reading)
        note = "17; αὐτὸ κ., ibid."
        self.assertTrue(any(note in (n.text or "") for n in chapter.findall(".//{*}note")))
        self.assertTrue(any(note in span for span in linked))
        self.assertNotIn(note, reading)

    def test_divinity_and_createdness_are_separate_questions(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        self.assertNotIn("oration-31", DOCS)
        signs = {"god(spirit)", "!god(spirit)", "created(spirit)", "!created(spirit)"}
        self.assertFalse(signs.intersection(rule.conclusion for rule in RULES.values()))
        study = STUDY.read_text(encoding="utf-8")
        self.assert_mapping_and_rule_citations(study)
        trial = ["A ? god(spirit)", "A + god(spirit)", "A ? god(spirit)",
                 "A ? created(spirit)"]
        self.assertIn("\n".join(trial), study)
        # The commitment is judged before it enters the local context.
        rows = dialogue.trace_judgments(trial)
        expected = ["open", "open", "supported", "open"]
        self.assertEqual([r.sample[3] for r in rows], expected)
        self.assertEqual([r.answer.verdict for r in rows], expected)
        self.assertEqual(set(dialogue.close(*rows[-1].move.post_context())), {"god(spirit)"})
        letter = dialogue.close(["382"])
        self.assertIn("!created(spirit)", DOCS["382"].claims)
        self.assertEqual(dialogue.status(letter, "created(spirit)"), "opposed")
        self.assertEqual(dialogue.status(letter, "god(spirit)"), "open")
