import unittest
from unittest.mock import patch

from casaubon import terms
from casaubon.corpus import SORTS


class GroundAtomsContractTests(unittest.TestCase):
    def test_binding_cannot_restore_an_omitted_number(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        with patch.dict(SORTS, Number=("two",)):
            for number, expected in [("two", ["count(essences,two)"]), ("one", [])]:
                with self.subTest(number=number):
                    page = terms.GroundAtoms("count", bindings={1: "essences", 2: number}, limit=1)
                    self.assertEqual(list(map(str, page)), expected)
                    self.assertEqual((page.total, page.truncated), (len(expected), False))
