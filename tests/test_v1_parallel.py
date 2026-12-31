"""Follow the parallel edition from packet locators to registered grants."""
import json
import re
import unittest

from casaubon.dialogue import close, status
from casaubon.registry import DOCS, ROOT


class ParallelEditionTests(unittest.TestCase):
    def test_four_adverbs_index_and_evidence(self):
        directory = ROOT / "sources" / "_editions"
        packet = (directory / "passages.json").read_text(encoding="utf-8")
        passages = {p["id"]: p for p in json.loads(packet)}
        locations = {
            "E01": "Definition, final confession",
            "E02": "Exposition, following the five synods",
            "E03": "Union and Marian titles",
        }
        note = directory / "parallel.md"
        text = note.read_text(encoding="utf-8") if note.exists() else ""
        rows = re.findall(
            r"^\|\s*\[(E\d+)\]\(passages\.json#L(\d+)-L(\d+)\)\s*\|(.+)\|$",
            text, re.MULTILINE)
        self.assertCountEqual([row[0] for row in rows], list(locations))
        axes = {"count(subjects,one)", "count(natures,two)", "union",
                "!fusion", "!changed", "!divided", "!separated"}
        for pid, first, last, cells in rows:
            with self.subTest(passage=pid):
                edition, mapping, grants, answer = map(str.strip, cells.split("|"))
                record = passages[pid]
                key = record["document"]
                excerpt = "\n".join(packet.splitlines()[int(first) - 1:int(last)])
                self.assertEqual(json.loads(excerpt.removesuffix(",")), record)
                self.assertEqual(edition, f'[{record["locator"]}]({record["url"]})')
                doc = DOCS[key]
                self.assertEqual(mapping, f"[`{key}`](../{doc.case}/case.json)")
                direct = doc.passage_grants()[locations[pid]]
                self.assertCountEqual(re.findall(r"`([^`]+)`", grants), direct & axes)
                self.assertEqual(answer, status(close([key]), "united").upper())
