"""Follow the parallel edition's passage, warrant and excerpt links offline."""
import json
import re
import unittest

from casaubon import registry


HERE = registry.SOURCES / "_editions"
MARY = "Ep. CI, attribution of the passion and the Marian title"
TITLE = "theotokos(mary)"
GROUPS = {
    "E01": "Definition, final confession",
    "E02": "Exposition, following the five synods",
    "E03": "Union and Marian titles",
    "E04": MARY,
    "E05": "Ep. CI, against a Christ without a human mind",
    "E06": MARY,
    "E07": "Anathemas 2–3",
    "E08": "Anathemas 2–3",
    "E09": "Anathemas 4–5",
    "E10": "Anathema 6",
    "E11": "Anathema 10",
    "E12": MARY,
}


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"),
                      object_pairs_hook=registry._unique)


class ParallelProvenance(unittest.TestCase):
    def setUp(self):
        self.records = load("alternative.json")
        self.docs = {
            key: registry._document(key, record, registry.SOURCES / registry.DOCS[key].case)
            for key, record in self.records.items()
        }

    def span(self, row, name):
        ranges = re.findall(r"\]\(" + re.escape(name) + r"#L(\d+)-L(\d+)\)", row)
        self.assertEqual(len(ranges), 1, row)
        start, end = map(int, ranges[0])
        lines = (HERE / name).read_text(encoding="utf-8").splitlines()
        self.assertTrue(1 <= start <= end <= len(lines), row)
        return "\n".join(lines[start - 1:end]).rstrip(",")

    def test_crosswalk_routes(self):
        path = HERE / "index.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        rows = [line for line in text.splitlines() if line.startswith("|") and "passages.json" in line]
        passages = load("passages.json")
        links = load("links.json")
        self.assertCountEqual([p["id"] for p in passages], GROUPS.keys())
        self.assertCountEqual([w["evidence"] for w in links], ["E04", "E05", "E09", "E10", "E11"])
        self.assertCountEqual(re.findall(r"\[(E\d+)\]\(passages\.json#", text), GROUPS.keys())
        visited, warrants = [], []
        for row in rows:
            passage = json.loads(self.span(row, "passages.json"))
            self.assertIn(passage, passages)
            eid, key = passage["id"], passage["document"]
            visited.append(eid)
            self.assertIn(f"[{eid}](passages.json#", row)
            folder = f"../{registry.DOCS[key].case}"
            self.assertIn(f"[{key}]({folder}/README.md)", row)
            self.assertTrue((HERE / folder / "README.md").is_file())
            group = GROUPS[eid]
            name = "alternative.json" if key in self.docs else f"{folder}/case.json"
            selected = json.loads("{" + self.span(row, name) + "}")
            source = self.records[key] if key in self.docs else load(name)["documents"][key]
            self.assertEqual(selected, {group: source["passages"][group]})
            if "links.json" in row:
                warrant = json.loads(self.span(row, "links.json"))
                warrants.append(warrant)
                self.assertEqual((warrant["evidence"], warrant["document"]), (eid, key))
                literal = warrant["literal"]
                self.assertIn(f"`{literal}`", row)
                self.assertIn(literal, self.docs[key].passage_grants()[group])
                self.assertEqual(registry.DOCS[key].claims[literal], group)
        self.assertCountEqual(visited, GROUPS.keys())
        self.assertCountEqual(warrants, links)
        self.assertEqual(text.count("](links.json#"), len(links))

    def test_local_destinations_and_passage_coverage(self):
        path = HERE / "index.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        destinations = set()
        covered = set()
        for href in re.findall(r"\]\(([^)]+)\)", text):
            name, _, fragment = href.partition("#")
            target = (HERE / name).resolve()
            self.assertTrue(target.is_relative_to(registry.ROOT) and target.is_file(), href)
            destinations.add(name)
            if fragment:
                self.assertRegex(fragment, r"^L\d+-L\d+$")
                start, end = map(int, fragment[1:].split("-L"))
                lines = target.read_text(encoding="utf-8").splitlines()
                self.assertTrue(1 <= start <= end <= len(lines), href)
                if name == "alternative.json":
                    covered.add("\n".join(lines[start - 1:end]).rstrip(","))
        self.assertLessEqual({"comparison.md", "evidence.md", "gregory.md", "council.md",
                              "parallel.md"}, destinations)
        expected = []
        for key, record in self.records.items():
            self.assertIn(f"../{registry.DOCS[key].case}/case.json", destinations)
            expected.extend({loc: items} for loc, items in record["passages"].items())
        self.assertCountEqual([json.loads("{" + span + "}") for span in covered], expected)

    def test_voices_and_grant_locations(self):
        packet = {p["id"]: p["document"] for p in load("passages.json")}
        attributed = []
        for key, doc in self.docs.items():
            for item in doc.occurrences:
                if item.role == "unspecified":
                    continue
                eid = item.grammar.split()[0]
                self.assertEqual((packet[eid], GROUPS[eid]), (key, item.locator))
                attributed.append((eid, item.literal, item.speaker, item.role, item.grant))
        self.assertCountEqual(attributed, [
            ("E04", "!" + TITLE, "hypothetical dissenter", "quoted", False),
            ("E04", TITLE, "Gregory", "argued", True),
            ("E07", TITLE, "council", "presupposed", True),
            ("E08", "suffered(word,human)", "council", "presupposed", True),
            ("E10", TITLE, "council", "argued", True),
            ("E11", "crucified(word,human)", "council", "presupposed", True),
            ("E11", "god(word)", "council", "asserted", True),
        ])
        self.assertNotIn("!" + TITLE, self.docs["Gregory101"].claims)
        council = self.docs["553"]
        self.assertEqual([loc for q, loc in council.grant_locations() if q == TITLE],
                         [GROUPS["E07"], GROUPS["E10"]])
        self.assertEqual(council.claims[TITLE], GROUPS["E07"])
