"""Check the source reading behind the hypothetical fork."""
import json
from pathlib import Path
import re
import unittest

from casaubon.dialogue import Session


class ExploreGuideTests(unittest.TestCase):
    def test_fork_grants_and_exclusivity(self):
        root = Path(__file__).resolve().parents[1]
        guide = (root / "docs/explore/README.md").read_text(encoding="utf-8")
        catalog = json.loads((root / "sources/catalog.json").read_text(encoding="utf-8"))
        clause = next(row for row in catalog if row["id"] == "constantinople-spirit")
        document = clause["document"]
        self.assertIn("proceeds(spirit,father)", clause["grants"])
        blocks = [block for block in re.findall(r"```text\n(.*?)```", guide, re.S)
                  if f"use {document}" in block]
        self.assertTrue(blocks, "Missing dialogue for the Spirit clause")
        self.assertIn(clause["excerpt"], guide)
        session = Session()
        for line in blocks[0].splitlines():
            move, _, expected = line.partition("#")
            reply = session.turn(move)
            if "?" in move:
                self.assertEqual(reply[0].split()[0], expected.strip(), move)

        self.assertCountEqual(
            [(docs, local, claim, verdict)
             for docs, local, claim, verdict, _ in session.samples],
            [((document,), (), "begotten(word,father)", "supported"),
             ((document,), (), "proceeds(spirit,father)", "supported"),
             ((document,), (), "soleorigin(spirit,father)", "open")],
        )
