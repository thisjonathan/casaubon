"""Outgoing evidence on a chain and at three stages of information."""

import unittest
from itertools import product
from pathlib import Path


class ProductEmptyTests(unittest.TestCase):
    def test_chain_rectangle(self):
        edges = {("a", "b"), ("b", "c")}
        square = {((x, y), (u, v)) for x, u in edges for y, v in edges}
        targets = {x: {u for u in {"b"} if (x, u) in edges} for x in "abc"}
        failures = {}
        for x, y in product("abc", repeat=2):
            joint = {z for p, z in square if p == (x, y) and z == ("b", "b")}
            if joint:
                self.assertTrue(targets[x] and targets[y])
            else:
                side = "right" if targets[x] else "left"
                self.assertFalse(targets[y] if side == "right" else targets[x])
                failures[x, y] = side
        self.assertEqual(len(failures), 8)
        self.assertEqual(failures["a", "b"], "right")
        self.assertEqual(failures["b", "a"], "left")
        self.assertEqual(targets["a"], {"b"})

    def test_branching_evidence(self):
        # At r either terminal extension is possible. Evidence persists.
        future = {"r": set("rlm"), "l": {"l"}, "m": {"m"}}

        def neg(p):
            return {w for w, above in future.items() if above.isdisjoint(p)}

        upsets = [set(), {"l"}, {"m"}, set("lm"), set("rlm")]
        gaps = []
        for p, q in product(upsets, repeat=2):
            empty = neg(p & q)
            split = neg(p) | neg(q)
            self.assertLessEqual(split, empty)
            self.assertLessEqual(empty & (neg(p) | neg(neg(p))), split)
            if empty != split:
                gaps.append((p, q, empty - split))
        self.assertEqual(gaps, [({"l"}, {"m"}, {"r"}), ({"m"}, {"l"}, {"r"})])

    def test_article_names_checked_declarations(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Fourfold.agda"
        guide = root / "docs/laws/Fourfold.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        marker = "module ProductEmpty where"
        self.assertIn(marker, source)
        body = source.split(marker, 1)[1].split("\nmodule ", 1)[0]
        for name in ("excludePair", "excludeJoint", "split", "decideLeft",
                     "sufficient", "necessary", "chainExample"):
            self.assertRegex(body, rf"(?m)^ +{name} :")
            self.assertIn(f"`ProductEmpty.{name}`", article)
