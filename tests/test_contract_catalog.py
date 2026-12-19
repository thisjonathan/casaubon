"""Check the scope of direct grants in phrase mappings."""

import unittest

from casaubon import catalog


class CatalogContractTests(unittest.TestCase):
    def test_zero_context_keeps_all_grants_linked_to_the_excerpt(self):
        self.assertTrue(hasattr(catalog, "phrase_windows"))
        passages = [p for p in catalog.load() if p.id == "nicaea-latin"]
        hits = catalog.phrase_windows(
            passages, "non factum", context=0, with_mapping=True
        )["hits"]
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["context"], "non factum")
        # The same-essence clause falls outside the window but shares its excerpt.
        self.assertEqual(hits[0]["mapping"]["grants"], {
            "!created(word)": "Profession §1",
            "sameessence(word,father)": "Profession §1",
        })
