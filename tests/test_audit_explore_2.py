"""Cardinality bounds by complete retractions, independent of core search."""

import unittest

from casaubon import explore
from casaubon.witness import verify_retraction


class RetractionBoundTests(unittest.TestCase):
    def test_named_fork_chain(self):
        self.assertTrue(callable(getattr(explore, "find_retraction", None)))
        model = explore.product(explore.graph(explore.FORK, named=True),
                                explore.graph(explore.CHAIN, named=True))
        for limit, status in ((728, "truncated"), (729, "exhausted")):
            result = explore.find_retraction(model, 3, limit=limit)
            self.assertEqual((result.status, result.steps, result.witness),
                             (status, limit, None))

        result = explore.find_retraction(model, 4, limit=729 + 6 * 4**5)
        self.assertEqual(result.status, "found")
        self.assertGreater(result.steps, 729)
        a, b, c = (model.names[key] for key in "abc")
        w = ("a", "b")
        retained = explore.Model((a, w, b, c), {"E": {(a, b), (w, c)}}, model.names)
        self.assertEqual(set(result.witness.values()), set(retained.vertices))
        verify_retraction(model, retained, result.witness)
        self.assertEqual(explore.find_retraction(model, 4, limit=result.steps), result)
        self.assertEqual(explore.find_retraction(model, 4, limit=result.steps - 1).status,
                         "truncated")

    def test_last_constant_map(self):
        self.assertTrue(callable(getattr(explore, "find_retraction", None)))
        edge = explore.Model((0, 1), {"E": {(0, 1)}})
        loop = explore.Model((0, 1), {"E": {(0, 1), (1, 1)}})
        for model in (edge, loop):
            short = explore.find_retraction(model, 1, limit=1)
            self.assertEqual((short.status, short.steps, short.witness),
                             ("truncated", 1, None))
        no = explore.find_retraction(edge, 1, limit=2)
        self.assertEqual((no.status, no.steps, no.witness), ("exhausted", 2, None))
        yes = explore.find_retraction(loop, 1, limit=2)
        self.assertEqual((yes.status, yes.steps, yes.witness), ("found", 2, {0: 1, 1: 1}))
        identity = explore.find_retraction(edge, 5, limit=3)
        self.assertEqual((identity.status, identity.steps, identity.witness),
                         ("found", 3, {0: 0, 1: 1}))

    def test_empty_and_aliased_names(self):
        self.assertTrue(callable(getattr(explore, "find_retraction", None)))
        empty = explore.Model((), {"Ready": {()}})
        self.assertEqual(explore.find_retraction(empty, 0, limit=0).status, "truncated")
        done = explore.find_retraction(empty, 0, limit=1)
        self.assertEqual((done.status, done.steps, done.witness), ("found", 1, {}))
        aliases = explore.Model((0, 1), {}, {"a": 1, "b": 1})
        for model in (aliases, explore.Model((0,), {})):
            result = explore.find_retraction(model, 0, limit=0)
            self.assertEqual((result.status, result.steps, result.witness),
                             ("exhausted", 0, None))
        fixed = explore.find_retraction(aliases, 1, limit=1)
        self.assertEqual((fixed.status, fixed.steps, fixed.witness),
                         ("found", 1, {0: 1, 1: 1}))

    def test_invalid_bounds(self):
        self.assertTrue(callable(getattr(explore, "find_retraction", None)))
        model = explore.Model((), {})
        for bad in (-1, True, False, 1.0, "1", None):
            with self.assertRaises(ValueError):
                explore.find_retraction(model, bad)
            with self.assertRaises(ValueError):
                explore.find_retraction(model, 0, limit=bad)
