"""Check the proof coverage shipped to the comparison atlas."""
import unittest
from unittest.mock import patch

from casaubon import atlas, catalog
from tests.test_atlas import snapshot


class AtlasAlignmentTests(unittest.TestCase):
    def test_grant_list_links_to_transcriptions_and_signed_proof(self):
        page = atlas.render()
        # Scope the wiring checks to the list. Proofs already have disclosures.
        rows = page.partition("of Object.entries(doc.grants)) {")[2].partition(
            'select.addEventListener("change", update)')[0]
        with self.subTest(control="transcriptions"):
            self.assertIn("transcriptions(row, doc.passages[literal] || [], context)", rows)
        with self.subTest(control="question"):
            self.assertIn('add(row, "button", "Ask " + formula)', rows)
            self.assertIn('ask.setAttribute("aria-label"', rows)
            self.assertIn('ask.addEventListener("click"', rows)
            self.assertIn('const denied = literal.startsWith("!")', rows)
            self.assertIn('const formula = denied ? literal.slice(1) : literal', rows)
            self.assertIn('const sign = denied ? "Denial" : "Affirmation"', rows)
            self.assertIn("choice.selectedIndex = formulaIndex.get(formula)", rows)
            self.assertIn("compare()", rows)
            self.assertIn('document.getElementById("proof" + index + sign)', rows)
            self.assertIn("proof.open = true", rows)
            self.assertIn('proof.querySelector("summary").focus()', rows)

        data = snapshot(page)
        formulas = {q["label"] for q in data["questions"] if q.get("formula") == q["label"]}
        for key, doc in data["documents"].items():
            for literal in doc["grants"]:
                self.assertIn(literal.removeprefix("!"), formulas, (key, literal))
                for passage in doc["passages"].get(literal, []):
                    self.assertEqual(passage["document"], key)
                    self.assertIn(literal, passage["grants"])
        nicaea = data["documents"]["325"]
        self.assertEqual(nicaea["statuses"]["created(word)"], "OPPOSED")
        self.assertEqual([p["id"] for p in nicaea["passages"]["!created(word)"]],
                         ["nicaea-son", "nicaea-latin"])
        chalcedon = data["documents"]["451"]
        self.assertEqual(chalcedon["grants"]["union"], chalcedon["grants"]["!fusion"])
        self.assertNotIn("union", chalcedon["passages"])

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
