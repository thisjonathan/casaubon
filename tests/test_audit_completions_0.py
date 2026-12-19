"""Exact origins in document and hypothetical completion proofs."""
from importlib.util import find_spec
import unittest


TITLE = "theotokos(mary)"
TITLE_STEPS = (
    "theotokos(mary)  ←  title · The title names the person Mary bore. The birth is human.",
    "  born(word,mary,human)  ←  birth · Change the subject name while keeping the respect.",
)


class CompletionOriginTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.completions"))
        from casaubon import completions
        self.assertTrue(callable(getattr(completions, "analyze", None)))
        self.analyze = completions.analyze

    def test_direct_and_inferred_suffering(self):
        target = "suffered(word,human)"
        cyril = self.analyze(target, [], docs=["Cyril12"])
        self.assertEqual(cyril["baseline"]["proof"], {target: [
            "suffered(word,human)  ←  Cyril12 · Twelve Anathemas, 12",
        ]})
        leo = self.analyze(target, [], docs=["Leo28"])
        self.assertEqual(leo["baseline"]["proof"], {target: [
            "suffered(word,human)  ←  cross · Crucifixion in the flesh entails suffering in the flesh.",
            "  crucified(word,human)  ←  Leo28 · Letter 28 to Flavian, V, opening paragraph",
        ]})

    def test_first_document_supplies_shared_deity_grant(self):
        for docs, owner in (
            (["431", "Nestorius"], "431 · Cyril II, union and birth"),
            (["Nestorius", "431"], "Nestorius · Reply on impassibility and the Marian title"),
        ):
            with self.subTest(docs=docs):
                report = self.analyze(TITLE, [], docs=docs)
                self.assertEqual(report["baseline"]["proof"], {TITLE: [
                    *TITLE_STEPS,
                    "    sameperson(child,word)  ←  431 · Cyril II, union and birth",
                    "    born(child,mary,human)  ←  431 · Cyril II, union and birth",
                    f"  god(word)  ←  {owner}",
                ]})

    def test_identity_completes_only_the_pooled_grants(self):
        initial = ["born(child,mary,human)", "god(word)"]
        identity = "sameperson(child,word)"
        for grant in initial:
            with self.subTest(grant=grant):
                report = self.analyze(TITLE, [identity], local=[grant], max_checks=1)
                self.assertEqual(report["baseline"]["status"], "open")
                self.assertEqual(report["checked"], 1)
                self.assertFalse(report["truncated"])
                self.assertEqual(report["solutions"], [])

        pooled = self.analyze(TITLE, [identity], local=initial, max_checks=1)
        self.assertEqual(pooled["baseline"]["status"], "open")
        self.assertEqual(pooled["checked"], 1)
        self.assertFalse(pooled["truncated"])
        self.assertEqual(len(pooled["solutions"]), 1)
        solution = pooled["solutions"][0]
        self.assertEqual(solution["add"], [identity])
        self.assertEqual(solution["without"], {identity: "open"})
        self.assertEqual(solution["status"], "supported")
        self.assertEqual(solution["proof"], {TITLE: [
            *TITLE_STEPS,
            "    sameperson(child,word)  ←  hypothetical local grant",
            "    born(child,mary,human)  ←  initial local grant",
            "  god(word)  ←  initial local grant",
        ]})
