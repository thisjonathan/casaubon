"""Reachability graphs own their mutable edge tables."""

import unittest
from unittest.mock import patch

from casaubon import explore


class GraphIsolationTests(unittest.TestCase):
    def test_empty_reachability_graph_owns_edges(self):
        self.assertTrue(callable(getattr(explore, "graph", None)))
        edges = set()
        explore.graph(edges, reach=True).relations["E"].add(("a", "b"))
        self.assertEqual(edges, set())

    def test_named_reachability_edit_preserves_alignments(self):
        self.assertTrue(callable(getattr(explore, "graph", None)))
        fork = {("a", "b"), ("a", "c")}
        with patch.object(explore, "FORK", fork.copy()):
            direct = list(explore.alignments())
            reachable = list(explore.alignments(reach=True))
            self.assertEqual((len(direct), len(reachable)), (6, 6))

            model = explore.graph(explore.FORK, named=True, reach=True)
            model.relations["E"].remove(("a", "c"))
            self.assertEqual(explore.FORK, fork)
            self.assertEqual(list(explore.alignments()), direct)
            self.assertEqual(list(explore.alignments(reach=True)), reachable)
