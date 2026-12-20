"""Enumerate maps of the two named images independently of the Agda proof."""

import unittest
from itertools import product
from pathlib import Path


def maps(source, target):
    # Entries are in divine, human order. Equal entries share a value.
    domain = tuple(dict.fromkeys(source))
    for values in product(sorted(set(target)), repeat=len(domain)):
        f = dict(zip(domain, values))
        if tuple(f[x] for x in source) == target:
            yield f


def presentations(a, b):
    # Images in divine, human order and every section of each labeling.
    yield (a, a), {a: 0}
    yield (a, a), {a: 1}
    yield (a, b), {a: 0, b: 1}
    yield (b, a), {a: 1, b: 0}


class FacultyMapTests(unittest.TestCase):
    def test_representatives_and_relabelings(self):
        for (source, pick), (target, section) in product(
                presentations("w0", "w1"), presentations("e0", "e1")):
            with self.subTest(source=source, pick=pick, target=target, section=section):
                candidates = list(maps(source, target))
                if source[0] == source[1] and target[0] != target[1]:
                    self.assertEqual(candidates, [])
                    continue
                # Reconstruct the only possible function from the chosen origins.
                expected = {x: target[pick[x]] for x in set(source)}
                self.assertEqual(candidates, [expected])
                for y in set(target):
                    self.assertEqual(expected[source[section[y]]], y)

    def test_both_directions(self):
        wills = {1: ("w", "w"), 2: ("wd", "wh")}
        acts = {1: ("e", "e"), 2: ("ed", "eh")}
        for w, e in product(wills, acts):
            with self.subTest(wills=w, activities=e):
                forward = list(maps(wills[w], acts[e]))
                reverse = list(maps(acts[e], wills[w]))
                self.assertEqual(len(forward), int(w >= e))
                self.assertEqual(len(reverse), int(e >= w))
                for f in forward:
                    self.assertEqual(set(f.values()), set(acts[e]))
                    for g in reverse:
                        self.assertTrue(all(g[f[x]] == x for x in f))
                        self.assertTrue(all(f[g[y]] == y for y in g))
                for g in reverse:
                    self.assertEqual(set(g.values()), set(wills[w]))

    def test_shared_will_cannot_choose_two_activities(self):
        self.assertEqual(list(maps(("w", "w"), ("ed", "eh"))), [])
        self.assertEqual(list(maps(("ed", "eh"), ("w", "w"))),
                         [{"ed": "w", "eh": "w"}])
        # Even an onto permutation fails if it exchanges the two origins.
        self.assertEqual(list(maps(("wd", "wh"), ("ed", "eh"))),
                         [{"wd": "ed", "wh": "eh"}])

    def test_guide_names_checked_classification(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("All.agda", "Independence.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        self.assertIn("import Independence",
                      (agda / "All.agda").read_text(encoding="utf-8").splitlines())
        source = (agda / "Independence.agda").read_text(encoding="utf-8")
        guide = (agda / "README.md").read_text(encoding="utf-8")
        self.assertRegex(source, r"(?m)^  module FacultyMap where$")
        self.assertRegex(source, r"(?m)^    classification : ")
        self.assertIn("`FacultyMap.classification`", guide)
        self.assertIn("| 1 | 2 | no | yes |", guide)
        self.assertIn("| 2 | 1 | yes | no |", guide)

    def test_guide_names_pointwise_uniqueness(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Independence.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        source = (agda / "Independence.agda").read_text(encoding="utf-8")
        guide = (agda / "README.md").read_text(encoding="utf-8")
        self.assertIn("module FacultyMap where", source)
        body = source.partition("module FacultyMap where")[2]
        self.assertIn("unique : (f g : Map A B) (x : Carrier A) → apply f x ≡ apply g x",
                      " ".join(body.split()))
        self.assertIn("`FacultyMap.unique`", guide)
        self.assertIn("pointwise", guide)
        self.assertIn("proof records", guide)
