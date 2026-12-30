"""Which agreements of a creed can be cited to one passage?"""
import unittest

from casaubon import agreement, catalog, theory
from casaubon.corpus import DOCS


GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
REQUIREMENTS = theory.supports(frozenset().union(*GRANTS.values())).requirements


def passages(key, *names):
    return {name: {q for q, anchor in DOCS[key].claims.items() if anchor == name}
            for name in names}


class PassageSupports(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(agreement, "passage_supports"))

    def report(self, key, units):
        partners = {k: g for k, g in GRANTS.items() if k != key}
        return agreement.passage_supports(units, partners, REQUIREMENTS)

    def test_profession_and_catalog(self):
        profession, closing = "Profession §1", "Closing anathemas §2"
        units = passages("325", profession, closing)
        self.assertEqual(units[profession] | units[closing], GRANTS["325"])
        full = self.report("325", units)
        self.assertEqual(full["distributed"], {})

        def agreements(report):
            return {(partner, claim, support): row["passages"]
                    for (claim, support), row in report["inherited"].items()
                    for partner in row["partners"]}

        shared = agreements(full)
        self.assertEqual(len(shared), 14)
        self.assertEqual(len({p for p, _, _ in shared}), 10)
        self.assertTrue(all(names == {profession} for names in shared.values()))
        begotten = "begotten(word,father)"
        self.assertNotIn(closing, shared["Arius", begotten, (begotten,)])
        denial = "!priorabsence(word)"
        self.assertEqual(full["inherited"][denial, (denial,)],
                         dict(passages={closing}, partners=set()))

        links = {p.id: set(p.grants) for p in catalog.load() if p.document == "325"}
        short = self.report("325", links)
        self.assertFalse(short["distributed"])
        retained = agreements(short)
        self.assertLess(retained.keys(), shared.keys())
        self.assertEqual(len(shared.keys() - retained.keys()), 9)
        self.assertEqual({p for p, _, _ in retained}, {"362", "381", "382", "451"})
        essence = "sameessence(word,father)"
        self.assertEqual(retained["381", essence, (essence,)], {"nicaea-son", "nicaea-latin"})

    def test_passion_needs_both_passages(self):
        units = passages("431", "Cyril II, union and birth", "Cyril II, suffering")
        report = self.report("431", units)
        route = ("suffered(word,human)", ("sameperson(child,word)", "suffered(child,human)"))
        self.assertEqual(report["distributed"], {route: dict(passages=set(), partners=set())})
        self.assertNotIn(route, report["inherited"])

    def test_one_claim_can_have_both_kinds_of_support(self):
        report = agreement.passage_supports(
            {"first": {"a", "c"}, "second": {"b"}}, {"pair": {"a", "b"}, "single": {"c"}},
            {"q": ({"a", "b"}, {"c"})})
        self.assertEqual(report["inherited"], {
            ("q", ("c",)): dict(passages={"first"}, partners={"single"})})
        self.assertEqual(report["distributed"], {
            ("q", ("a", "b")): dict(passages=set(), partners={"pair"})})
