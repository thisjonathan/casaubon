"""What disappears when one clause of the Alexandrian agreement is withheld?"""
import unittest

from casaubon import supports, theory
from casaubon.corpus import DOCS


class AlexandrianAgreementTests(unittest.TestCase):
    def compare(self, omission):
        compare = getattr(supports, "compare_grant", None)
        self.assertTrue(callable(compare), "Expected supports.compare_grant")
        return compare(omission)

    def test_three_omissions_against_every_partner(self):
        relation = "sameessence(word,father)"
        essence = "count(essences,one)"
        persons = "count(hypostases,three)"
        grants = set(DOCS["362"].claims)
        self.assertEqual(grants, {relation, essence, persons})
        trials = [
            (relation, {relation}, {"325", "381", "382", "451"}, 4, 4),
            (essence, {essence, "!count(essences,two)", "!count(essences,three)"},
             {"Tert25", "382", "553"}, 3, 9),
            (persons, {persons, "!count(hypostases,one)", "!count(hypostases,two)"},
             {"382", "553"}, 2, 6),
        ]
        vocabulary = set().union(*(doc.claims for doc in DOCS.values()))
        basis = theory.supports(vocabulary).requirements
        full = theory.closure(grants)
        self.assertEqual(len(full), 7)
        partners = set(DOCS) - {"362"}
        self.assertEqual(len(partners), 21)
        for grant, signs, affected, count, total in trials:
            with self.subTest(grant=grant):
                for sign in signs:
                    self.assertEqual(basis[sign], {frozenset({grant})})
                self.assertEqual(theory.closure(grants - {grant}), full - signs)
                omission = ("362", grant)
                report = self.compare(omission)
                losses = supports.agreement_losses(omission)
                for method in ("conclusions", "grounds"):
                    self.assertEqual(set(report[method]), partners)
                    self.assertEqual(losses[method], {key: signs for key in affected})
                    self.assertEqual(len(losses[method]), count)
                    self.assertEqual(sum(map(len, losses[method].values())), total)
                    for key, pair in report[method].items():
                        before = full & theory.closure(DOCS[key].claims)
                        self.assertEqual(pair, (before, before - signs), key)

    def test_suffering_can_survive_without_common_grounds(self):
        suffering = "suffered(word,human)"
        omission = ("Cyril12", suffering)
        report = self.compare(omission)
        for key in ("Gregory101", "431"):
            self.assertEqual(report["conclusions"][key], ({suffering}, {suffering}))
        self.assertEqual(report["grounds"]["Gregory101"], ({suffering}, set()))
        self.assertEqual(report["grounds"]["431"], (set(), set()))
        passion = {suffering, "crucified(word,human)"}
        for method in ("conclusions", "grounds"):
            self.assertEqual(report[method]["553"], (passion, passion))
        self.assertEqual(supports.agreement_losses(omission), {
            "conclusions": {}, "grounds": {"Gregory101": {suffering}},
        })
