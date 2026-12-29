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


def layers(cairo, witnesses=RIM):
    grants = {key: GRANTS[key] for key in witnesses}
    grants["2014"] = cairo
    # skeleton closes intersections of grants or intersects individual closures.
    return tuple({q: faces[q] for q in QUESTIONS}
                 for faces in (skeleton(grants), skeleton(grants, verdicts=True)))


def classify(pair, questions=QUESTIONS):
    return tuple(triangle_class(frozenset().union(*(layer[q] for q in questions)), RIM)
                 for layer in pair)


class CairoRim(unittest.TestCase):
    def test_named_rim_locally_and_across_the_collection(self):
        cairo = GRANTS["2014"]
        for witnesses in (RIM, GRANTS):
            with self.subTest(witnesses=len(witnesses)):
                baseline = layers(cairo, witnesses)
                self.assertEqual(classify(baseline), ("nonzero", "nonzero"))
                for layer in baseline:
                    # 553 can replace 451, but cannot share the Cairo–681 count.
                    self.assertEqual(layer[WILLS], {("2014",), ("681",), ("2014", "681")})
                    if "553" in witnesses:
                        self.assertIn(("2014", "553"), layer["!divided"])
                        self.assertIn(("553", "681"), layer[DENIAL])
                self.assertEqual(layers(cairo | {PERSONAL}, witnesses), baseline)
                for omitted in QUESTIONS:
                    with self.subTest(omitted=omitted):
                        remaining = set(QUESTIONS) - {omitted}
                        self.assertEqual(classify(baseline, remaining), ("absent", "absent"))

                denial = layers(cairo | {DENIAL}, witnesses)
                count = layers(cairo | {COUNT}, witnesses)
                self.assertEqual(classify(denial), ("nonzero", "boundary"))
                self.assertEqual(classify(count), ("boundary", "boundary"))
                self.assertEqual(denial[1], count[1])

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
        self.assertIn(("None", *classify(layers(GRANTS["2014"], GRANTS))), rows)
        for extra in (DENIAL, COUNT, PERSONAL):
            with self.subTest(grant=extra):
                self.assertIn((extra, *classify(layers(GRANTS["2014"] | {extra}))), rows)
