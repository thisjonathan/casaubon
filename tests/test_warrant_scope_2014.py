"""Which agreements survive citing Cairo and Constantinople by passage?"""
from itertools import product
import unittest

from casaubon import agreement, theory
from casaubon.registry import ROOT
from tests.test_agreement_topology import GRANTS, skeleton
from tests.test_warrant_scope_681 import (
    CAIRO, EARLY, LATE, QUESTIONS, SUBJECT, WILLS, passage,
)


UNION = "§§4–5, union and distinction"
PERSONAL = "count(personalwills,one)"


class CairoScope(unittest.TestCase):
    def setUp(self):
        self.cairo = {loc: passage("2014", loc) for loc in (UNION, CAIRO)}
        self.council = {loc: passage("681", loc) for loc in (EARLY, LATE)}
        for key, units in (("2014", self.cairo), ("681", self.council)):
            self.assertEqual(frozenset().union(*units.values()), GRANTS[key])

    def test_cairo_proofs_and_chalcedon_pair(self):
        self.assertLessEqual({WILLS, PERSONAL}, self.cairo[CAIRO])
        requirements = theory.supports(GRANTS["2014"]).requirements
        for claim, options in requirements.items():
            for support in options:
                self.assertTrue(any(support <= unit for unit in self.cairo.values()),
                                (claim, support))

        partners = {"451": GRANTS["451"]}
        shared = theory.supports(GRANTS["2014"] | GRANTS["451"]).requirements
        requests = {("!divided", "451"): {UNION}, (SUBJECT, "451"): {CAIRO}}
        for verdicts in (False, True):
            with self.subTest(verdicts=verdicts):
                split = agreement.passage_choices(self.cairo, partners, shared, requests,
                                                  verdicts=verdicts)
                self.assertEqual(split["eligible"], requests)
                self.assertFalse(split["fixed"])
                whole = agreement.passage_choices({"2014": GRANTS["2014"]}, partners,
                                                  shared, requests, verdicts=verdicts)
                self.assertEqual(whole["fixed"], {"2014"})

    def test_circuit_depends_on_both_documents(self):
        others = {k: g for k, g in GRANTS.items() if k not in ("2014", "681")}
        for cairo, council in product((False, True), repeat=2):
            grants = others | ({"2014": GRANTS["2014"]} if cairo else self.cairo)
            grants.update({"681": GRANTS["681"]} if council else self.council)
            with self.subTest(whole_cairo=cairo, whole_council=council):
                grounds = skeleton(grants)
                verdicts = skeleton(grants, verdicts=True)
                for q in QUESTIONS + (SUBJECT,):
                    self.assertEqual(grounds[q], verdicts[q])
                faces = frozenset().union(*(grounds[q] for q in QUESTIONS))
                self.assertEqual(agreement.betti1(faces), int(cairo and council))
                self.assertEqual(agreement.betti1(faces | grounds[SUBJECT]), 0)

    def test_study_distinguishes_proof_from_pair(self):
        study = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(study.is_file())
        section = study.read_text(encoding="utf-8").partition(
            "### How much of the *Exposition* must we cite?")[2].partition("\n## ")[0]
        prose = " ".join(section.split())
        self.assertIn("§8 alone supplies both will counts", prose)
        self.assertIn("Neither passage supplies both agreements with Chalcedon", prose)
        self.assertIn("the loop survives only when both documents are whole", prose)
