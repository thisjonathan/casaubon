import unittest
from itertools import product as pairs
from pathlib import Path

from casaubon.explore import Model, product


def sources(people):
    return [(x,) for x in people] + list(pairs(people, repeat=2))


class OriginsTests(unittest.TestCase):
    def test_mixed_projection(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Origins.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        for name in ("splitShape", "rebuild", "splitInjective", "preimageTermUnique",
                     "mixedLeft", "mixedRight",
                     "noSingleRow", "noJointRow"):
            self.assertRegex(source, rf"(?m)^{name} :")
        signature = " ".join(source.split())
        self.assertIn("split s ≡ split t → s ≡ t", signature)
        self.assertIn("Preimage.term u ≡ Preimage.term v", signature)
        guide = root / "docs" / "laws" / "Origins.md"
        self.assertTrue(guide.is_file())

        people = "abc"
        principles = sources(people)

        def view(origin):
            # Strings and tuples distinguish the two sorts in each factor.
            return Model(tuple(people) + tuple(principles), {
                "isSingle": {(x, (x,)) for x in people},
                "isJoint": {(x, y, (x, y)) for x, y in pairs(people, repeat=2)},
                "begets": {(("a",), "b")},
                "proceedsTo": {(origin, "c")},
            }, {x: x for x in people})

        left, right = view(("a",)), view(("a", "b"))
        both = product(left, right)
        mixed = (("a",), ("a", "b"))
        self.assertEqual(both.relations["proceedsTo"], {(mixed, both.names["c"])})
        self.assertIn(("a", mixed[0]), left.relations["isSingle"])
        self.assertIn(("a", "b", mixed[1]), right.relations["isJoint"])

        # Restrict the one-sort product to pairs of like sorts.
        persons = list(pairs(people, repeat=2))
        preimages = {key: [] for key in pairs(principles, repeat=2)}
        for term in sources(persons):
            preimages[tuple(zip(*term))].append(term)
        self.assertEqual(len(preimages), 144)
        for (x, y), terms in preimages.items():
            # A singleton list checks multiplicity and both ordered slots.
            expected = [tuple(zip(x, y))] if len(x) == len(y) else []
            self.assertEqual(terms, expected, (x, y))
        self.assertEqual(sum(map(len, preimages.values())), 90)
        self.assertEqual(both.relations["begets"], {((("a",), ("a",)), ("b", "b"))})
        for symbol, arity in (("isSingle", 1), ("isJoint", 2)):
            rows = both.relations[symbol]
            self.assertEqual(rows, {(*term, tuple(zip(*term)))
                                    for term in pairs(persons, repeat=arity)})
            self.assertNotIn(mixed, {row[-1] for row in rows})
