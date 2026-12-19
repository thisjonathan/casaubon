"""Compare standalone answers with the declarations in the full session."""
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


class CertificateSliceTests(unittest.TestCase):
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
