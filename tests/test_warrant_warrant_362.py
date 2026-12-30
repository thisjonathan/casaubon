"""What disappears when one clause of the Alexandrian agreement is withheld?"""
import unittest
from pathlib import Path

from casaubon import supports, theory
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.dialogue import status
from casaubon.rulecheck import validate_rules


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

    def test_inferring_shared_essence_from_both_counts(self):
        relation = "sameessence(word,father)"
        counts = ("count(essences,one)", "count(hypostases,three)")
        trial = {**RULES, "bearers": Rule(counts, relation, "Trial identification of the bearers.")}
        validate_rules(trial)
        full = set(DOCS["362"].claims)
        reduced = full - {relation}
        self.assertEqual(reduced, set(counts))
        recovered = theory.closure(reduced, trial)
        self.assertEqual(recovered, theory.closure(full))
        self.assertEqual(recovered, theory.closure(full, trial))

        council = DOCS["553"].claims
        self.assertEqual({p for p, loc in council.items() if loc == "Anathema 1"}, reduced)
        registered = theory.closure(council)
        inferred = theory.closure(council, trial)
        self.assertEqual(status(registered, relation), "open")
        self.assertEqual(inferred, registered | {relation})
        self.assertEqual(status(inferred, relation), "supported")
        for key, retains_proof in (("325", False), ("382", True)):
            with self.subTest(partner=key):
                partner = set(DOCS[key].claims)
                self.assertIn(relation, partner)
                self.assertEqual(reduced & partner, reduced if retains_proof else set())
                self.assertIn(relation, theory.closure(full & partner, trial))
                independent = recovered & theory.closure(partner, trial)
                common = theory.closure(reduced & partner, trial)
                self.assertIn(relation, independent)
                self.assertEqual(relation in common, retains_proof)

        study = Path(__file__).resolve().parents[1] / "docs/studies/02-hypostasis.md"
        self.assertTrue(study.is_file(), study)
        passage = " ".join(study.read_text(encoding="utf-8").split())
        before = status(registered, relation).upper()
        after = status(inferred, relation).upper()
        self.assertIn(f"For `553` the relation changes from `{before}` to `{after}`", passage)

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
