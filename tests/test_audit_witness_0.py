"""Retraction checks identity inclusion before fixed points."""

import unittest

from casaubon import witness
from casaubon.explore import Model


class RetractionSortTests(unittest.TestCase):
    def test_inclusion_sort_precedes_fixed_point_failure(self):
        source = Model((0, 1), {})
        retained = Model((0, 1), {})
        kinds = {0: "P", 1: "T"}
        opposite = (kinds, {0: "T", 1: "P"})
        swap = {0: 1, 1: 0}

        self.assertIsNone(witness.verify_homomorphism(source, retained, swap, sorts=opposite))
        with self.assertRaises(witness.WitnessError) as caught:
            witness.verify_retraction(source, retained, swap, sorts=opposite)
        error = caught.exception
        self.assertEqual(
            (error.phase, error.code, error.vertex, error.image, error.expected, error.actual),
            ("inclusion", "sort", 0, 0, "T", "P"),
        )

        identity = {0: 0, 1: 1}
        equal = (kinds, kinds.copy())
        self.assertIsNone(witness.verify_homomorphism(source, retained, identity, sorts=equal))
        self.assertIsNone(witness.verify_retraction(source, retained, identity, sorts=equal))
