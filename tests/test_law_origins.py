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
        for name in ("splitShape", "rebuild", "mixedLeft", "mixedRight",
                     "noSingleRow", "noJointRow"):
            self.assertRegex(source, rf"(?m)^{name} :")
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
        universe = set(pairs(principles, repeat=2))
        image = {tuple(zip(*term)) for term in sources(persons)}
        self.assertEqual(len(universe), 144)
        self.assertEqual(len(image), 90)
        self.assertEqual(image, {(x, y) for x, y in universe if len(x) == len(y)})
        self.assertEqual(both.relations["begets"], {((("a",), ("a",)), ("b", "b"))})
        for symbol, arity in (("isSingle", 1), ("isJoint", 2)):
            rows = both.relations[symbol]
            self.assertEqual(rows, {(*term, tuple(zip(*term)))
                                    for term in pairs(persons, repeat=arity)})
            self.assertNotIn(mixed, {row[-1] for row in rows})
