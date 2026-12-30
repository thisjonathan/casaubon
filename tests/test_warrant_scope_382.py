"""When does citing the whole letter of 382 fill a circuit?"""
import unittest

from casaubon import agreement, theory
from casaubon.registry import DOCS, ROOT


CONFESSION = "Letter to the western bishops, confession of the Trinity"
HUMANITY = "Letter, full humanity"
ESSENCE = "sameessence(word,father)"
UNITY = "count(essences,one)"
MIND = "mind(word)"
GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
REQUIREMENTS = theory.supports(frozenset().union(*GRANTS.values())).requirements


def passages(key):
    units = {}
    for sign, locator in DOCS[key].claims.items():
        units.setdefault(locator, set()).add(sign)
    return units


class LetterScope(unittest.TestCase):
    def setUp(self):
        self.letter = passages("382")
        self.assertEqual(set(self.letter), {CONFESSION, HUMANITY})
        self.partners = {k: v for k, v in GRANTS.items() if k != "382"}
        self.assertEqual(len(self.partners), 21)

    def test_disjoint_citations_for_chalcedon(self):
        self.assertEqual(GRANTS["382"] & GRANTS["451"], {ESSENCE, MIND})
        self.assertTrue({ESSENCE, MIND} <= passages("451")["Definition, final confession"])
        requests = {(ESSENCE, "451"): {CONFESSION}, (MIND, "451"): {HUMANITY}}
        self.assertEqual(
            agreement.passage_choices(self.letter, self.partners, REQUIREMENTS, requests),
            dict(eligible=requests, missing=set(), fixed=set()))
        whole = {"382": GRANTS["382"]}
        choices = agreement.passage_choices(whole, self.partners, REQUIREMENTS, requests)
        self.assertEqual(choices["fixed"], {"382"})

    def test_projection_preserves_every_individual_support(self):
        rows = agreement.passage_supports(self.letter, self.partners, REQUIREMENTS)
        self.assertEqual(rows["distributed"], {})
        self.assertEqual(len(rows["inherited"]), 10)
        for sign, leaves in rows["inherited"]:
            self.assertEqual(len(leaves), 1, sign)

        def routes(grants):
            # Project only after checking that the complete support fits.
            return {(sign, tuple(row["leaves"]),
                     frozenset("382" if k in self.letter else k for k in row["witnesses"]))
                    for sign, supports in REQUIREMENTS.items()
                    for row in agreement.complex_data(grants, supports)["routes"]}

        self.assertEqual(routes({**self.partners, **self.letter}), routes(GRANTS))

    def merger(self, partners, questions):
        supports = [s for q in questions for s in REQUIREMENTS[q]]
        before = {**partners, **self.letter}
        after = {**partners, "382": GRANTS["382"]}
        source = agreement.complex_data(before, supports)["facets"]
        target = agreement.complex_data(after, supports)["facets"]
        project = {k: "382" if k in self.letter else k for k in before}
        return source, target, project

    def test_filling_needs_the_count_and_mind_together_in_553(self):
        questions = (ESSENCE, UNITY, MIND)
        other = self.partners.copy()
        del other["553"]
        units = passages("553")
        self.assertEqual(len(units), 6)
        split = {**other, **units}
        source, target, _ = self.merger(split, questions)
        self.assertEqual((agreement.betti1(source), agreement.betti1(target)), (0, 0))
        self.assertIn(UNITY, units["Anathema 1"])
        self.assertIn(MIND, units["Anathemas 4–5"])

        # Keep the other four locators separate to isolate the decisive join.
        joined = split.copy()
        joined["pair"] = joined.pop("Anathema 1") | joined.pop("Anathemas 4–5")
        for partners, council in ((self.partners, "553"), (joined, "pair")):
            with self.subTest(council=council):
                source, target, project = self.merger(partners, questions)
                self.assertEqual((agreement.betti1(source), agreement.betti1(target)), (1, 0))
                rim = (CONFESSION, "451", council)
                self.assertEqual(agreement.triangle_class(source, rim), "nonzero")
                image = agreement.map_cycle(source, target, project, rim)
                self.assertEqual(image["status"], "boundary")
                self.assertEqual(image["filling"], [("382", "451", council)])

    def test_confession_suffices_for_the_stricter_spirit_trial(self):
        # Check the hypothetical premises without installing the rule.
        premises = {"coworship(spirit)", "!created(spirit)", UNITY}
        head = "sameessence(spirit,father)"
        for name, grants in self.letter.items():
            with self.subTest(passage=name):
                pool = theory.closure(GRANTS["381"] | grants)
                self.assertEqual(premises <= pool, name == CONFESSION)
                self.assertTrue({head, "!" + head}.isdisjoint(pool))

    def test_spirit_circuit_survives(self):
        questions = (ESSENCE, "!created(spirit)", "proceeds(spirit,father)")
        source, target, project = self.merger(self.partners, questions)
        rim = ("381", CONFESSION, "Quicumque")
        self.assertEqual(agreement.triangle_class(source, rim), "nonzero")
        image = agreement.map_cycle(source, target, project, rim)
        self.assertEqual(image["status"], "nonzero")
        self.assertEqual((agreement.betti1(source), agreement.betti1(target),
                          agreement.map_rank(source, target, project)), (1, 1, 1))

    def test_study_explains_the_two_citation_boundaries(self):
        study = ROOT / "docs/studies/03-constantinople.md"
        self.assertTrue(study.is_file())
        heading = "### Can one passage of 382 speak for the letter?"
        _, found, rest = study.read_text(encoding="utf-8").partition(heading)
        self.assertTrue(found, heading)
        section = " ".join(rest.partition("\n#")[0].split())
        for detail in (HUMANITY, "Definition, final confession", "382–451–553",
                       "Anathema 1", "Anathemas 4–5", "Quicumque",
                       "test_warrant_scope_382.py", "one continuous confession",
                       "transition between the two paragraphs"):
            self.assertIn(detail, section)
