"""Can one citation of the Exposition supply both sides of the Cairo circuit?"""
import unittest

from casaubon import agreement, theory
from casaubon.registry import DOCS, ROOT
from tests.test_agreement_topology import GRANTS, skeleton


EARLY = "Exposition, following the five synods"
LATE = "Exposition, natural volitions and action"
CAIRO = "§8, natural faculties and personal will"
SUBJECT = "count(subjects,one)"
WILLS = "count(naturalwills,two)"
QUESTIONS = (WILLS, "!count(natures,one)", "!divided")


def passage(key, locator):
    return frozenset(p for p, label in DOCS[key].claims.items() if label == locator)


class ExpositionScope(unittest.TestCase):
    def setUp(self):
        self.units = {label: passage("681", label) for label in (EARLY, LATE)}
        self.assertEqual(self.units[EARLY] | self.units[LATE], GRANTS["681"])

    def test_each_minimal_proof_belongs_to_one_passage(self):
        early = {SUBJECT, "count(natures,two)", "mind(word)", "union", "god(word)",
                 "theotokos(mary)", "!count(subjects,two)", "!count(subjects,three)",
                 "!count(natures,one)", "!count(natures,three)"}
        late = {WILLS, "count(operations,two)", "concord", "!opposition",
                "!count(naturalwills,one)", "!count(naturalwills,three)",
                "!count(operations,one)", "!count(operations,three)"}
        self.assertEqual(theory.closure(self.units[EARLY]), early)
        self.assertEqual(theory.closure(self.units[LATE]), late)
        self.assertEqual(theory.closure(GRANTS["681"]), early | late)
        requirements = theory.supports(GRANTS["681"]).requirements
        merged = {(q, s) for q, options in requirements.items() for s in options}
        separate = {(q, s) for grants in self.units.values()
                    for q, options in theory.supports(grants).requirements.items()
                    for s in options}
        self.assertEqual(merged, separate)
        self.assertEqual(set(requirements), early | late)
        for sign, options in requirements.items():
            with self.subTest(sign=sign):
                self.assertEqual(len(options), 1)
                support, = options
                self.assertEqual(len(support), 1)
                self.assertLessEqual(support, self.units[EARLY if sign in early else LATE])

    def test_one_citation_for_both_counts(self):
        partners = {"2014": passage("2014", CAIRO)}
        requests = [(SUBJECT, "2014"), (WILLS, "2014")]
        requirements = theory.supports(GRANTS["681"] | partners["2014"]).requirements
        split = agreement.passage_choices(self.units, partners, requirements, requests)
        self.assertEqual(split["eligible"], {(SUBJECT, "2014"): {EARLY},
                                             (WILLS, "2014"): {LATE}})
        self.assertFalse(split["missing"])
        self.assertFalse(split["fixed"])
        merged = agreement.passage_choices({"681": GRANTS["681"]}, partners,
                                           requirements, requests)
        self.assertEqual(merged["fixed"], {"681"})

    def test_which_earlier_count_governs_the_later_passage(self):
        study = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(study.is_file())
        section = study.read_text(encoding="utf-8").partition(
            "### How much of the *Exposition* must we cite?")[2].partition("\n## ")[0]
        partners = {"2014": passage("2014", CAIRO)}
        requests = [(SUBJECT, "2014"), (WILLS, "2014")]
        requirements = theory.supports(GRANTS["681"] | partners["2014"]).requirements
        others = {k: g for k, g in GRANTS.items() if k != "681"}
        for count, fixed, circuit, loops in (
            (SUBJECT, {LATE}, "absent", 0),
            ("count(natures,two)", set(), "nonzero", 1),
        ):
            with self.subTest(count=count):
                self.assertIn(count, self.units[EARLY])
                units = self.units | {LATE: self.units[LATE] | {count}}
                choices = agreement.passage_choices(units, partners, requirements, requests)
                self.assertEqual(choices["fixed"], fixed)
                # Keep Cairo whole for the circuit, including §§4–5.
                layer = skeleton(others | units)
                faces = frozenset().union(*(layer[q] for q in QUESTIONS))
                result = agreement.triangle_class(faces, ("451", "2014", LATE))
                rank = agreement.betti1(faces)
                self.assertEqual((result, rank), (circuit, loops))
                answer = "yes" if LATE in choices["fixed"] else "no"
                self.assertIn(f"| `{count}` | {answer} | {result} | {rank} |",
                              section.splitlines())

    def test_circuit_and_subject_control_in_study(self):
        study = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(study.is_file())
        lines = study.read_text(encoding="utf-8").splitlines()
        split = {k: g for k, g in GRANTS.items() if k != "681"} | self.units
        before, after = skeleton(split), skeleton(GRANTS)
        for grants, layer in ((split, before), (GRANTS, after)):
            verdicts = skeleton(grants, verdicts=True)
            for question in QUESTIONS + (SUBJECT,):
                self.assertEqual(layer[question], verdicts[question])
        # The two incomplete circuits lack different sides.
        for passage_key, partner, expected_questions in (
            (EARLY, "451", {"!count(natures,one)"}),
            (EARLY, "2014", set()),
            (LATE, "451", set()),
            (LATE, "2014", {WILLS}),
            ("451", "2014", {"!divided"}),
        ):
            edge = tuple(sorted((passage_key, partner)))
            self.assertEqual({q for q in QUESTIONS if edge in before[q]}, expected_questions)
        for label, questions, expected in (
            ("Three questions", QUESTIONS, ("absent", "absent", "nonzero", 0, 1)),
            ("Add one subject", QUESTIONS + (SUBJECT,), ("boundary", "absent", "boundary", 0, 0)),
        ):
            with self.subTest(selection=label):
                old = frozenset().union(*(before[q] for q in questions))
                new = frozenset().union(*(after[q] for q in questions))
                if SUBJECT in questions:
                    for layer, key in ((before, EARLY), (after, "681")):
                        self.assertIn(tuple(sorted(("451", "2014", key))), layer[SUBJECT])
                actual = (agreement.triangle_class(old, ("451", "2014", EARLY)),
                          agreement.triangle_class(old, ("451", "2014", LATE)),
                          agreement.triangle_class(new, ("451", "2014", "681")),
                          agreement.betti1(old), agreement.betti1(new))
                self.assertEqual(actual, expected)
                row = " | ".join(map(str, (label, *actual)))
                self.assertIn(f"| {row} |", lines)
