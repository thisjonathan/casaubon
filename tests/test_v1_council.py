"""Check the routes from the parallel edition to the excerpts and v1 grants."""
import json
import re
import unittest

from casaubon.dialogue import status
from casaubon.provenance import build_graph
from casaubon.registry import DOCS, SOURCES
from casaubon.theory import closure


class CouncilEdition(unittest.TestCase):
    def test_index_reaches_each_excerpt_and_its_registered_passage(self):
        folder = SOURCES / "_editions"
        packet = (folder / "passages.json").read_text(encoding="utf-8")
        records = [r for r in json.loads(packet) if r["document"] == "553"]
        doc = DOCS["553"]
        case = (SOURCES / doc.case / "case.json").read_text(encoding="utf-8")
        note = folder / "council.md"
        self.assertTrue(note.is_file(), note)
        rows = re.findall(
            r"^\| \[(E\d+)\]\(passages\.json#L(\d+)-L(\d+)\) \| "
            r"\[([^\]]+)\]\(([^)]+)\) \| "
            rf"\[([^\]]+)\]\(\.\./{re.escape(doc.case)}/case\.json#L(\d+)-L(\d+)\) \|$",
            note.read_text(encoding="utf-8"), re.MULTILINE,
        )
        self.assertCountEqual([row[0] for row in rows], [r["id"] for r in records])
        units = {"E07": "Anathemas 2–3", "E08": "Anathemas 2–3",
                 "E09": "Anathemas 4–5", "E10": "Anathema 6", "E11": "Anathema 10"}
        for key, first, last, locator, url, unit, start, end in rows:
            with self.subTest(key=key):
                record = next(r for r in records if r["id"] == key)
                excerpt = "\n".join(packet.splitlines()[int(first) - 1:int(last)])
                self.assertEqual(json.loads(excerpt.rstrip(",")), record)
                self.assertEqual((locator, url, unit), (record["locator"], record["url"], units[key]))
                block = "\n".join(case.splitlines()[int(start) - 1:int(end)])
                linked = json.loads("{" + block.rstrip(",") + "}")
                self.assertEqual({k: set(v) for k, v in linked.items()},
                                 {unit: doc.passage_grants()[unit]})

    def test_which_commitments_survive_withdrawal(self):
        doc = DOCS["553"]
        grants = set(doc.claims)
        groups = doc.passage_grants()
        graph = build_graph(["553"])
        title, mind = "theotokos(mary)", "mind(word)"
        cross, suffering = "crucified(word,human)", "suffered(word,human)"
        self.assertEqual(groups["Anathemas 2–3"],
                         {"born(word,mary,human)", "sameperson(child,word)"})
        self.assertIn(mind, groups["Anathemas 4–5"])
        self.assertEqual(groups["Anathema 6"], {title})
        self.assertEqual(groups["Anathema 10"], {cross, "god(word)"})
        self.assertEqual({step.get("locator") or step["rule"] for step in graph[title]},
                         {"Anathema 6", "title"})
        self.assertIn(title, closure(groups["Anathemas 2–3"] | groups["Anathema 10"]))
        self.assertEqual(closure(grants - {title}), closure(grants))
        self.assertEqual([s["rule"] for s in graph[suffering]], ["cross"])
        self.assertEqual(closure(grants | {suffering}), closure(grants))
        self.assertEqual(status(closure(grants - {mind}), mind), "open")
        self.assertEqual(status(closure(grants), "suffered(word,divine)"), "open")
        without_ten = grants - groups["Anathema 10"]
        self.assertEqual(status(closure(without_ten), suffering), "open")
        self.assertEqual(status(closure(without_ten | {suffering}), suffering), "supported")
        self.assertEqual(status(closure(without_ten), title), "supported")
