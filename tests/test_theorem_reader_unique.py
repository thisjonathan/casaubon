"""Check read-back on the entire carrier, including any unused values."""

import unittest
from itertools import product
from pathlib import Path


class NatureReaderTests(unittest.TestCase):
    def test_all_slot_assignments_up_to_three_values(self):
        for size in range(1, 4):
            carrier = range(size)
            for divine, human in product(carrier, repeat=2):
                with self.subTest(size=size, divine=divine, human=human):
                    readers = [r for r in product("DH", repeat=size)
                               if r[divine] == "D" and r[human] == "H"]
                    if divine == human:
                        self.assertEqual(readers, [])
                    elif size == 2:
                        self.assertEqual(readers, [("D", "H") if divine == 0
                                                   else ("H", "D")])
                    else:
                        spare, = set(carrier) - {divine, human}
                        self.assertCountEqual([r[spare] for r in readers], ["D", "H"])

    def test_reader_article_matches_declarations(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Independence.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        source = (agda / "Independence.agda").read_text(encoding="utf-8")
        guide = (agda / "README.md").read_text(encoding="utf-8")
        self.assertIn("### What forces two natural wills?", guide)
        article = guide.partition("### What forces two natural wills?")[2].split("### ")[0]
        for name in ("recoverNature", "readBack"):
            self.assertIn(f"  {name} :", source)
            self.assertIn(f"`{name}`", article)
        self.assertIn("  module NatureReader where", source.splitlines())
        body = source.partition("  module NatureReader where")[2]
        reader, unused, example = body.partition("    module Unused where")
        self.assertIn("    canonical :", reader)
        self.assertIn("    unique :", reader)
        self.assertIn("Reads (image Q) r → Reads (image Q) s → (x : Carrier Q) → r x ≡ s x",
                      " ".join(reader.split()))
        self.assertTrue(unused)
        self.assertIn("    reads :", example)
        self.assertIn("disagree : extend divine spare ≢ extend human spare", example)
        for name in ("canonical", "unique", "Unused.disagree"):
            self.assertIn(f"`NatureReader.{name}`", article)
