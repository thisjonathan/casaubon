"""Separate widening the Quicumque from interpreting the added clause."""
import unittest

from casaubon import agreement
from casaubon.corpus import RULES
from tests.test_agreement_topology import GRANTS, close, skeleton


RIM = ("381", "382", "Quicumque")
ESSENCE = "sameessence(word,father)"
UNCREATED = "!created(spirit)"
PROCESSION = "proceeds(spirit,father)"
GENERATION = "begotten(word,father)"
COLLECTIVE = frozenset({UNCREATED, "jointorigin(spirit,father,word)"})


class QuicumqueScope(unittest.TestCase):
    def presentations(self, creed, statuses, rank):
        trial = {**GRANTS, "Quicumque": creed}
        self.assertEqual(len(trial), 22)
        least = {}
        for key, grants in trial.items():
            facts = close(grants)
            least[key] = facts - {r.conclusion for r in RULES.values()
                                  if facts.issuperset(r.premises)}
            self.assertLessEqual(least[key], grants)
            self.assertEqual(close(least[key]), facts)

        layers = skeleton(least), skeleton(trial), skeleton(trial, verdicts=True)
        selected = [{q: layer[q] for q in (ESSENCE, UNCREATED, PROCESSION)}
                    for layer in layers]
        complexes = [frozenset().union(*layer.values()) for layer in selected]
        self.assertEqual([agreement.triangle_class(faces, RIM) for faces in complexes],
                         statuses)
        self.assertEqual(agreement.inclusion(complexes[0], complexes[2])["rank"], rank)
        # In these trials the named rim accounts for all of H₁. Stream the
        # three families together, including faces shared by several claims.
        for layer, status in zip(selected, statuses, strict=True):
            faces = (face for family in layer.values() for face in family)
            self.assertEqual(agreement.betti1(faces), int(status == "nonzero"))
        return selected

    def test_generation_and_shared_essence(self):
        creed = GRANTS["Quicumque"]
        baseline = self.presentations(creed, ["nonzero"] * 3, 1)
        wider = creed | {GENERATION}
        self.assertEqual(close(wider), close(creed) | {GENERATION})
        self.assertNotIn(GENERATION, close(creed))
        self.assertNotIn(ESSENCE, close(wider))
        self.assertEqual(self.presentations(wider, ["nonzero"] * 3, 1), baseline)

    def test_collective_procession(self):
        creed = GRANTS["Quicumque"]
        joint = "jointorigin(spirit,father,word)"
        self.assertEqual(close(COLLECTIVE), close(creed) | {joint, "!soleorigin(spirit,father)"})
        _, _, full = self.presentations(creed, ["nonzero"] * 3, 1)
        for extra in (set(), {GENERATION}):
            with self.subTest(extra=extra):
                least, direct, verdicts = self.presentations(
                    COLLECTIVE | extra, ["absent", "absent", "nonzero"], 0)
                for layer in (least, direct):
                    self.assertNotIn(("381", "Quicumque"), frozenset().union(*layer.values()))
                    self.assertIn(("381", "382"), layer[ESSENCE])
                    self.assertIn(("382", "Quicumque"), layer[UNCREATED])
                self.assertEqual(verdicts, full)

    def test_shared_essence_fills_both_readings(self):
        for creed in (GRANTS["Quicumque"], COLLECTIVE):
            wider = creed | {GENERATION}
            self.assertEqual(close(wider | {ESSENCE}), close(wider) | {ESSENCE})
            layers = self.presentations(wider | {ESSENCE}, ["boundary"] * 3, 0)
            for stage, layer in zip(("least", "direct", "full"), layers, strict=True):
                with self.subTest(creed=creed, stage=stage):
                    self.assertIn(RIM, layer[ESSENCE])
                    faces = frozenset().union(*layer.values())
                    self.assertEqual(agreement.cycle_filling(faces, RIM),
                                     dict(status="boundary", filling=[RIM]))
                    self.assertEqual(("381", "Quicumque") in layer[PROCESSION],
                                     creed != COLLECTIVE or stage == "full")

    def test_streamed_filling(self):
        # The shared-essence face alone already fills the rim.
        self.assertEqual(agreement.betti1(iter([RIM])), 0)
        self.assertEqual(agreement.betti1((iter(RIM),)), 0)
