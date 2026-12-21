"""Compare a document's grants with what its catalog excerpts establish together."""
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, dialogue, registry
from casaubon.language import parse_phrase


class ExcerptClosureTests(unittest.TestCase):
    def test_arius_signed_questions_and_phrase_readings(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        passages = catalog.load()
        report = coverage.compare_closures(registry.DOCS, passages)
        self.assertEqual(list(report), list(registry.DOCS))
        self.assertEqual(report, coverage.compare_closures(registry.DOCS, passages[::-1]))
        row = report["Arius"]
        grant = "begotten(word,father)"
        self.assertIn("linked_grants", row)
        self.assertEqual(row["linked_grants"], ["beforeages(word)", "priorabsence(word)"])
        self.assertEqual(row["uncovered"], [grant])
        self.assertEqual(row["lost"], [grant])
        self.assertEqual(row["changed"], {
            grant: {"full": "supported", "linked": "open"},
            "!" + grant: {"full": "opposed", "linked": "open"},
        })
        self.assertEqual(row["full"], sorted(dialogue.close(("Arius",))))
        self.assertEqual(row["linked"], ["beforeages(word)", "priorabsence(word)"])
        for claim in row["linked"]:
            for context in ("full", "linked"):
                self.assertEqual(dialogue.status(row[context], claim), "supported")
                self.assertEqual(dialogue.status(row[context], "!" + claim), "opposed")
        for phrase in dialogue.PHRASES:
            for sign in ("", "!"):
                for sense, claim in parse_phrase(sign + phrase).readings.items():
                    with self.subTest(phrase=sign + phrase, sense=sense):
                        self.assertEqual(dialogue.status(row["full"], str(claim)), "open")
                        self.assertEqual(dialogue.status(row["linked"], str(claim)), "open")

    def test_unlinked_title_follows_from_two_separate_excerpts(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        birth, divine, title = "born(word,mary,human)", "god(word)", "theotokos(mary)"
        doc = registry.Document("Trial", "", {birth: "§1", divine: "§2", title: "§3"}, "trial")
        template = catalog.load()[0]
        links = [replace(template, id=key, document="Trial", grants=(claim,))
                 for key, claim in (("birth", birth), ("divine", divine))]
        row = coverage.compare_closures({"Trial": doc}, links)["Trial"]
        self.assertIn("linked_grants", row)
        self.assertEqual(row["linked_grants"], [birth, divine])
        self.assertEqual(row["uncovered"], [title])
        self.assertEqual(row["linked"], sorted(doc.claims))
        self.assertEqual(row["lost"], [])
        self.assertEqual(row["changed"], {})

        # Without the direct title, losing one link also costs an inferred sign.
        indirect = replace(doc, claims={birth: "§1", divine: "§2"})
        reduced = coverage.compare_closures({"Trial": indirect}, links[:1])["Trial"]
        self.assertEqual(reduced["uncovered"], [divine])
        self.assertEqual(reduced["lost"], [divine, title])
        self.assertEqual(reduced["changed"][title], {"full": "supported", "linked": "open"})

    def test_leo_distinguishes_direct_grants_from_closure_only_on_request(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        docs = {"Leo28": registry.DOCS["Leo28"]}
        passages = catalog.load()
        baseline = coverage.audit(docs, passages)
        row = coverage.compare_closures(docs, passages)["Leo28"]
        self.assertIn("linked_grants", row)
        self.assertEqual(row["linked_grants"], ["crucified(word,human)"])
        self.assertEqual(row["linked"], ["crucified(word,human)", "suffered(word,human)"])
        self.assertEqual(row["changed"], {})
        self.assertNotIn("linked_grants", baseline["documents"][0])
        self.assertEqual(coverage.audit(docs, passages), baseline)
