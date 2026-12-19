"""Follow the Spirit clause into the fork and count assignments."""

import json
import re
import unittest

from casaubon import dialogue
from casaubon.explore import CHAIN, FORK, Model, core, enumerate_homomorphisms, graph, product
from casaubon.registry import DOCS, ROOT


class PaperPatternsTests(unittest.TestCase):
    def setUp(self):
        page = ROOT / "docs/patterns/README.md"
        self.assertTrue(page.is_file())
        self.article = page.read_text(encoding="utf-8")

    def test_spirit_clause_supplies_a_source_without_exclusivity(self):
        link = re.search(
            r"\[constantinople-spirit\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)",
            self.article,
        )
        self.assertIsNotNone(link)
        first, last = map(int, link.groups())
        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        record = json.loads("\n".join(lines[first - 1:last]).rstrip(","))
        self.assertEqual((record["id"], record["document"]), ("constantinople-spirit", "381"))
        self.assertIn(record["excerpt"], self.article)
        grant = dialogue.typed("proceeds(spirit,father)")
        self.assertIn(grant, record["grants"])
        self.assertEqual(DOCS["381"].claims[grant], "Exposition of the 150, Spirit")
        closure = dialogue.close(["381"])
        self.assertEqual(dialogue.status(closure, grant), "supported")
        self.assertEqual(dialogue.status(closure, "soleorigin(spirit,father)"), "open")

    def test_assignments_before_and_after_retraction(self):
        fork, chain = graph(FORK, named=True), graph(CHAIN, named=True)
        joint = product(fork, chain)
        small, retract = core(joint)
        rows = {}
        for line in self.article.splitlines():
            if line.startswith("| `E("):
                atom, *counts = line.strip("|").split("|")
                rows[atom.strip()] = list(map(int, counts))
        for edge, variable, witnesses in [
            (("x", "c"), "x", {("a", "b")}),
            (("a", "y"), "y", {("b", "b"), ("c", "b")}),
        ]:
            with self.subTest(edge=edge):
                atom = f"`E({','.join(edge)})`"
                self.assertIn(atom, rows)
                query = Model((*fork.vertices, variable), {"E": {edge}}, fork.names)
                images = []
                for target in (fork, chain, joint, small):
                    result = enumerate_homomorphisms(query, target, limit=9**4)
                    self.assertFalse(result.truncated)
                    images.append({f[variable] for f in result.maps})
                self.assertEqual(rows[atom], list(map(len, images)))
                self.assertEqual(images[2], witnesses)
                self.assertEqual(images[3], {retract[v] for v in witnesses})
                self.assertEqual(len(images[3]), 1)
