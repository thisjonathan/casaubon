"""Follow the reading desk's Greek example to its two signed premises."""
import argparse
import json
import re
import shlex
import unittest
from contextlib import redirect_stdout
from io import StringIO

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


class ReaderGuideTests(unittest.TestCase):
    def test_prior_absence_from_phrase_to_judgments(self):
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        # Parse the documented arguments as data, without executing shell text.
        example = re.search(r"^python[\d.]+ -B -m casaubon catalog (.*--phrase .*)$",
                            guide, re.MULTILINE)
        self.assertIsNotNone(example, "missing catalog phrase check")
        parser = argparse.ArgumentParser()
        catalog.configure(parser)
        args = parser.parse_args([*shlex.split(example[1]), "--json"])
        self.assertEqual((args.phrase, args.question), ("οὐκ ἦν", "priorabsence(word)"))
        output = StringIO()
        with redirect_stdout(output):
            catalog.show(args)
        result = json.loads(output.getvalue())
        self.assertFalse(result["truncated"])
        self.assertEqual([h["id"] for h in result["hits"]], ["arius-before", "nicaea-before"])

        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        for hit in result["hits"]:
            with self.subTest(passage=hit["id"]):
                target = re.escape(f"[{hit['id']}](../../sources/catalog.json#L")
                link = re.search(target + r"(\d+)\)(.*)", guide)
                self.assertIsNotNone(link)
                line = int(link[1])
                self.assertTrue(1 <= line <= len(lines))
                self.assertEqual(lines[line - 1].strip(), f'"id": "{hit["id"]}",')
                self.assertIn("mapping", hit)
                mapping = hit["mapping"]
                grant, = mapping["grants"]
                known = dialogue.close([mapping["document"]])
                verdict = dialogue.status(known, args.question).upper()
                self.assertEqual(hit["question"]["document"], verdict)
                self.assertEqual(hit["question"]["direct"], verdict)
                for value in (mapping["locator"], f"`{grant}`", f"`{verdict}`"):
                    self.assertIn(value, link[2])
