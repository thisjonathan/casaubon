"""Sort preservation on vertices discarded by a retraction."""

import unittest

from casaubon import witness
from casaubon.explore import Model


class RetractionContractTests(unittest.TestCase):
    def test_projection_checks_sort_of_discarded_vertex(self):
        source = Model((1, 2), {})
        retained = Model((1,), {})
        fold = {1: 1, 2: 1}
        sorts = ({1: "text", 2: "person"}, {1: "text"})

        # Inclusion and fixed points only see vertex 1.
        self.assertIsNone(witness.verify_retraction(source, retained, fold))
        with self.assertRaises(witness.WitnessError) as caught:
            witness.verify_retraction(source, retained, fold, sorts=sorts)
        error = caught.exception
        self.assertEqual((error.phase, error.code), ("projection", "sort"))
        self.assertEqual((error.vertex, error.image), (2, 1))
        self.assertEqual((error.expected, error.actual), ("person", "text"))
