"""Bounded enumeration of total maps between finite sorted models."""

import unittest

from casaubon import explore
from casaubon.witness import verify_homomorphism


class HomomorphismTests(unittest.TestCase):
    def check_maps(self, source, target, images, steps, truncated=False, **options):
        result = explore.enumerate_homomorphisms(source, target, **options)
        self.assertEqual((result.steps, result.truncated), (steps, truncated))
        for mapping in result.maps:
            self.assertEqual(tuple(mapping), source.vertices)
            verify_homomorphism(source, target, mapping, sorts=options.get("sorts"))
        self.assertEqual([tuple(f.values()) for f in result.maps], images)

    def test_aliases_and_isolated_vertices(self):
        self.assertTrue(callable(getattr(explore, "enumerate_homomorphisms", None)))
        names = {"a": 0, "b": 0}
        source = explore.Model((0, 1, 3), {"E": set()}, names, {"E": 2})
        small = explore.Model((0, 3), {"E": set()}, names)
        kinds = {0: "A", 1: "A", 3: "B"}
        self.check_maps(source, source, [(0, 0, 3), (0, 1, 3)], 4, sorts=(kinds, kinds))
        self.check_maps(source, small, [(0, 0, 3)], 1, sorts=(kinds, {0: "A", 3: "B"}))
        left = explore.Model(source.vertices, {"E": set()}, names | {"c": 0})
        right = explore.Model(source.vertices, {"E": set()}, names | {"c": 1})
        self.check_maps(left, right, [], 4, sorts=(kinds, kinds))

    def test_last_candidate_merges_edge_endpoints(self):
        self.assertTrue(callable(getattr(explore, "enumerate_homomorphisms", None)))
        names = {"a": 3, "b": 3}
        edge = explore.Model((0, 1, 3), {"E": {(0, 1)}}, names)
        loop = explore.Model((0, 1, 3), {"E": {(1, 1)}}, names)
        kinds = {0: "A", 1: "A", 3: "B"}
        for limit in (0, 3):
            self.check_maps(edge, loop, [], limit, True, sorts=(kinds, kinds), limit=limit)
        self.check_maps(edge, loop, [(1, 1, 3)], 4, sorts=(kinds, kinds), limit=4)

    def test_order_and_limits(self):
        self.assertTrue(callable(getattr(explore, "enumerate_homomorphisms", None)))
        source = explore.Model((2, 0), {})
        target = explore.Model(("z", "a"), {})
        images = [("z", "z"), ("z", "a"), ("a", "z"), ("a", "a")]
        self.check_maps(source, target, images[:3], 3, True, limit=3)
        self.check_maps(source, target, images, 4, limit=4)
        for limit in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                explore.enumerate_homomorphisms(source, target, limit=limit)

    def test_empty_domains_and_arities(self):
        self.assertTrue(callable(getattr(explore, "enumerate_homomorphisms", None)))
        empty = explore.Model((), {"R": set()})
        ready = explore.Model((), {"R": {()}})
        unary = explore.Model((0,), {"R": set()}, arities={"R": 1})
        self.check_maps(unary, empty, [], 0, limit=0)
        self.check_maps(empty, ready, [()], 1)
        self.check_maps(ready, empty, [], 1)
        with self.assertRaisesRegex(ValueError, "different arities"):
            explore.enumerate_homomorphisms(unary, ready, limit=0)
