"""Compare the component certificate with the inclusion on document faces."""
import inspect
import unittest

from casaubon import agreement, theory
from tests.test_agreement_topology import GRANTS, M, P, close, image_rank, measure, skeleton

QUESTIONS = (P, M, "born(child,mary,human)")


class ComponentMap(unittest.TestCase):
    def setUp(self):
        self.component_map = getattr(agreement, "component_map", None)
        self.assertTrue(callable(self.component_map), "agreement.component_map is required")

    def check_boundaries(self, grants, questions, expected):
        # Close intersections independently of the minimal support families.
        grounds, verdicts = (frozenset().union(*(layer[q] for q in questions))
                             for layer in (skeleton(grants), skeleton(grants, True)))
        self.assertEqual((measure(grounds)[0], measure(verdicts)[0],
                          image_rank(grounds, verdicts)), expected)
        return grounds, verdicts

    def extended_map(self, *families):
        self.assertIn("allow_internal", inspect.signature(self.component_map).parameters)
        return self.component_map(*map(iter, families), allow_internal=True)

    def check_map(self, grants, questions, expected):
        supports = theory.supports(frozenset.union(*grants.values())).requirements
        families = [agreement.maximal(
            [key for key, facts in grants.items() if support <= facts]
            for support in supports[q]) for q in questions]
        result = self.component_map(*map(iter, families))
        self.assertEqual(self.extended_map(*families), dict(result, internal=0))
        self.assertEqual((result["source"], result["target"], result["rank"]), expected)
        source, target, rank = expected
        self.assertEqual((result["kernel"], result["cokernel"]), (source - rank, target - rank))
        grounds = agreement.maximal(f for family in families for f in family)
        verdicts = agreement.maximal([k for k, g in grants.items() if q in close(g)]
                                     for q in questions)
        self.assertEqual((agreement.betti1(grounds), agreement.betti1(verdicts),
                          agreement.inclusion(grounds, verdicts)["rank"]), expected)
        return result

    def test_replacement_and_direct_suffering(self):
        questions = QUESTIONS
        result = self.check_map(GRANTS, questions, (1, 1, 0))
        self.check_boundaries(GRANTS, questions, (1, 1, 0))
        self.assertEqual(result["components"], [["431"], ["553", "Cyril12", "Gregory101", "Leo28"]])
        self.assertEqual(result["contacts"], [
            dict(vertices=["431"], component=0, side="Z"),
            dict(vertices=["553"], component=1, side="Y"),
            dict(vertices=["Gregory101"], component=1, side="Y")])
        trial = {**GRANTS, "431": GRANTS["431"] | {P}}
        self.assertNotIn(P, GRANTS["431"])
        self.assertEqual(close(trial["431"]), close(GRANTS["431"]))
        changed = self.check_map(trial, questions, (2, 1, 1))
        self.check_boundaries(trial, questions, (2, 1, 1))
        self.assertEqual([c["component"] for c in changed["contacts"]], [0, 0, 0])
        self.assertIn("by_component", result)
        self.assertEqual(result["by_component"], [
            dict(Y=[], Z=[["431"]]), dict(Y=[["553"], ["Gregory101"]], Z=[])])
        self.assertIn("by_component", changed)
        self.assertEqual(changed["by_component"], [
            dict(Y=[["553"], ["Gregory101"]], Z=[["431"]])])

    def test_five_witnesses_and_deletions(self):
        five = {k: GRANTS[k] for k in ("431", "451", "553", "Cyril12", "Gregory101")}
        full = self.check_map(five, QUESTIONS, (1, 1, 0))
        self.assertEqual(full["components"], [["431"], ["553", "Cyril12", "Gregory101"]])
        _, verdicts = self.check_boundaries(five, QUESTIONS, (1, 1, 0))
        # The boundaries of these faces sum to the difference of the two rims.
        for key in ("431", "451"):
            self.assertIn((key, "553", "Gregory101"), verdicts)
        for key in ("553", "Gregory101"):
            self.assertEqual(agreement.triangle_class(verdicts, ("431", "451", key)), "nonzero")
        for key in five:
            with self.subTest(removed=key):
                four = {k: g for k, g in five.items() if k != key}
                hollow = key not in ("431", "451")
                expected = (0, 1, 0) if hollow else (1, 0, 0)
                g, v = self.check_boundaries(four, QUESTIONS, expected)
                if hollow:
                    self.check_map(four, QUESTIONS, expected)
                if key == "553":
                    loop = ("431", "451", "Gregory101")
                    self.assertEqual([agreement.triangle_class(k, loop) for k in (g, v)],
                                     ["absent", "nonzero"])
                    self.assertNotIn(("431", "Gregory101"), g)
                    self.assertIn(("431", "Gregory101"), v)

    def test_internal_cycles_with_identical_contacts(self):
        y, z = ["abce"], ["de"]
        results = []
        for x, internal in [(["ab", "bc", "ac", "cd"], 0),
                            (["ab", "bc", "cd", "ad"], 1)]:
            with self.assertRaisesRegex(ValueError, "vanishing first homology"):
                self.component_map(x, y, z)
            self.assertEqual(agreement.betti1(agreement.maximal(x)), 1)
            result = self.extended_map(x, y, z)
            results.append(result)
            self.assertEqual(result["internal"], internal)
            self.assertEqual(result["by_component"], [dict(Y=[list("abc")], Z=[["d"]])])
            dimensions = tuple(result[k] for k in ("source", "target", "rank", "kernel", "cokernel"))
            self.assertEqual(dimensions, (1 + internal, 1, 1, internal, 0))
            grounds, verdicts = map(agreement.maximal, (x + y + z, ["abcd"] + y + z))
            full = agreement.inclusion(grounds, verdicts)
            target = agreement.betti1(verdicts)
            self.assertEqual(dimensions, (agreement.betti1(grounds), target, full["rank"],
                                          len(full["kernel"]), target - full["rank"]))
        self.assertEqual(results[0]["contacts"], results[1]["contacts"])

    def test_intersection_cycle_already_bounds_in_x(self):
        # The cone from d fills abc in X. The separate loop dfg survives adjoining Y and Z.
        x = ["abd", "bcd", "acd", "df", "fg", "gd"]
        y, z = ["abce"], ["de"]
        result = self.extended_map(x, y, z)
        self.assertEqual((result["internal"], result["source"], result["rank"],
                          result["kernel"]), (1, 2, 1, 1))
        full = agreement.inclusion(x + y + z, ["abcdfg"] + y + z)
        self.assertEqual((full["rank"], len(full["kernel"])), (1, 1))

    def test_two_mixed_components_share_one_image(self):
        result = self.component_map(["ab", "cd", "e"], ["acf"], ["bdf"])
        self.assertIn("by_component", result)
        self.assertEqual(result["by_component"], [
            dict(Y=[["a"]], Z=[["b"]]), dict(Y=[["c"]], Z=[["d"]]), dict(Y=[], Z=[])])
        self.assertEqual((result["kernel"], result["rank"], result["cokernel"]), (1, 1, 0))
        self.assertEqual(agreement.inclusion(["ab", "cd", "e", "acf", "bdf"],
                                             ["abcde", "acf", "bdf"])["rank"], 1)

    def test_survival(self):
        self.check_map(GRANTS, ("proceeds(spirit,father)", "sameessence(word,father)",
                                "!created(spirit)"), (1, 1, 1))

    def test_contacts_count_components_not_vertices(self):
        result = self.component_map(["abc"], ["abd"], ["cd"])
        self.assertEqual(result["contacts"], [dict(vertices=["a", "b"], component=0, side="Y"),
                                              dict(vertices=["c"], component=0, side="Z")])
        self.assertEqual(result["source"], 1)
        self.assertIn("by_component", result)
        self.assertEqual(result["by_component"], [dict(Y=[["a", "b"]], Z=[["c"]])])

    def test_hypotheses(self):
        for families in ((["ab"], ["bc"], ["ca", "b"]),  # Z is not a simplex
                         (["ab"], ["bc", "a"], ["ca"]),
                         (["ab", "bc", "ca"], ["ad"], ["bd"]),  # H₁(X)
                         (["ab"], ["bc"], ["acb"]),  # triple contact
                         (["ab"], ["bc"], ["ad"]),  # disjoint Y and Z
                         (["a"], ["bc"], ["ac"]),
                         (["a"], ["ac"], ["bc"])):
            with self.subTest(families=families), self.assertRaises(ValueError):
                self.component_map(*families)
