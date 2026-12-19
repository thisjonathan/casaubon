"""Check that the atlas offers questions even when neither sign is derivable."""

import unittest
from itertools import product

from casaubon import atlas
from casaubon.corpus import SORTS


class AtlasContractTests(unittest.TestCase):
    def test_all_person_nature_pairs_are_selectable_for_suffering(self):
        self.assertTrue(hasattr(atlas, "build_data"))
        data = atlas.build_data()
        offered = {q["formula"] for q in data["questions"] if "formula" in q}
        expected = {
            f"suffered({person},{nature})"
            for person, nature in product(SORTS["Person"], SORTS["Nature"])
        }
        self.assertEqual(sorted(expected - offered), [])
        self.assertEqual(data["documents"]["431"]["statuses"]["suffered(father,human)"], "OPEN")
