"""Follow the front-page guide from local excerpts to reversible readings."""
import json
import re
import unittest

from casaubon.dialogue import Session
from casaubon.registry import DOCS, ROOT, SOURCES
from tests.test_guide_history_routes import anchors


GUIDE = SOURCES / "_editions/evidence.md"


class FrontPageEvidence(unittest.TestCase):
    def test_evidence_routes(self):
        article = GUIDE.read_text(encoding="utf-8") if GUIDE.is_file() else ""
        destinations = set()
        records = {}
        for label, href in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", article):
            if href.startswith("https://"):
                continue
            name, _, fragment = href.partition("#")
            target = (GUIDE.parent / name).resolve()
            self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), href)
            destinations.add(target.relative_to(ROOT).as_posix())
            if not fragment:
                continue
            span = re.fullmatch(r"L(\d+)-L(\d+)", fragment)
            if target.suffix == ".md" and span is None:
                # A heading survives prose edits that would shift the cited lines.
                self.assertIn(fragment, set(anchors(target.read_text(encoding="utf-8"))), href)
                continue
            self.assertIsNotNone(span, href)
            start, end = map(int, span.groups())
            lines = target.read_text(encoding="utf-8").splitlines()
            self.assertTrue(1 <= start <= end <= len(lines), href)
            if target.suffix == ".json":
                row = json.loads("\n".join(lines[start - 1:end]).rstrip(","))
                key = row.get("id", row.get("evidence"))
                self.assertIn(key, label)
                self.assertIn(row, json.loads(target.read_text(encoding="utf-8")))
                records[target.name, key] = row

        required = {
            "docs/history/divine-plurals.md", "casaubon/plurals.py",
            "sources/02-hypostasis/README.md", "sources/02-hypostasis/dialogue.txt",
            "docs/history/gregory-and-vincent.md", "docs/research/triangle-evidence.md",
            "tests/test_v1_links.py", "tests/test_warrant_adequacy.py",
            "tests/test_reading_probes.py", "sources/_editions/passages.json",
            "sources/_editions/links.json", "sources/catalog.json",
        } | {f"sources/{DOCS[k].case}/case.json"
             for k in ("Gregory101", "Cyril12", "553", "362", "Vincent14")}
        self.assertLessEqual(required, destinations)

        for key, doc in (("cyril-cross", "Cyril12"), ("gregory-passion", "Gregory101"),
                         ("vincent-union", "Vincent14")):
            row = records["catalog.json", key]
            self.assertEqual(row["document"], doc)
            self.assertTrue(row["excerpt"] and row["gloss"])
            self.assertLessEqual(set(row["grants"]), set(DOCS[doc].claims))
        self.assertEqual(records["passages.json", "E12"]["excerpt"],
                         records["catalog.json", "gregory-passion"]["excerpt"])
        self.assertEqual(records["passages.json", "E08"]["document"], "553")
        self.assertEqual(records["passages.json", "E06"]["document"], "Gregory101")
        expected = {"E04": ("Gregory101", "theotokos(mary)"),
                    "E05": ("Gregory101", "mind(word)"),
                    "E09": ("553", "mind(word)"),
                    "E10": ("553", "theotokos(mary)"),
                    "E11": ("553", "crucified(word,human)")}
        # A correct inventory can still point a reader to another row's warrant.
        linked_pairs = re.findall(
            r"^\| \[(E\d+)\]\(passages\.json#[^)]+\)[^|]*\| \[(E\d+)[^\]]*\]\(links\.json#",
            article, re.M)
        self.assertCountEqual(linked_pairs, [(key, key) for key in expected])
        for key, (doc, claim) in expected.items():
            passage, warrant = records["passages.json", key], records["links.json", key]
            self.assertEqual((passage["document"], warrant["document"], warrant["literal"]),
                             (doc, doc, claim))
            self.assertIn(claim, DOCS[doc].claims)
            self.assertTrue(passage["context"] and warrant["warrant"])

    def test_missing_personal_count(self):
        article = GUIDE.read_text(encoding="utf-8") if GUIDE.is_file() else ""
        blocks = re.findall(r"```dialogue\n(.*?)\n```", article, re.S)
        self.assertEqual(len(blocks), 1)
        session = Session()
        for move in blocks[0].splitlines():
            session.turn(move)
        three, one = "count(hypostases,three)", "count(hypostases,one)"
        retained = set(DOCS["362"].claims) - {three}
        self.assertEqual([(books, set(local), q, result)
                          for books, local, q, result, _ in session.samples[-4:]], [
            ((), retained, three, "open"), ((), retained, one, "open"),
            (("362",), retained, three, "supported"), (("362",), retained, one, "opposed"),
        ])
