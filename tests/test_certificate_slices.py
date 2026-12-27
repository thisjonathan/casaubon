"""Compare standalone answers with the declarations in the full session."""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


class CertificateSliceTests(unittest.TestCase):
    def test_require_title_despite_direct_grant(self):
        self.assertIn("require_rule", signature(certify.session_slice).parameters)
        rows = dialogue.run(["C uses 431 681", "C by title"], quiet=True).samples
        ordinary = dialogue.run(["C uses 431 681", "C ? theotokos(mary)"], quiet=True)
        self.assertEqual(rows, ordinary.samples)
        self.assertEqual(rows, [(("431", "681"), (), "theotokos(mary)", "supported",
                                 "session line 2, C")])
        for options in ({}, {"reduce_grants": True}, {"minimize_grants": True}):
            with self.subTest(options=options):
                default = certify.session_slice(rows, 1, **options)
                self.assertIn("= from-681-6 read-681", default)
                self.assertNotIn("rule-title", default)
                if options:
                    self.assertNotIn("read-431", default)
                source = certify.session_slice(iter(rows), 1, require_rule="title", **options)
                self.assertIn("read-431 : Grants", source)
                self.assertEqual("read-681 : Grants" in source, not options)
                self.assertNotIn("= from-681-6", source)
                self.assertIn("proof-1 = from-431-1 read-431", source)
                self.assertIn("proof-2 = from-431-3 read-431", source)
                self.assertIn("proof-3 = rule-birth proof-1 proof-2", source)
                self.assertIn("proof-4 = from-431-2 read-431", source)
                self.assertIn("proof-5 = rule-title proof-3 proof-4", source)
                self.assertIn("answer-1 = proof-5 , absent-6", source)

    def test_required_rule_validation(self):
        self.assertIn("require_rule", signature(certify.session_slice).parameters)
        rows = dialogue.run(["C uses 681", "C ? theotokos(mary)"], quiet=True).samples
        self.assertIn("supported", certify.session_slice(rows, 1))
        with self.assertRaisesRegex(ValueError, r"sample 1.*title.*born\(word,mary,human\)"):
            certify.session_slice(rows, 1, require_rule="title")
        for rule, error in (("unknown", "unknown rule"), ("birth", "conclusion"),
                            (False, "string")):
            with self.subTest(rule=rule), self.assertRaisesRegex(ValueError, error):
                certify.session_slice(rows, 1, require_rule=rule)
        row = (("431", "681"), (), "theotokos(mary)", "supported", "")
        stale = (*row[:3], "open", "")
        with self.assertRaisesRegex(ValueError, "sample 3.*derived 'supported'"):
            certify.session_slice(iter([row, row, stale]), 2, require_rule="title")
        reverse = (*row[:2], "!theotokos(mary)", "opposed", "")
        with self.assertRaisesRegex(ValueError, "conclusion"):
            certify.session_slice([reverse], 1, require_rule="title")

    def test_invalid_rule_key_identifies_requested_sample_before_iteration(self):
        self.assertIn("require_rule", signature(certify.session_slice).parameters)
        row = (("431",), (), "theotokos(mary)", "supported", "")
        for key, error in (("titel", "unknown rule 'titel'"),
                           (False, "require_rule must be a string")):
            with self.subTest(key=key):
                rows = iter([row, row])
                with self.assertRaisesRegex(ValueError, f"^sample 2: {error}$"):
                    certify.session_slice(rows, 2, require_rule=key)
                self.assertIn("answer-2 =", certify.session_slice(rows, 2, require_rule="title"))

    def test_requested_denial_retains_opposite_under_reduction(self):
        self.assertIn("require_rule", signature(certify.session_slice).parameters)
        # Two (681) and a hypothetical three each exclude one. Keep the
        # requested reason for denial alongside the local affirmation.
        row = (("681",), ("count(naturalwills,one)", "count(naturalwills,three)"),
               "!count(naturalwills,one)", "both", "trial")
        self.assertIn("= rule-naturalwillsTwoExcludesOne", certify.session_slice([row], 1))
        for options in ({"reduce_grants": True}, {"minimize_grants": True}):
            with self.subTest(options=options):
                source = certify.session_slice([row], 1, **options,
                                               require_rule="naturalwillsThreeExcludesOne")
                self.assertNotIn("read-681", source)
                self.assertIn("proof-1 = given input-2", source)
                self.assertIn("proof-2 = rule-naturalwillsThreeExcludesOne proof-1", source)
                self.assertIn("proof-3 = given input-1", source)
                self.assertIn("answer-1 = proof-2 , proof-3", source)

    def test_required_rule_with_shared_scope_and_conflict(self):
        self.assertIn("require_rule", signature(certify.session_slice).parameters)
        row = (("431", "681"), ("!theotokos(mary)",), "theotokos(mary)", "both", "")
        source = certify.session_slice([row, row], 2, require_rule="title", minimize_grants=True)
        self.assertIn("= rule-title", source)
        self.assertIn("= given input-1", source)
        self.assertIn("answer-2 = proof-5 , proof-6", source)
        self.assertNotIn("answer-1", source)

    def test_shared_birth_proof(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        rows = dialogue.examples()
        full = certify.sessions(rows)
        self.assertEqual(full.encode(), (AGDA / "Sessions.agda").read_bytes())
        # Case 04 line 10 reuses birth from line 9, but not its opposite.
        scope = full.split("module Scope-9 where\n")[1].split("\nmodule Scope-10")[0]
        blocks = scope.split("\n\n")
        expected = [blocks[0]]
        for name in ("proof-3", "proof-4", "proof-5", "proof-7", "proof-8",
                     "absent-9", "answer-29"):
            expected.append(next(b for b in blocks if f"  {name} :" in b))
        source = certify.session_slice(iter(rows), 29, module="Title")
        self.assertIn("module Title where\n", source)
        self.assertIn("open import Councils\n", source)
        self.assertNotIn("import Sessions", source)
        self.assertEqual(source.count("module Scope-"), 1)
        self.assertEqual(source.split("module Scope-9 where\n")[1],
                         "\n\n".join(expected) + "\n")

    def test_unused_branch_and_full_context(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        local = ["sameperson(child,word)", "crucified(word,human)"]
        query = "suffered(word,human)"
        rows = [([], local, query, "supported", "trial"),
                ([], local, "!" + query, "opposed", "reverse\nmodule Fake where")]
        full = certify.sessions(rows)
        self.assertIn("proof-1 = given input-2", full)
        source = certify.session_slice(rows, 2)
        self.assertIn("module Slice where", source)
        self.assertIn("input-2 : Grants", source)
        self.assertNotIn("proof-1", source)
        self.assertNotIn("answer-1", source)
        self.assertIn("proof-4 = rule-cross proof-3", source)
        self.assertIn("-- reverse module Fake where\n", source)
        self.assertIn("answer-2 = absent-5 , proof-4", source)

    def test_open_blockers_and_validation(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        row = (["Nestorius"], [], "theotokos(mary)", "open", "reply")
        source = certify.session_slice([row], 1)
        self.assertIn("read-Nestorius : Grants", source)
        self.assertIn("(rule-birth h _) = absent-1 h", source)
        self.assertIn("(rule-title h _) = absent-2 h", source)
        self.assertIn("answer-1 = absent-3 , absent-4", source)
        for number in (0, -1, True, 1.0, "1", 2):
            with self.subTest(number=number), self.assertRaises(ValueError):
                certify.session_slice([row], number)
        with self.assertRaises(ValueError):
            certify.session_slice([], 1)
        with self.assertRaisesRegex(ValueError, "sample 2.*derived 'open'"):
            certify.session_slice([row, (*row[:3], "supported", "")], 1)
        rows = iter([row])
        with self.assertRaisesRegex(ValueError, "module"):
            certify.session_slice(rows, 1, "COUNCILS")
        self.assertIs(next(rows, None), row)
