"""What survives when the reader follows only Nicaea's excerpt links?"""
import inspect
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, dialogue, registry
from casaubon.language import parse_phrase


class NicaeaCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        parameters = inspect.signature(coverage.compare_closures).parameters
        self.assertIn("include_readings", parameters)
        self.assertIn("hypothetical", parameters)
        self.docs = {"325": registry.DOCS["325"]}
        self.passages = catalog.load()

    def compare(self, passages, hypothetical=()):
        return coverage.compare_closures(
            self.docs, passages, include_readings=True, hypothetical=hypothetical
        )["325"]

    def test_signed_questions_and_all_readings(self):
        baseline = coverage.audit(self.docs, self.passages)
        row = self.compare(self.passages)
        self.assertEqual(row["full"], sorted(registry.DOCS["325"].claims))
        self.assertEqual(len(row["full"]), 5)
        self.assertEqual(row["linked"], [
            "!created(word)", "!priorabsence(word)", "sameessence(word,father)"
        ])
        self.assertEqual(row["linked_grants"], row["linked"])
        self.assertEqual(row["changed"], {
            "begotten(word,father)": dict(full="supported", linked="open"),
            "!begotten(word,father)": dict(full="opposed", linked="open"),
            "god(word)": dict(full="supported", linked="open"),
            "!god(word)": dict(full="opposed", linked="open"),
        })
        expected = [
            dict(phrase=sign + phrase, sense=sense, claim=str(claim), full="open", linked="open")
            for phrase in dialogue.PHRASES for sign in ("", "!")
            for sense, claim in parse_phrase(sign + phrase).readings.items()
        ]
        self.assertEqual(len(expected), 32)
        self.assertEqual(row["readings"], expected)
        default = coverage.compare_closures(self.docs, self.passages)["325"]
        self.assertEqual(default, {k: v for k, v in row.items() if k != "readings"})
        self.assertEqual(coverage.audit(self.docs, self.passages), baseline)

    def test_parallel_professions_and_reported_proposition(self):
        original = self.compare(self.passages)
        for omitted in ("nicaea-son", "nicaea-latin"):
            with self.subTest(omitted=omitted):
                self.assertEqual(self.compare([p for p in self.passages if p.id != omitted]), original)
        remaining = [p for p in self.passages if p.id != "nicaea-before"]
        reduced = self.compare(remaining)
        self.assertEqual(reduced["linked"], ["!created(word)", "sameessence(word,father)"])
        self.assertEqual(reduced["changed"]["!priorabsence(word)"],
                         dict(full="supported", linked="open"))
        # A hypothetical link to Arius's own begetting grant cannot fill Nicaea's gap.
        arius = next(p for p in self.passages if p.id == "arius-before")
        foreign = replace(arius, id="trial-arius", grants=("begotten(word,father)",))
        self.assertEqual(self.compare(self.passages + (foreign,)), original)

    def test_hypothetical_birth_on_both_sides(self):
        title = "theotokos(mary)"
        for subject, verdict in (("word", "supported"), ("child", "open")):
            with self.subTest(subject=subject):
                birth = f"born({subject},mary,human)"
                row = self.compare(self.passages, (birth,))
                self.assertEqual(row["hypothetical"], [birth])
                self.assertNotIn(birth, row["linked_grants"])
                for side, expected in (("full", verdict), ("linked", "open")):
                    self.assertIn(birth, row[side])
                    self.assertEqual(dialogue.status(row[side], title), expected)
                if subject == "word":
                    self.assertEqual(row["changed"][title], dict(full="supported", linked="open"))
                else:
                    self.assertNotIn(title, row["changed"])

    def test_identity_restores_the_title_only_with_the_full_profession(self):
        child = "born(child,mary,human)"
        identity = "sameperson(child,word)"
        birth = "born(word,mary,human)"
        title = "theotokos(mary)"
        additions = (child, identity)
        baseline = self.compare(self.passages, additions)
        self.assertEqual(baseline["changed"][title], dict(full="supported", linked="open"))
        self.assertEqual(baseline["changed"]["!" + title], dict(full="opposed", linked="open"))
        self.assertNotIn("inferences", baseline)
        self.assertIn("include_inferences", inspect.signature(coverage.compare_closures).parameters)
        row = coverage.compare_closures(
            self.docs, self.passages, hypothetical=additions, include_readings=True,
            include_inferences=True,
        )["325"]
        self.assertIn("inferences", row)
        via_birth = dict(rule="birth", premises=[identity, child])
        via_title = dict(rule="title", premises=[birth, "god(word)"])
        self.assertEqual(row["inferences"], {
            "full": {birth: via_birth, title: via_title},
            "linked": {birth: via_birth},
        })
        self.assertEqual({k: v for k, v in row.items() if k != "inferences"}, baseline)
        self.assertEqual(row["hypothetical"], sorted(additions))
        self.assertEqual(row["linked_grants"], self.compare(self.passages)["linked_grants"])

        # Supplying the Word's birth directly removes that step from both proofs.
        direct = coverage.compare_closures(
            self.docs, self.passages, hypothetical=(*additions, birth), include_inferences=True,
        )["325"]
        self.assertEqual(direct["inferences"], {"full": {title: via_title}, "linked": {}})

    def test_reading_verdicts_follow_the_context(self):
        docs = {key: registry.DOCS[key] for key in ("681", "325")}
        rows = coverage.compare_closures(
            docs, self.passages, include_readings=True, hypothetical=iter(["crucified(word,human)"])
        )
        natural = next(r for r in rows["681"]["readings"]
                       if r["phrase"] == "one will" and r["sense"] == "natural")
        self.assertEqual((natural["full"], natural["linked"]), ("opposed", "open"))
        row = rows["325"]
        flesh = [(r["phrase"], r["full"], r["linked"]) for r in row["readings"]
                 if r["sense"] == "flesh"]
        self.assertEqual(flesh, [("god suffered", "supported", "supported"),
                                 ("!god suffered", "opposed", "opposed")])
