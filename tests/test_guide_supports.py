"""Trace the guide's phrase searches to the grants in each minimal support."""
import argparse
from contextlib import redirect_stdout
from io import StringIO
import json
import re
import shlex
import unittest

from casaubon import catalog, supports
from casaubon.registry import ROOT


class SupportsGuideTests(unittest.TestCase):
    def test_phrase_evidence_for_suffering(self):
        guide = (ROOT / "docs/supports/README.md").read_text(encoding="utf-8")
        query = "suffered(word,human)"
        premise = "crucified(word,human)"
        parser = argparse.ArgumentParser()
        catalog.configure(parser)
        hits = {}
        # Parse the printed arguments as data, without running shell text.
        for command in re.findall(r"^python[\d.]+ -B -m casaubon catalog (.*--phrase .*)$",
                                  guide.replace("\\\n", " "), re.MULTILINE):
            args = parser.parse_args([*shlex.split(command), "--json"])
            if args.question == query:
                output = StringIO()
                with redirect_stdout(output):
                    catalog.show(args)
                result = json.loads(output.getvalue())
                self.assertFalse(result["truncated"])
                for hit in result["hits"]:
                    hits[hit["id"]] = hit["question"]

        report = supports.analyze(query, docs=["431", "Cyril12", "Leo28"],
                                  max_checks=8, excerpts=True)
        graphs = {tuple(row["documents"]): row["graph"] for row in report["supports"][query]}
        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        for pid, key, direct in (("cyril-cross", "Cyril12", "SUPPORTED"),
                                 ("leo-cross", "Leo28", "OPEN")):
            with self.subTest(passage=pid):
                self.assertIn(pid, hits)
                answer = hits[pid]
                self.assertEqual((answer["key"], answer["direct"], answer["document"]),
                                 (key, direct, "SUPPORTED"))
                link = re.search(rf"\[{pid}\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide)
                self.assertIsNotNone(link)
                start, end = map(int, link.groups())
                record = json.loads("\n".join(lines[start - 1:end]).rstrip(","))
                self.assertEqual((record["id"], record["document"]), (pid, key))
                graph = graphs[(key,)]
                linked = {claim for claim, steps in graph.items() for step in steps
                          if any(ref["id"] == pid for ref in step.get("excerpts", []))}
                self.assertEqual(linked, set(record["grants"]))
                self.assertEqual(linked, {query, premise} if key == "Cyril12" else {premise})
                self.assertEqual([step["premises"] for step in graph[query]
                                  if step.get("rule") == "cross"], [[premise]])
