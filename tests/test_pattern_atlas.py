"""Verify the dataset used by both views of the offline pattern atlas."""
import importlib.util
import json
from itertools import permutations
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import explore


class PatternAtlasTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.pattern_atlas"))
        from casaubon import pattern_atlas
        self.atlas = pattern_atlas

    def snapshot(self, page):
        return json.loads(page.split('<script type="application/json" id="data">')[1]
                          .split('</script>')[0])

    def test_every_alignment_and_map(self):
        cases = self.snapshot(self.atlas.render())
        self.assertEqual(len(cases), 12)
        for reach in (False, True):
            fork = explore.graph(explore.FORK, named=True, reach=reach)
            alignments = dict(explore.alignments(reach=reach))
            for order in permutations(fork.vertices):
                with self.subTest(reach=reach, order=order):
                    chain = explore.graph(explore.CHAIN, named=True, reach=reach)
                    chain.names = dict(zip("abc", order))
                    product = explore.product(fork, chain)
                    core, retract = explore.core(product)
                    self.assertEqual(core, alignments[order])
                    case, = [c for c in cases if c["reach"] == reach
                             and c["order"] == list(order)]
                    for key, model in zip(("fork", "chain", "product", "core"),
                                          (fork, chain, product, core)):
                        expected = dict(vertices=model.vertices, names=model.names,
                                        edges=sorted(model.relations["E"]))
                        self.assertEqual(case[key], json.loads(json.dumps(expected)))
                    self.assertEqual(case["images"], [list(retract[v]) for v in product.vertices])
                    self.assertEqual(case["retained"],
                                     [e in core.relations["E"]
                                      for e in sorted(product.relations["E"])])

    def test_embedding(self):
        value = "</script><script>alert('&')<!--\u2028"
        with patch.object(self.atlas, "comparisons", return_value=[value]):
            page = self.atlas.render()
        self.assertNotIn(value, page)
        self.assertEqual(self.snapshot(page), [value])

    def test_exclusive_output(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "Δ atlas.html"
            command = [sys.executable, "-B", "-m", "casaubon.pattern_atlas",
                       "--output", str(path)]
            result = subprocess.run(command, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(path.read_bytes(), self.atlas.render().encode())
            path.write_bytes(b"keep")
            result = subprocess.run(command, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn(b"Traceback", result.stderr)
            self.assertEqual(path.read_bytes(), b"keep")
