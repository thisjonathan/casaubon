"""Hold the text fixed when asking who must accept an inference."""
from itertools import combinations
import unittest

from casaubon import standpoints
from casaubon.corpus import DOCS, RULES
from casaubon.standpoints import Reader, compare


F = "proceeds(spirit,father)"
J = "jointorigin(spirit,father,word)"
N = "count(principles,one)"
R = "jointfather"
NONE = frozenset()
NEED = frozenset({R})


class PublicProof(unittest.TestCase):
    def test_concession_and_registered_control(self):
        john = Reader(DOCS["John1526"].claims, RULES)
        augustine = Reader(DOCS["Augustine5"].claims, RULES)
        self.assertEqual((john.grants, augustine.grants), ({F}, {J, N}))
        self.assertEqual(compare(john, augustine, F), dict(
            editor="open", left="supported", right="supported", shared="open"))
        self.assertTrue(hasattr(standpoints, "rule_repairs"))
        repair = standpoints.rule_repairs
        self.assertEqual(repair(john, augustine, F), set())

        left = Reader({F, J}, NONE)
        for right in (Reader({J, N}, NEED), Reader({J}, NEED)):
            self.assertEqual(compare(left, right, F), dict(
                editor="supported", left="supported", right="supported", shared="open"))
            self.assertEqual(repair(left, right, F), {(NEED, NONE)})
            self.assertEqual(repair(right, left, F), {(NONE, NEED)})
            changed = Reader(left.grants, NEED)
            self.assertEqual(changed.closure(), left.closure())
            self.assertEqual(compare(changed, right, F)["shared"], "supported")
            self.assertEqual(repair(changed, right, F), {(NONE, NONE)})
            self.assertEqual(repair(left, right, "!" + F), set())
        self.assertEqual(repair(Reader({F}, NONE), Reader({J}, NEED), F), set())
        self.assertNotIn(F, Reader({N}, RULES).closure())

    def test_minimum_and_single_acceptances_by_forward_closure(self):
        # Four labelled inputs. Deleting the concession alone preserves
        # private agreement but makes repair by permissions impossible.
        inputs = ("John direct", "John concession", "Augustine joint", "Augustine rule")
        successes = []
        for size in range(5):
            for kept in combinations(inputs, size):
                grants = {F} if "John direct" in kept else set()
                if "John concession" in kept:
                    grants.add(J)
                left = Reader(grants, NONE)
                right = Reader({J} if "Augustine joint" in kept else set(),
                               NEED if "Augustine rule" in kept else NONE)
                if F not in left.closure() & right.closure() or F in left.common(right).closure():
                    continue
                for side, reader, other in (("left", left, right), ("right", right, left)):
                    for name in RULES.keys() - reader.accepts:
                        changed = Reader(reader.grants, reader.accepts | {name})
                        if F in changed.common(other).closure():
                            successes.append((kept, side, name))
        self.assertEqual(successes, [(inputs, "left", R)])

    def test_equal_grants_leave_two_alternatives(self):
        self.assertTrue(hasattr(standpoints, "rule_repairs"))
        grants = {"sameperson(child,word)", "suffered(child,human)", "crucified(word,human)"}
        left, right = Reader(grants, {"passion"}), Reader(grants, {"cross"})
        self.assertEqual(standpoints.rule_repairs(left, right, "suffered(word,human)"), {
            (frozenset({"cross"}), NONE), (NONE, frozenset({"passion"}))})

    def test_minimize_after_fixing_shared_grants(self):
        self.assertTrue(hasattr(standpoints, "rule_repairs"))
        repair = standpoints.rule_repairs
        # Both birth routes need title. Direct birth makes a request
        # for birth in addition to title redundant on these fixed grants.
        grants = {"god(word)", "born(word,mary,human)", "born(child,mary,human)",
                  "sameperson(child,word)"}
        reader = Reader(grants, NONE)
        title = frozenset({"title"})
        self.assertEqual(repair(reader, reader, "theotokos(mary)"), {(title, title)})
        grants.remove("born(word,mary,human)")
        self.assertEqual(repair(Reader(grants, {"birth"}), Reader(grants, title),
                                "theotokos(mary)"), {(title, frozenset({"birth"}))})
