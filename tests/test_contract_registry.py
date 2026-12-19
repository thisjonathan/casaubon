"""An explicit empty case selection must stay empty."""
import unittest

from casaubon import registry


class RegistryContractTests(unittest.TestCase):
    def test_empty_case_list_keeps_document_keys_without_references(self):
        self.assertTrue(hasattr(registry, "document_references"))
        refs = registry.document_references([])
        self.assertEqual(set(refs), set(registry.DOCS))
        self.assertEqual(sum(map(len, refs.values())), 0)
