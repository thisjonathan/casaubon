"""Chalcedon slices retain sufficient proof leaves, which need not be globally minimal."""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


def stale_context(rows):
    """Negative Agda control. Give answer 50 access to 787 without rebuilding it."""
    source = certify.session_slice(rows, 50, "Stale", reduce_grants=True)
    header = "data Grants : Grant → Set where"
    return source.replace(header, header + "\n    read-787 : Grants (book d-787)", 1)


class ChalcedonSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_one_natural_will_remains_open_without_chalcedon(self):
        full = certify.session_slice(self.rows, 43)
        self.assertEqual(full, certify.session_slice(self.rows, 43, reduce_grants=False))
        self.assertIn("read-451 : Grants (book d-451)", full)
        self.assertIn("answer-43 = absent-18 , absent-21", full)

        source = certify.session_slice(iter(self.rows), 43, reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        for n, sign, count in ((1, "affirm", "one"), (2, "affirm", "two"),
                               (3, "affirm", "three"), (4, "deny", "one")):
            self.assertIn(f"absent-{n} : Derive Grants ({sign} (p-count t-naturalwills t-{count})) → ⊥",
                          source)
            self.assertIn(f"absent-{n} (given ())", source)
        self.assertIn("absent-4 (rule-naturalwillsTwoExcludesOne h) = absent-2 h", source)
        self.assertIn("absent-4 (rule-naturalwillsThreeExcludesOne h) = absent-3 h", source)
        self.assertIn("answer-43 : Status Grants (affirm (p-count t-naturalwills t-one)) unsettled",
                      source)
        self.assertIn("answer-43 = absent-1 , absent-4", source)

    def test_pooled_fusion_needs_both_grants(self):
        self.assertEqual(self.rows[48], (("451",), ("fusion",), "fusion", "both",
                                         "05-chalcedon/dialogue.txt line 18, A & B"))
        source = certify.session_slice(self.rows, 49, reduce_grants=True)
        self.assertEqual(source, certify.session_slice(self.rows, 49))
        self.assertIn("read-451 : Grants (book d-451)", source)
        self.assertIn("input-1 : Grants (local (affirm p-fusion))", source)
        self.assertIn("proof-1 = given input-1", source)
        self.assertIn("proof-2 = from-451-11 read-451", source)
        self.assertIn("answer-49 : Status Grants (affirm p-fusion) both", source)
        self.assertIn("answer-49 = proof-1 , proof-2", source)

    def test_icon_question_loses_both_grants_but_still_excludes_787(self):
        full = certify.session_slice(self.rows, 50)
        self.assertIn("read-451 : Grants (book d-451)", full)
        self.assertIn("input-1 : Grants (local (affirm p-fusion))", full)
        source = certify.session_slice(self.rows, 50, reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        for n, sign in enumerate(("affirm", "deny"), 1):
            self.assertIn(f"absent-{n} : Derive Grants ({sign} (p-permitted t-latria t-icon)) → ⊥",
                          source)
        self.assertIn("absent-2 (from-787-3 ())", source)
        self.assertIn("answer-50 = absent-1 , absent-2", source)

        trial = dialogue.run(["use 787", "B ? permitted(latria,icon)"], quiet=True).samples
        self.assertEqual(trial[0][3], "opposed")
        fresh = certify.session_slice(trial, 1, reduce_grants=True)
        self.assertIn("proof-2 = from-787-3 read-787", fresh)
        stale = stale_context(self.rows)
        self.assertIn("read-787 : Grants (book d-787)", stale)
        self.assertIn("absent-2 (from-787-3 ())", stale)
        self.assertIn("answer-50 = absent-1 , absent-2", stale)

    def test_two_natures_drops_local_fusion_and_rechecks_the_denial(self):
        trial = dialogue.run(["use 451", "B + fusion", "B ? count(natures,two)"],
                             quiet=True).samples
        self.assertEqual(trial[2][:4], (("451",), ("fusion",), "count(natures,two)", "supported"))
        self.assertIn("input-1 : Grants", certify.session_slice(trial, 3))
        source = certify.session_slice(trial, 3, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("read-451 : Grants (book d-451)", source)
        self.assertIn("proof-1 = from-451-8 read-451", source)
        self.assertIn("absent-4 : Derive Grants (deny (p-count t-natures t-two)) → ⊥", source)
        self.assertIn("absent-4 (given ())", source)
        self.assertIn("absent-4 (rule-naturesOneExcludesTwo h) = absent-2 h", source)
        self.assertIn("absent-4 (rule-naturesThreeExcludesTwo h) = absent-3 h", source)
        self.assertIn("answer-3 : Status Grants (affirm (p-count t-natures t-two)) supported", source)
        self.assertIn("answer-3 = proof-1 , absent-4", source)

    def test_chosen_union_leaf_is_redundant_with_the_book(self):
        # Backward search chooses B's local union even though 451 supplies
        # all three premises of the rule on its own.
        for moves, grants, leaf in ((["B + union"], 2, "given input-1"),
                                    ([], 1, "from-451-9 read-451")):
            with self.subTest(moves=moves):
                trial = dialogue.run(["use 451", *moves, "B ? united"], quiet=True).samples
                self.assertEqual(trial[-1][3], "supported")
                source = certify.session_slice(trial, len(trial), reduce_grants=True)
                self.assertEqual(source.count(": Grants ("), grants)
                self.assertIn(f"proof-1 = {leaf}", source)
                self.assertIn("proof-4 = rule-united proof-1 proof-2 proof-3", source)

    def test_later_row_still_uses_both_grants_in_the_original_scope(self):
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), (AGDA / "Sessions.agda").read_bytes())
        # OPEN would pass if the empty context of reduced answer 50 leaked.
        self.rows.append((*self.rows[49][:2], "fusion", "open", "wrong"))
        with self.assertRaisesRegex(ValueError, f"sample {len(self.rows)}: .*derived 'both'"):
            certify.session_slice(iter(self.rows), 50, reduce_grants=True)
