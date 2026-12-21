"""Compare the offline atlas with direct evaluation, independently of browser layout."""
from collections import Counter
from itertools import combinations
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from casaubon import dialogue, visualize
from casaubon.corpus import DOCS

ROOT = Path(__file__).resolve().parents[1]
GRANTS = {k: frozenset(d.claims) for k, d in DOCS.items()}


def close(xs):
    return set(dialogue.close([], dict.fromkeys(xs, "atlas check")))


class Atlas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = visualize.build_data()

    def test_proof_changes_only_under_one_intersection(self):
        model = self.data["proof"]
        self.assertEqual(len(model["domain"]), 65)
        self.assertEqual(set(model["domain"]), set().union(*(close(g) for g in GRANTS.values())))
        left, right = [x["panels"] for x in model["variants"]]
        self.assertEqual(len(left["full"]["closure"]), 14)
        self.assertEqual(left["full"]["closure"], right["full"]["closure"])
        for i, variant in enumerate([left, right]):
            source = GRANTS["431"] | ({visualize.BIRTH} if i else set())
            for key, panel in variant.items():
                expected = source if key == "full" else source & GRANTS[key]
                self.assertEqual(set(panel["direct"]), expected)
                self.assertEqual(set(panel["closure"]), close(expected))
                self.assertEqual(set(panel["certificates"]), set(model["nodes"]))
                for q, certificate in panel["certificates"].items():
                    self.assertIn("module Inspection where", certificate)
                    if key != "full":
                        self.assertNotIn("read-431", certificate)
                self.assertEqual(visualize.TITLE in panel["closure"], key != "1994" or i == 1)
        cyril = self.data["documents"]["431"]["passages"]
        self.assertTrue(cyril)
        self.assertFalse(any(visualize.BIRTH in p["grants"] for p in cyril))

    def test_all_common_faces_and_cohomology(self):
        individual = {k: close(g) for k, g in GRANTS.items()}
        for q, model in self.data["agreement"].items():
            vertices = [k for k, s in individual.items() if q in s]
            facets = list(map(set, model["facets"]))
            self.assertFalse(any(a < b for a in facets for b in facets))
            for size in range(1, len(vertices)+1):
                for face in combinations(vertices, size):
                    direct = frozenset.intersection(*(GRANTS[k] for k in face))
                    self.assertEqual(q in close(direct), any(set(face) <= f for f in facets), (face, q))
            self.assertEqual(model["betti1"], 0, q)
        edges = list(map(set, self.data["agreement"][visualize.PASSION]["edges"]))
        self.assertIn({"Cyril12", "Gregory101"}, edges)
        self.assertIn({"Cyril12", "Leo28"}, edges)
        self.assertNotIn({"Gregory101", "Leo28"}, edges)
        # A cycle of three edges with no common support, then the filled triangle.
        grants = {"a": {"x", "z"}, "b": {"x", "y"}, "c": {"y", "z"}}
        requirements = [{"x"}, {"y"}, {"z"}]
        self.assertEqual(visualize.complex_data(grants, requirements)["betti1"], 1)
        grants["c"].add("x")
        self.assertEqual(visualize.complex_data(grants, requirements)["betti1"], 0)

    def test_observations_on_every_underlying_state(self):
        model = self.data["quotient"]
        variables = set(model["variables"])
        self.assertEqual(len(variables), 11)
        states = {xs & variables for xs in GRANTS.values()}
        while True:
            before = len(states)
            for a, b in combinations(list(states), 2):
                states.update((a | b, a & b))
            if before == len(states):
                break
        masks = [variables] + [frozenset.union(*(GRANTS[k] for k in keys))
                               for keys in model["probes"]]
        signatures = []
        for row in model["profiles"]:
            for raw in row["inputs"]:
                xs = frozenset(raw)
                states.remove(xs)
                for test, answer in zip(masks, row["answers"], strict=True):
                    self.assertEqual(set(answer), close(xs & test) & visualize.QUESTIONS.keys())
            signatures.append(tuple(map(tuple, row["answers"])))
        self.assertFalse(states)
        self.assertEqual(sum(len(r["inputs"]) for r in model["profiles"]), 336)
        self.assertEqual(len(signatures), 216)
        self.assertEqual(sum(len(row[0]) == 5 for row in signatures), 96)
        for i, pair in enumerate([(18, 96), (45, 24), (144, 2), (216, 1)], 1):
            counts = Counter(row[:i] for row in signatures)
            self.assertEqual((len(counts), max(counts.values())), pair)

    def test_cover_relation_and_verdicts(self):
        for q, model in self.data["lattice"].items():
            nodes = model["nodes"]
            points = [set(x["premises"]) for x in nodes]
            for i, a in enumerate(points):
                self.assertEqual(q in close(a), nodes[i]["proves"])
                for j, b in enumerate(points):
                    self.assertIn(a & b, points)
                    self.assertIn(a | b, points)
                    self.assertEqual([i, j] in model["covers"],
                                     a < b and not any(a < c < b for c in points))
        for k, doc in self.data["documents"].items():
            known = dialogue.close([k])
            for q, v in doc["verdicts"].items():
                self.assertEqual(dialogue.status(known, q), v)
        self.assertEqual(self.data["chronology"], sorted((k for k in DOCS if k.isdecimal()), key=int))

    def test_obstruction_is_minimal(self):
        model = self.data["obstruction"]
        self.assertEqual(set(model["minimal"]), set(model["constraints"]))
        for mask, allowed in enumerate(model["solutions"]):
            self.assertEqual(bool(allowed), mask != 7)
            for i, row in enumerate(model["assignments"]):
                n, m = row["contributors"], row["principles"]
                self.assertEqual(i in allowed, not (
                    (mask & 1 and n != 2) or (mask & 2 and m != 1) or (mask & 4 and m != n)))

    def test_html_and_json_share_one_deterministic_model(self):
        for view in visualize.VIEWS:
            raw = self.run_cli(view, "--json").stdout
            self.assertEqual(json.loads(raw), json.loads(visualize.serialize(dict(self.data, view=view))))
        html = self.run_cli("quotient").stdout.decode()
        self.assertEqual(html, visualize.render(self.data))
        match = re.search(r'<script type="application/json" id="data">(.*?)</script>', html)
        self.assertEqual(json.loads(match[1]), json.loads(visualize.serialize(self.data)))
        self.assertNotRegex(html, r'<(?:link|script|img)\b[^>]*\b(?:src|href)=')
        self.assertNotIn("</script><script>oops", visualize.render({"a": "</script><script>oops"}))
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "atlas.html"
            self.run_cli("proof", "-o", file)
            before = file.read_bytes()
            self.assertEqual(before, self.run_cli("proof").stdout)
            self.assertNotEqual(self.run_cli("history", "-o", file, check=False).returncode, 0)
            self.assertEqual(before, file.read_bytes())

    def run_cli(self, *args, check=True):
        return subprocess.run([sys.executable, "-B", "-m", "casaubon", "visualize", *args],
                              env={**os.environ, "PYTHONHASHSEED": "53", "PYTHONIOENCODING": "ascii"},
                              cwd=ROOT, capture_output=True, check=check)
