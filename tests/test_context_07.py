"""Check the Nicomedia comparison against the TEI and the printed trial."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon.dialogue import Session
from casaubon.registry import DOCS, ROOT


class NicomediaTests(unittest.TestCase):
    def setUp(self):
        study = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(study.is_file())
        self.study = study.read_text(encoding="utf-8")

    def test_address_and_words_in_chapter_one_section_one(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        self.assertIn("](../../sources/_texts/first1k/README.md)", self.study)
        self.assertIn("Constantine writes to the church at Nicomedia", self.study)
        for key, kind, address, excerpts in (
            ("decrees-grc", "edition",
             "Κωνσταντῖνος Σεβαστὸς τῇ καθολικῇ ἐκκλησίᾳ Νικομηδέων.",
             ("υἱὸν δέ, τοῦτ᾿", "τὴν τοῦ πατρὸς βούλησιν")),
            ("decrees-lat", "translation",
             "Constantinus Augustus catholicae ecclesiae Nicomedensium.",
             ("filium autem, hoc est voluntatem patris",)),
        ):
            with self.subTest(key=key):
                filename = manifest["editions"][key]["file"]
                root = ET.parse(base / filename)
                header = root.find("teiHeader/fileDesc", ns)
                for field in ("titleStmt/author", "titleStmt/title", "publicationStmt/date",
                              "sourceDesc//imprint/date"):
                    self.assertIn(header.findtext(field, namespaces=ns), self.study)
                section = root.find(
                    f"text/body/div[@type='{kind}']/div[@subtype='chapter'][@n='1']"
                    "/div[@subtype='section'][@n='1']", ns)
                self.assertIsNotNone(section)
                paragraphs = section.findall("p", ns)
                self.assertTrue(any(address in (p.text or "") for p in paragraphs))
                # The words resume after the page break, outside the Greek notes.
                page = section.find("p/pb[@n='193']", ns)
                self.assertIsNotNone(page)
                self.assertNotIn(key, DOCS)
                self.assertIn(f"casaubon.patristics {key} 1.1", self.study)
                self.assertIn(f"](../../sources/_texts/first1k/{filename})", self.study)
                upstream = f"/blob/{manifest['commit']}/data/tlg2035/tlg003/{filename}"
                self.assertIn(upstream, self.study)
                for excerpt in excerpts:
                    self.assertIn(excerpt, page.tail)
                    self.assertIn(f"“{excerpt}”", self.study)

    def _action_comparison(self):
        heading = "## Does one agent imply one operation?"
        self.assertIn(heading, self.study)
        return self.study.split(heading)[1].split("\n## ")[0]

    ACTION_PASSAGES = (
        ("decrees-grc", "edition", "L141-L148",
         ("ἀμερίστῳ προελεύσει", "ἡ γὰρ βούλησις", "πράττει τε καὶ διοικεῖ")),
        ("decrees-lat", "translation", "L125-L132",
         ("individua proeessione", "Voluntas enim", "et agit et administrat")),
    )

    def _action_rows(self):
        return [[cell.strip() for cell in line.split("|")[1:-1]]
                for line in self._action_comparison().splitlines()
                if line.startswith("| [`decrees-")]

    def _assert_action_rows(self, rows):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        expected = []
        for key, _, lines, excerpts in self.ACTION_PASSAGES:
            filename = manifest["editions"][key]["file"]
            label = f"[`{key}` 1.2](../../sources/_texts/first1k/{filename}#{lines})"
            expected.append([label, *(f"“{excerpt}”" for excerpt in excerpts)])
        self.assertCountEqual(rows, expected, "Misattributed section 1.2 quotations")

    def test_will_and_action_in_chapter_one_section_two(self):
        comparison = self._action_comparison()
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        for key, kind, _, excerpts in self.ACTION_PASSAGES:
            with self.subTest(key=key):
                filename = manifest["editions"][key]["file"]
                root = ET.parse(base / filename)
                paragraph = root.find(
                    f"text/body/div[@type='{kind}']/div[@subtype='chapter'][@n='1']"
                    "/div[@subtype='section'][@n='2']/p", ns)
                self.assertIsNotNone(paragraph)
                text = "".join(paragraph.itertext())
                self.assertNotIn(key, DOCS)
                self.assertIn(f"casaubon.patristics {key} 1.2", comparison)
                for excerpt in excerpts:
                    self.assertIn(excerpt, text)
                    self.assertIn(f"“{excerpt}”", comparison)
        self._assert_action_rows(self._action_rows())

    def test_section_two_rejects_swapped_quotation_cells(self):
        rows = self._action_rows()
        self._assert_action_rows(rows)
        first, second = rows
        swapped = [[first[0], *second[1:]], [second[0], *first[1:]]]
        with self.assertRaisesRegex(AssertionError, "Misattributed section 1.2 quotations"):
            self._assert_action_rows(swapped)

    def test_from_action_to_command_in_sections_two_and_three(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        heading = "## Whose command does creation receive?"
        self.assertIn(heading, self.study)
        comparison = self.study.split(heading, 1)[1].split("\n## ", 1)[0]
        for key, kind, subject, action in (
            ("decrees-grc", "edition", "ἡ γὰρ βούλησις", "πράττει τε καὶ διοικεῖ"),
            ("decrees-lat", "translation", "Voluntas enim", "et agit et administrat"),
        ):
            with self.subTest(key=key):
                filename = manifest["editions"][key]["file"]
                root = ET.parse(base / filename)
                chapter = root.find(
                    f"text/body/div[@type='{kind}']/div[@subtype='chapter'][@n='1']", ns)
                self.assertIsNotNone(chapter)
                second, third = (chapter.find(f"div[@subtype='section'][@n='{n}']/p", ns)
                                 for n in (2, 3))
                self.assertIsNotNone(second)
                self.assertIsNotNone(third)
                text = "".join(second.itertext())
                self.assertIn(subject, text)
                self.assertIn(action, text.split(subject, 1)[1])
                if kind == "edition":
                    ten = second.find("lb[@n='10']", ns)
                    self.assertIsNotNone(ten)
                    dwelling = "ἡ γὰρ βούλησις ὁμοῦ καὶ τῷ\n>αὐτῆς ἐμπέπηγε"
                    self.assertIn(dwelling, ten.tail)
                    receiver = "αὕτη γὰρ ἡ τῶν\nπραγμάτων συμπλήρωσις"
                    self.assertIn(receiver + " αἰσθήσει παρείληφε", third.text)
                    line = third.find("lb[@n='15']", ns)
                    self.assertIsNotNone(line)
                    start = "παρείληφε τὸ τῆς βουλήσεως πρόσ-\n"
                    self.assertTrue(third.text.endswith(start))
                    self.assertTrue(line.tail.startswith(" >ταγμα,"))
                    ending = "ἐκ τῆς τοῦ πατρὸς οὐσίας τὴν\n>διέστησεν."
                    self.assertIn(ending, line.tail)
                    excerpt = start + line.tail.partition(ending)[0] + ending
                    self.assertIn(f"```grc\n{excerpt}\n```", comparison)
                    for phrase in (dwelling, receiver):
                        self.assertIn(f"```grc\n{phrase}\n```", comparison)
                else:
                    dwelling = "in habitaculo suo\nsimul fixa est"
                    self.assertIn(dwelling, text.split(subject, 1)[1].split(action, 1)[0])
                    line = third.find("lb[@n='3']", ns)
                    self.assertIsNotNone(line)
                    for excerpt in ("rerum plenitudo sensu accepit voluntatis praeceptum",
                                    "non autem divisam ex patris substantia voluntatem separavit"):
                        self.assertIn(excerpt, line.tail)
                        self.assertIn(excerpt, comparison)
                    self.assertIn("“" + dwelling.replace("\n", " ") + "”", comparison)
                self.assertIn(f"casaubon.patristics {key} 1.3", comparison)
                upstream = ("https://github.com/OpenGreekAndLatin/First1KGreek/blob/"
                            f"{manifest['commit']}/data/tlg2035/tlg003/{filename}")
                self.assertIn(f"]({upstream})", comparison)
        for detail in ("In 1.2 the will acts and governs", "Creation receives the will’s command",
                       "fixed in its own dwelling", "for this fullness of things",
                       "article *τὴν*", "Latin names the object *voluntatem*",
                       "Open Greek and Latin", "1.1–1.3, p. 193", "omits the XML line tag",
                       "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)",
                       "analogy", "contextual inference"):
            self.assertIn(detail, comparison)

    def test_each_trial_without_the_commitment(self):
        personal = "count(personalwills,one)"
        natural = "count(naturalwills,one)"
        for marker, claim, committed in (
            ("END", personal, ("SUPPORTED", "OPPOSED")),
            ("NATURAL", natural, ("OPEN", "BOTH")),
        ):
            trial = re.search(rf"^python3\.12 -B dialogue\.py <<'{marker}'\n(.*?)^{marker}$",
                              self.study, re.MULTILINE | re.DOTALL)
            self.assertIsNotNone(trial)
            moves = trial[1].splitlines()
            self.assertEqual(moves.count(f"B + {claim}"), 1)
            for accept, expected in ((False, ("OPEN", "OPPOSED")), (True, committed)):
                with self.subTest(claim=claim, accept=accept):
                    session = Session()
                    for move in moves:
                        if accept or move != f"B + {claim}":
                            session.turn(move)
                    local = (claim,) if accept else ()
                    self.assertCountEqual([row[:4] for row in session.samples[-2:]], [
                        (("681",), local, personal, expected[0].lower()),
                        (("681",), local, natural, expected[1].lower()),
                    ])

    def test_hypothetical_natural_will(self):
        trial = re.search(r"^python3\.12 -B dialogue\.py <<'NATURAL'\n(.*?)^NATURAL$",
                          self.study, re.MULTILINE | re.DOTALL)
        self.assertIsNotNone(trial, "Missing Nicomedia natural will trial")
        natural = "count(naturalwills,one)"
        personal = "count(personalwills,one)"
        questions = [f"B ? {natural}", f"B ? {personal}"]
        moves = trial[1].splitlines()
        self.assertEqual(moves, ["use 681", f"B ~ {natural}", *questions,
                                 f"B + {natural}", *questions])
        session = Session()
        replies = [session.turn(move) for move in moves]
        self.assertEqual(replies[1], [f"REPORTED  {natural}  (no commitment)"])
        self.assertEqual(replies[2][0], f"OPPOSED  {natural}")
        self.assertEqual(replies[4][0], f"BEFORE COMMITMENT  OPPOSED  {natural}")
        self.assertEqual(replies[5][0], f"BOTH  {natural}")
        self.assertEqual(replies[5][1].strip(), f"{natural}  ←  B, turn 5")
        self.assertEqual(replies[5][2:], replies[2][1:])
        self.assertIn("naturalwillsTwoExcludesOne", replies[2][1])
        self.assertIn("681 · Exposition, natural volitions and action", replies[2][2])
        for turn in (3, 6):
            self.assertEqual(replies[turn], [f"OPEN  {personal}"])

        two = "count(naturalwills,two)"
        commitment = replies[4]
        self.assertEqual([line for line in commitment if line.startswith("BOTH  ")],
                         [f"BOTH  {natural}", f"BOTH  {two}"])
        second = commitment.index(f"BOTH  {two}")
        self.assertEqual(commitment[second + 1:second + 4], [
            f"  {two}  ←  681 · Exposition, natural volitions and action",
            f"  !{two}  ←  naturalwillsOneExcludesTwo · "
            "Distinct exact counts of the same thing are incompatible.",
            f"    {natural}  ←  B, turn 5",
        ])

        explanation = self.study[trial.end():].split("\n### ", 1)[0]
        prose = " ".join(explanation.split())
        self.assertIn(f"`{two}` is also **BOTH**", prose)
        self.assertIn("the council’s direct grant of two", prose)
        self.assertIn("`naturalwillsOneExcludesTwo`", prose)

    def test_operations_trial_and_sources(self):
        trial = re.search(r"^python3\.12 -B dialogue\.py <<'OPERATIONS'\n(.*?)^OPERATIONS$",
                          self.study, re.MULTILINE | re.DOTALL)
        self.assertIsNotNone(trial, "Missing Nicomedia operations trial")
        moves = trial[1].splitlines()
        operation = "count(operations,one)"
        personal = "count(personalwills,one)"
        natural = "count(naturalwills,one)"
        questions = [f"B ? {claim}" for claim in (operation, personal, natural)]
        self.assertEqual(moves, ["use 681", *questions, f"B + {operation}", *questions])
        session = Session()
        replies = [session.turn(move) for move in moves]
        self.assertEqual(session.books, ("681",))
        self.assertEqual(replies[4][0], f"BEFORE COMMITMENT  OPPOSED  {operation}")
        for start, verdict in ((1, "OPPOSED"), (5, "BOTH")):
            actions, person, faculties = replies[start:start + 3]
            self.assertEqual(actions[0], f"{verdict}  {operation}")
            self.assertEqual(person, [f"OPEN  {personal}"])
            self.assertEqual(faculties[0], f"OPPOSED  {natural}")
            for axis, answer in (("operations", actions), ("naturalwills", faculties)):
                self.assertTrue(answer[-2].strip().startswith(
                    f"!count({axis},one)  ←  {axis}TwoExcludesOne · "))
                self.assertEqual(answer[-1].strip(),
                                 f"count({axis},two)  ←  681 · Exposition, natural volitions and action")
        self.assertEqual(replies[5][1].strip(), f"{operation}  ←  B, turn 5")

    def test_report_and_commitment(self):
        trial = re.search(r"^python3\.12 -B dialogue\.py <<'END'\n(.*?)^END$",
                          self.study, re.MULTILINE | re.DOTALL)
        self.assertIsNotNone(trial, "Missing Nicomedia dialogue trial")
        session = Session()
        personal = "count(personalwills,one)"
        replies = [session.turn(move) for move in trial[1].splitlines()]
        self.assertEqual(replies[1], [f"REPORTED  {personal}  (no commitment)"])
        self.assertEqual([row[:4] for row in session.samples], [
            (("681",), (), personal, "open"),
            (("681",), (), personal, "open"),
            (("681",), (personal,), personal, "supported"),
            (("681",), (personal,), "count(naturalwills,one)", "opposed"),
        ])
