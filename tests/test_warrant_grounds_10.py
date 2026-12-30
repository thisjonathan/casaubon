"""Compare paths through withdrawal and enlargement at Constantinople II."""
from itertools import combinations, product
import unittest

from casaubon import agreement, theory
from tests.test_agreement_topology import GRANTS, M, P, T, close, measure, skeleton


def square(grants):
    council = grants["553"]
    for record in (council, council - {T}, council | {P}, (council - {T}) | {P}):
        faces = skeleton(grants | {"553": record})
        yield faces[P] | faces[T]


def fillings(faces):
    """Exhaust all subsets of the triangles in this four-vertex skeleton."""
    chains = {frozenset()}
    for face in faces:
        if len(face) == 3:
            boundary = frozenset(combinations(face, 2))
            chains |= {chain ^ boundary for chain in chains}
    return chains


class EndpointRelations(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(agreement, "endpoint_relations", None)),
                        "Missing agreement.endpoint_relations")

    def check_contributions(self, a, lower, b, upper, middle, below, above):
        compare = getattr(agreement, "endpoint_contributions", None)
        self.assertTrue(callable(compare), "Missing agreement.endpoint_contributions")
        original = agreement.endpoint_relations(a, lower, b, upper)
        result = compare(*(map(iter, family) for family in (a, lower, b, upper)))
        self.assertEqual(result, dict(original, intermediate=middle, below=below, above=above))
        self.assertGreaterEqual(result["below"], 0)
        self.assertGreaterEqual(result["above"], 0)
        self.assertEqual(result["below"] + result["above"], original["difference"])

    def test_triangle_contributions(self):
        rim = ["ab", "bc", "ac"]
        self.check_contributions(rim, [], rim, rim, 1, 1, 0)
        self.check_contributions(rim, rim, rim, ["abc"], 1, 0, 1)
        self.check_contributions(rim, [], rim, ["abc"], 1, 1, 1)

    def test_shared_edges_inside_distinct_facets(self):
        # Each triangle adds a separate tip to one edge of the shared rim.
        a, b = ["abd", "bce", "acf"], ["abg", "bch", "aci"]
        self.check_contributions(a, [], b, a + b, 1, 1, 0)

    def check_labels(self, left, right, questions, expected, fixed, supports, claims):
        compare = getattr(agreement, "labelled_contributions", None)
        self.assertTrue(callable(compare), "Missing agreement.labelled_contributions")
        vocabulary = frozenset().union(*left.values(), *right.values())
        requirements = theory.supports(vocabulary).requirements
        result = compare(left, right, requirements, iter(questions))
        self.assertEqual(result, dict(expected, fixed_claim=fixed,
                                      support_change=supports, claim_change=claims))
        self.assertEqual(supports + claims, result["below"])

    def test_553_labels(self):
        left = {k: GRANTS[k] for k in ("Gregory101", "Cyril12", "553", "1994")}
        for event in (True, False):
            if not event:
                left["Gregory101"] -= {P}
            right = left | {"553": (left["553"] - {T}) | {P}}
            a, lower, upper, b = square(left)
            expected = agreement.endpoint_contributions(a, lower, b, upper)
            self.check_labels(left, right, (P, T), expected, int(event), 0, int(event))

    def check_upper(self, left, right, questions, expected, gains):
        compare = getattr(agreement, "upper_contributions", None)
        self.assertTrue(callable(compare), "Missing agreement.upper_contributions")
        vocabulary = frozenset().union(*left.values(), *right.values())
        requirements = theory.supports(vocabulary).requirements
        result = compare(left, right, requirements, iter(questions))
        self.assertEqual((result["supplier_gain"], result["premise_gain"]), gains)
        self.assertEqual(sum(gains), result["above"])
        self.assertEqual(result, dict(expected, combined_suppliers=expected["intermediate"] + gains[0],
                                      supplier_gain=gains[0], premise_gain=gains[1]))

    def test_upper_title_support(self):
        divine = {"god(word)"}
        title = {"born(child,mary,human)", "sameperson(child,word)"} | divine
        sides = ["ac", "bc"]
        expected = agreement.endpoint_contributions(sides + ["ab"], sides, sides, ["abc"])
        self.assertEqual((expected["above"], expected["below"]), (1, 0))
        # Even a direct title at c cannot complete the other witnesses' argument.
        for extra, direct, gains in ((set(), set(), (1, 0)), (divine, set(), (0, 1)),
                                     (divine, {T}, (0, 1))):
            with self.subTest(left_at_c=extra, direct=direct):
                left = {"a": title | {P}, "b": title | {M}, "c": {P, M} | extra}
                right = {"a": {P}, "b": {M}, "c": {P, M} | (title - extra) | direct}
                self.check_upper(left, right, (P, M, T), expected, gains)

    def test_553_upper_contributions(self):
        left = {k: GRANTS[k] for k in ("Gregory101", "Cyril12", "553", "1994")}
        right = left | {"553": (left["553"] - {T}) | {P}}
        a, lower, upper, b = square(left)
        expected = agreement.endpoint_contributions(a, lower, b, upper)
        self.check_upper(left, right, (P, T), expected, (0, 0))

    def test_same_claim_different_supports(self):
        cross, mind = "crucified(word,human)", "mind(word)"
        left = {"a": {T, P}, "b": {T, mind}, "c": {mind, P}}
        right = {"a": {T, cross}, "b": {T, mind}, "c": {mind, cross}}
        sides = ["ab", "bc"]
        rim = sides + ["ac"]
        expected = agreement.endpoint_contributions(rim, sides, rim, rim)
        self.check_labels(left, right, (T, mind, P), expected, 1, 1, 0)
        # Keep the new route and restore the old one at both suppliers.
        for key in ("a", "c"):
            right[key].add(P)
        unchanged = agreement.endpoint_contributions(rim, rim, rim, rim)
        self.check_labels(left, right, (T, mind, P), unchanged, 1, 0, 0)

    def test_opposite_signs_change_claim(self):
        mind = "mind(word)"
        left = {"a": {T, mind}, "b": {T, P}, "c": {P, mind}}
        right = {"a": {T, "!" + mind}, "b": {T, P}, "c": {P, "!" + mind}}
        rim = ["ab", "bc", "ac"]
        expected = agreement.endpoint_contributions(rim, rim[:2], rim, rim)
        self.check_labels(left, right, (T, P, mind, "!" + mind), expected, 0, 0, 1)

    def test_two_edits_at_553(self):
        keys = ("Gregory101", "Cyril12", "553", "1994")
        grants = {key: GRANTS[key] for key in keys}
        council = grants["553"]
        self.assertIn(T, council)
        self.assertNotIn(P, council)
        self.assertEqual((council - {T}) | {P}, (council | {P}) - {T})
        for record in (council - {T}, council | {P}, (council - {T}) | {P}):
            self.assertEqual(close(record), close(council))

        a, lower, upper, b = square(grants)
        self.assertEqual([measure(f) for f in (a, lower, upper, b)],
                         [(1, "nonzero"), (1, "absent"), (0, "boundary"), (1, "boundary")])
        # The lower graph is exactly a square. Its only cycles are 0 and the rim.
        rim = frozenset(tuple(sorted((keys[i - 1], v))) for i, v in enumerate(keys))
        self.assertEqual({f for f in lower if len(f) == 2}, rim)
        arrows = ((lower, a), (lower, b), (a, upper), (b, upper))
        self.assertEqual([agreement.inclusion(x, y)["rank"] for x, y in arrows],
                         [1, 1, 0, 0])
        # Title and Passion meet on the diagonal from Gregory to the council.
        title = ("1994", "553", "Gregory101")
        passion = ("553", "Cyril12", "Gregory101")
        self.assertEqual(set(combinations(title, 2)) ^ set(combinations(passion, 2)), rim)
        self.assertCountEqual(agreement.cycle_filling(upper, keys)["filling"], [title, passion])
        left, right, top = map(fillings, (a, b, upper))
        self.assertNotIn(rim, left | right)
        cycles = (frozenset(), rim)
        pairs = list(product(range(2), repeat=2))
        common, equal = [], []
        for i, j in pairs:
            x, y = cycles[i], cycles[j]
            if any(x ^ z in left and y ^ z in right for z in cycles):
                common.append((i, j))
            if x ^ y in top:
                equal.append((i, j))
        self.assertEqual(common, [(0, 0), (1, 1)])
        self.assertEqual(equal, pairs)
        self.assertEqual(agreement.endpoint_relations(a, lower, b, upper),
                         dict(common_preimage=1, equal_image=2, difference=1))
        self.assertEqual(upper, a | b)
        self.assertEqual((a & b) - lower, {("553", "Gregory101")})
        self.assertEqual(agreement.endpoint_relations(a, a & b, b, upper),
                         dict(common_preimage=2, equal_image=2, difference=0))
        self.check_contributions(a, lower, b, upper, 2, 1, 0)

        self.assertIn("!suffered(word,divine)", grants["Gregory101"])
        grants["Gregory101"] -= {P}
        self.assertEqual(close(GRANTS["Gregory101"]) - close(grants["Gregory101"]), {P})
        a, lower, upper, b = square(grants)
        self.assertEqual([measure(f)[0] for f in (a, lower, upper, b)], [0] * 4)
        self.assertEqual(agreement.endpoint_relations(a, lower, b, upper),
                         dict(common_preimage=0, equal_image=0, difference=0))
        self.check_contributions(a, lower, b, upper, 0, 0, 0)

    def test_joint_maps(self):
        first, second = ["ab", "bc", "ac"], ["de", "ef", "df"]
        lower = first + second
        self.assertEqual(agreement.endpoint_relations(lower, lower, lower, lower),
                         dict(common_preimage=2, equal_image=2, difference=0))
        # Both lower arrows have rank one. Do they kill the same class?
        a, upper = ["abc"] + second, ["abc", "def"]
        for b, dimension in ((a, 1), (first + ["def"], 2)):
            arrows = ((lower, a), (lower, b), (a, upper), (b, upper))
            self.assertEqual([agreement.inclusion(*arrow)["rank"] for arrow in arrows],
                             [1, 1, 0, 0])
            self.assertEqual(agreement.endpoint_relations(a, lower, b, upper),
                             dict(common_preimage=dimension, equal_image=2,
                                  difference=2 - dimension))
        # Both upper arrows have rank one. Do their images coincide?
        for b, dimension in ((first, 1), (second, 0)):
            self.assertEqual(agreement.endpoint_relations(first, [], b, lower),
                             dict(common_preimage=0, equal_image=dimension,
                                  difference=dimension))

    def test_validate_each_inclusion(self):
        # Even a missing tetrahedron with its entire boundary present is invalid.
        full, shell = ["abcd"], list(combinations("abcd", 3))
        for args in ((shell, full, full, full), (full, full, shell, full),
                     (full, shell, shell, shell), (shell, shell, full, shell)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                agreement.endpoint_relations(*args)
