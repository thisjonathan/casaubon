"""Check the exported Markdown against the underlying source records."""
from dataclasses import replace
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import catalog
from casaubon.corpus import SEVEN
from casaubon.registry import CASES, DOCS, ROOT


def sections(page):
    chunks = re.split(r'<a id="([^"]+)"></a>\n\n', page)
    return dict(zip(chunks[1::2], chunks[2::2]))


class SourceIndexTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / "casaubon/index.py").is_file(), "missing index module")
        from casaubon import index
        self.index = index

    def test_cli_is_read_only_and_stable(self):
        with TemporaryDirectory() as folder:
            for seed in ("1", "23"):
                result = subprocess.run(
                    [sys.executable, "-B", "-m", "casaubon.index"], cwd=folder,
                    env=dict(os.environ, PYTHONPATH=str(ROOT), PYTHONHASHSEED=seed,
                             PYTHONIOENCODING="ascii"), capture_output=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.decode("utf-8"), self.index.render())
                self.assertEqual(result.stderr, b"")
            self.assertEqual(list(Path(folder).iterdir()), [])

    def test_every_link_and_grant_in_both_directions(self):
        page = self.index.render()
        blocks = sections(page)
        targets = re.findall(r'\]\(#([^)]+)\)', page)
        self.assertEqual(len(blocks), page.count('<a id="'))
        self.assertEqual(set(targets), set(blocks))
        excerpts = catalog.load()
        actual = []
        expected_reverse = []
        for key, doc in DOCS.items():
            header = blocks["ref-doc-" + key]
            self.assertIn(doc.title, header)
            self.assertIn(doc.url, header)
            self.assertIn(f"sources/{doc.case}/case.json", header)
            for anchor, body in blocks.items():
                if not anchor.startswith(f"ref-passage-{key}-"):
                    continue
                locator = body.splitlines()[0].removeprefix("#### ")
                self.assertIn(f"#ref-doc-{key})", body)
                for literal, predicate, tail in re.findall(
                        r"^- \[`([^`]+)`\]\(#([^)]+)\)(.*)$", body, re.M):
                    actual.append((key, locator, literal))
                    sign = "deny" if literal.startswith("!") else "affirm"
                    head = literal.lstrip("!").split("(")[0]
                    self.assertEqual(predicate, f"ref-predicate-{sign}-{head}")
                    expected_reverse.append((predicate, literal, key, anchor))
                    self.assertCountEqual(re.findall(r"#ref-excerpt-([a-z0-9-]+)", tail),
                                          [p.id for p in excerpts if p.document == key
                                           and literal in p.grants])
        self.assertCountEqual(actual, [(key, loc, g) for key, doc in DOCS.items()
                                       for g, loc in doc.claims.items()])
        reverse = [(pid, grant, key, anchor) for pid, body in blocks.items()
                   if pid.startswith("ref-predicate-")
                   for grant, key, anchor in re.findall(
                       r"^- `([^`]+)` · \[`(\w+)`\]\(#([^)]+)\)$", body, re.M)]
        self.assertCountEqual(reverse, expected_reverse)
        for p in excerpts:
            body = blocks["ref-excerpt-" + p.id]
            self.assertIn(p.url, body)
            for grant in p.grants:
                loc = DOCS[p.document].claims[grant]
                anchor = self.index.passage_id(p.document, loc)
                self.assertIn(f"[`{grant}`](#{anchor})", body)

    def test_definitions_and_transcript_use(self):
        blocks = sections(self.index.render())
        for number, case in CASES.items():
            body = blocks["ref-case-" + number]
            self.assertIn(case.question, body)
            definitions, uses = body.split("Transcript uses")
            self.assertCountEqual(re.findall(r"#ref-doc-(\w+)", definitions), case.books)
            selected = set()
            for line in case.path.read_text(encoding="utf-8").splitlines():
                move = line.partition("#")[0].split()
                if move[:1] == ["use"] or move[1:2] == ["uses"]:
                    selected.update(move[1:] if move[0] == "use" else move[2:])
            selected.discard("none")
            if "seven" in selected:
                selected.remove("seven")
                selected.update(SEVEN)
            self.assertCountEqual(re.findall(r"#ref-doc-(\w+)", uses), selected)
            for key in DOCS:
                backlinks = blocks["ref-doc-" + key].split("Used in")[1]
                self.assertEqual(f"#ref-case-{number})" in backlinks, key in selected)
        self.assertIn("#ref-doc-381", blocks["ref-case-09"].split("Transcript uses")[1])
        self.assertIn("Exercise", blocks["ref-case-10"])
        self.assertNotIn("#ref-doc-", blocks["ref-case-10"])
        self.assertNotIn("#ref-passage-1439-", blocks["ref-predicate-affirm-proceeds"])

    def test_comments_local_claims_and_discharge(self):
        lines = ["# use 325", "use none", "A ~ fusion # B uses 381",
                 "A + god(word)", "push", "A uses 431", "A by title", "pop"]
        self.assertEqual(self.index.selections(lines), {"431"})
        self.assertEqual(self.index.selections(["use seven", "use none"]), set(SEVEN))
        with self.assertRaisesRegex(ValueError, "trial:2"):
            self.index.selections(["use none", "A uses imaginary"], "trial")

    def test_catalog_only_has_no_document_link(self):
        p = replace(catalog.load()[0], document=None, grants=())
        with patch.object(catalog, "load", return_value=[p]):
            blocks = sections(self.index.render())
            body = blocks["ref-excerpt-" + p.id]
        self.assertIn(f"[{p.id}](#ref-excerpt-{p.id})", blocks["ref-excerpts"])
        self.assertIn("Catalog only", body)
        self.assertNotIn("#ref-doc-", body)

    def test_ipv6_edition_authority_and_path(self):
        passage = next(row for row in catalog.load() if row.id == "leo-cross")
        for host in ("[::]", "[2001:db8::1]"):
            for port in ("", ":1", ":443"):
                authority = f"https://{host}{port}"
                for suffix in ("", "/[x]"):
                    url = authority + suffix
                    expected = authority + ("/%5Bx%5D" if suffix else "")
                    book = replace(DOCS["681"], url=url)
                    row = replace(passage, url=url)
                    with self.subTest(url=url), patch.dict(DOCS, {"681": book}), \
                            patch.object(catalog, "load", return_value=[row]):
                        blocks = sections(self.index.render())
                        for anchor in ("ref-doc-681", "ref-excerpt-leo-cross"):
                            self.assertIn(f"[Edition]({expected})", blocks[anchor])

    def test_escape_and_collisions(self):
        attack = '<img> [bad](#fake)\n# fake `code` &'
        doc = replace(DOCS["381"], title=attack, url="https://example.org/a) `[x]",
                      claims={"god(word)": "A B", "beforeages(word)": "A-B"})
        with patch.dict(DOCS, {"381": doc}), patch.object(catalog, "load", return_value=[]):
            page = self.index.render()
        self.assertNotIn("<img>", page)
        self.assertNotIn("](#fake)", page)
        self.assertNotIn("\n# fake", page)
        self.assertIn("&amp;", page)
        self.assertIn("a%29%20%60%5Bx%5D", page)
        self.assertEqual(page.count('<a id="ref-passage-381-'), 2)
        with patch.object(self.index, "passage_id", return_value="ref-duplicate"):
            with self.assertRaisesRegex(ValueError, "duplicate"):
                self.index.render()
