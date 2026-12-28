"""Trace the Cairo rim through two different warrants for the same denial."""
from pathlib import Path
import unittest

from casaubon.agreement import triangle_class
from tests.test_agreement_topology import GRANTS, close, skeleton


RIM = ("2014", "451", "681")
WILLS = "count(naturalwills,two)"
DENIAL = "!count(natures,one)"
COUNT = "count(natures,two)"
PERSONAL = "count(personalwills,one)"
QUESTIONS = (WILLS, "!divided", DENIAL)


def layers(cairo):
    grants = {"2014": cairo, "451": GRANTS["451"], "681": GRANTS["681"]}
    # skeleton closes intersections of grants or intersects individual closures.
    return tuple({q: faces[q] for q in QUESTIONS}
                 for faces in (skeleton(grants), skeleton(grants, verdicts=True)))


def classify(pair):
    return tuple(triangle_class(frozenset().union(*layer.values()), RIM)
                 for layer in pair)


class CairoRim(unittest.TestCase):
    def test_original_edges_and_personal_control(self):
        cairo = GRANTS["2014"]
        self.assertIn(PERSONAL, cairo)
        self.assertTrue({COUNT, DENIAL}.isdisjoint(close(cairo)))
        baseline = layers(cairo)
        for layer in baseline:
            self.assertEqual({q: {f for f in faces if len(f) == 2}
                              for q, faces in layer.items()},
                             {WILLS: {("2014", "681")}, "!divided": {("2014", "451")},
                              DENIAL: {("451", "681")}})
        self.assertEqual(classify(baseline), ("nonzero", "nonzero"))
        self.assertEqual(layers(cairo | {PERSONAL}), baseline)

    def test_same_verdict_different_grounds(self):
        cairo = GRANTS["2014"]
        self.assertNotIn("!count(natures,three)", close(cairo | {DENIAL}))
        self.assertIn("!count(natures,three)", close(cairo | {COUNT}))
        denial = layers(cairo | {DENIAL})
        count = layers(cairo | {COUNT})
        self.assertEqual(denial[1], count[1])
        self.assertNotIn(RIM, denial[0][DENIAL])
        self.assertIn(RIM, count[0][DENIAL])
        self.assertEqual(classify(denial), ("nonzero", "boundary"))
        self.assertEqual(classify(count), ("boundary", "boundary"))

    def test_published_trials(self):
        paper = Path(__file__).resolve().parents[1] / "docs/research/agreement-topology.md"
        self.assertTrue(paper.is_file())
        section = paper.read_text(encoding="utf-8").partition(
            "### What survives every exact presentation?")[2].partition("\n### ")[0]
        rows = [tuple(cell.strip(" `") for cell in line.split("|")[1:-1])
                for line in section.splitlines() if line.startswith("|")]
        for extra in (DENIAL, COUNT, PERSONAL):
            with self.subTest(grant=extra):
                self.assertIn((extra, *classify(layers(GRANTS["2014"] | {extra}))), rows)
