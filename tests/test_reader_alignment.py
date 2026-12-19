"""Check the proof coverage shipped to the comparison atlas."""
import unittest
from unittest.mock import patch

from casaubon import atlas, catalog
from tests.test_atlas import snapshot


class AtlasAlignmentTests(unittest.TestCase):
    def test_mixed_proof_and_shared_excerpt(self):
        page = atlas.render()
        doc = snapshot(page)["documents"]["451"]
        self.assertIn("coverage", doc)
        self.assertEqual(doc["proofs"]["united"]["premises"], ["union", "!fusion", "!divided"])
        self.assertEqual(doc["coverage"]["united"], {"covered": 2, "total": 3})
        self.assertEqual(doc["coverage"]["union"], {"covered": 0, "total": 1})
        for leaf in ("!fusion", "!divided"):
            self.assertEqual([p["id"] for p in doc["passages"][leaf]], ["chalcedon-natures"])
            self.assertEqual(doc["coverage"][leaf], {"covered": 1, "total": 1})
        self.assertIn("Show uncovered leaves only", page)
        self.assertIn('filter.type = "checkbox"', page)
        self.assertIn('filter.setAttribute("aria-label", title + " · " + context)', page)
        self.assertIn('summary.setAttribute("aria-label", title + " · " + context)', page)

    def test_two_witnesses_one_denial_and_absent_proof(self):
        docs = snapshot(atlas.render())["documents"]
        doc = docs["325"]
        self.assertIn("coverage", doc)
        self.assertEqual(doc["coverage"]["!created(word)"], {"covered": 1, "total": 1})
        self.assertEqual([p["id"] for p in doc["passages"]["!created(word)"]],
                         ["nicaea-son", "nicaea-latin"])
        self.assertNotIn("created(word)", doc["coverage"])
        self.assertEqual(docs["431"]["coverage"]["theotokos(mary)"], {"covered": 0, "total": 3})
        for key, doc in docs.items():
            self.assertEqual(doc["coverage"].keys(), doc["proofs"].keys(), key)
        with patch.object(catalog, "load", side_effect=FileNotFoundError("catalog.json")):
            with self.assertRaises(FileNotFoundError):
                atlas.render()
