"""Which article of 381 can an editor cite across comparisons?"""
import unittest

from casaubon import agreement, theory
from casaubon.corpus import DOCS


ESSENCE = ("sameessence(word,father)", "382")
PROCESSION = ("proceeds(spirit,father)", "Quicumque")
GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
REQUIREMENTS = theory.supports(frozenset().union(*GRANTS.values())).requirements


class PassageChoices(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(agreement, "passage_choices"))
        self.passages = {
            article: frozenset(q for q, anchor in DOCS["381"].claims.items()
                               if anchor == f"Exposition of the 150, {article}")
            for article in ("Son", "Spirit")
        }
        self.assertEqual(self.passages["Son"] | self.passages["Spirit"], GRANTS["381"])

    def test_empty_stream_does_not_supply_a_component(self):
        self.assertEqual(agreement.components([iter(())]), agreement.components([]))
        self.assertEqual(agreement.components([iter(()), iter(("381", "382"))]),
                         agreement.components([("381", "382")]))

    def test_individually_possible_but_no_fixed_article(self):
        expected = {ESSENCE: {"Son"}, PROCESSION: {"Spirit"}}
        for request, names in expected.items():
            single = agreement.passage_choices(self.passages, GRANTS, REQUIREMENTS, [request])
            self.assertEqual(single["fixed"], names)
        both = agreement.passage_choices(self.passages, GRANTS, REQUIREMENTS, iter(expected))
        self.assertEqual(both, dict(eligible=expected, missing=set(), fixed=set()))

    def test_shared_conclusions_through_joint_origin(self):
        sign, creed = PROCESSION
        trial = {**GRANTS, creed: frozenset({"!created(spirit)", "jointorigin(spirit,father,word)"})}
        for grants, keys in ((GRANTS, ("1439", "Augustine5")), (trial, (creed,))):
            requests = [(sign, key) for key in keys]
            grounds = agreement.passage_choices(self.passages, grants, REQUIREMENTS, requests)
            self.assertEqual(grounds, dict(eligible={r: set() for r in requests},
                                           missing=set(requests), fixed=set()))
            verdicts = agreement.passage_choices(self.passages, grants, REQUIREMENTS, requests,
                                                 verdicts=True)
            self.assertEqual(verdicts, dict(eligible={r: {"Spirit"} for r in requests},
                                            missing=set(), fixed={"Spirit"}))

    def test_whole_support_must_fit_one_passage(self):
        passages = {"first": {"a"}, "second": {"b"}, "third": {"c"}}
        partners = {"both": {"a", "b", "c"}, "pair": {"a", "b"}}
        requirements = {"q": ({"a", "b"}, {"c"})}
        requests = [("q", "both"), ("q", "pair")]
        result = agreement.passage_choices(passages, partners, requirements, requests)
        self.assertEqual(result["eligible"], {("q", "both"): {"third"}, ("q", "pair"): set()})
        self.assertEqual(result["missing"], {("q", "pair")})
        self.assertFalse(result["fixed"])

        passages["together"] = {"a", "b"}
        result = agreement.passage_choices(passages, partners, requirements, requests)
        self.assertEqual(result["eligible"][("q", "both")], {"third", "together"})
        self.assertEqual(result["fixed"], {"together"})

    def test_unconstrained_and_unsupported(self):
        free = agreement.passage_choices(self.passages, GRANTS, REQUIREMENTS, [])
        self.assertEqual(free["fixed"], {"Son", "Spirit"})
        request = (PROCESSION[0], "382")
        absent = agreement.passage_choices(self.passages, GRANTS, REQUIREMENTS, [request],
                                           verdicts=True)
        self.assertEqual(absent["missing"], {request})

    def test_joining_articles_with_whole_or_divided_letter(self):
        DENIAL = "!created(spirit)"
        SHORT = (ESSENCE[0], DENIAL, PROCESSION[0])
        DETOUR = ("god(word)", "mind(word)", DENIAL, PROCESSION[0])
        whole = {k: v for k, v in GRANTS.items() if k != "381"}
        divided = {k: v for k, v in whole.items() if k != "382"} | DOCS["382"].passage_grants()
        for others, questions, gain in ((whole, SHORT, 1), (divided, SHORT, 1),
                                        (whole, DETOUR, 1), (divided, DETOUR, 0)):
            split = agreement.dowker_comparison(others | self.passages, REQUIREMENTS, questions)
            joined = agreement.dowker_comparison(others | {"381": GRANTS["381"]},
                                                 REQUIREMENTS, questions)
            rim = [(q, (q,)) for q in questions]
            for layer in ("grounds", "verdicts"):
                with self.subTest(whole="382" in others, questions=questions, layer=layer):
                    before, after = split[layer], joined[layer]
                    self.assertEqual(agreement.betti1(before), 0)
                    self.assertEqual(agreement.betti1(after), gain)
                    old_edges = agreement.edges(before)
                    missing = [(a[0], b[0]) for a, b in zip(rim, rim[1:])
                               if tuple(sorted((a, b))) not in old_edges]
                    self.assertEqual(missing, [] if gain else [("mind(word)", DENIAL)])
                    closing_edge = tuple(sorted((rim[-1], rim[0])))
                    self.assertIn(closing_edge, agreement.edges(after) - old_edges)
                    self.assertEqual(agreement.cycle_filling(after, rim)["status"],
                                     "nonzero" if gain else "absent")
