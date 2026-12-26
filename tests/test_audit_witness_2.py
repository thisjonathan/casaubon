"""Sort declarations are checked before map assignments."""

import unittest

from casaubon import witness
from casaubon.explore import Model


class WitnessSortTests(unittest.TestCase):
    def test_unhashable_sort_label(self):
        for name in ("verify_homomorphism", "verify_retraction", "WitnessError"):
            self.assertTrue(hasattr(witness, name), name)

        class UnhashableLabel(str):
            __hash__ = None

        model = Model((0,), {})
        identity = {0: 0}
        ordinary = {0: "person"}
        invalid = {0: UnhashableLabel("person")}
        for verify, phase in ((witness.verify_homomorphism, "homomorphism"),
                              (witness.verify_retraction, "projection")):
            matching = (ordinary, ordinary.copy())
            self.assertIsNone(verify(model, model, identity, sorts=matching))
            with self.assertRaises(witness.WitnessError) as missing:
                verify(model, model, {}, sorts=matching)
            self.assertEqual((missing.exception.code, missing.exception.phase), ("missing", phase))

            for side, sorts in (("source", (invalid, ordinary)), ("target", (ordinary, invalid))):
                for mapping in (identity, {}):
                    with self.subTest(phase=phase, side=side, mapping=mapping):
                        with self.assertRaises((TypeError, witness.WitnessError)) as caught:
                            verify(model, model, mapping, sorts=sorts)
                        error = caught.exception
                        self.assertIsInstance(error, witness.WitnessError)
                        self.assertEqual((error.code, error.phase), ("sort_signature", phase))
