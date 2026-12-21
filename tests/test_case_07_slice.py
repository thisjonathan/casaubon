"""Which grants suffice for B's personal and natural counts?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


def stale_context(rows):
    """Negative Agda control. Add a witness without rebuilding answer 67."""
    source = certify.session_slice(rows, 67, "Stale", reduce_grants=True)
    book = "    read-2014 : Grants (book d-2014)"
    local = "    input-1 : Grants (local (affirm (p-count t-personalwills t-two)))"
    return source.replace(book, book + "\n" + local, 1)


class WillsSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_cairo_supplies_one_personal_will_and_both_exclusions_are_blocked(self):
        full = certify.session_slice(self.rows, 67)
        self.assertEqual(full, certify.session_slice(self.rows, 67, reduce_grants=False))
        # Answer 67 is the first in its scope, with no unused search branches.
        pinned = (AGDA / "Sessions.agda").read_bytes()
        header = pinned[:pinned.index(b"module Scope-1 where")]
        start = pinned.index(b"module Scope-16 where")
        end = pinned.index(b"\n", pinned.index(b"  answer-67 =", start)) + 1
        expected = header.replace(b"module Sessions where", b"module Slice where") + pinned[start:end]
        self.assertEqual(full.encode(), expected)
        self.assertIn("read-681 : Grants (book d-681)", full)
        self.assertIn("read-2014 : Grants (book d-2014)", full)

        source = certify.session_slice(iter(self.rows), 67, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertNotIn("read-681", source)
        self.assertIn("read-2014 : Grants (book d-2014)", source)
        self.assertIn("proof-1 = from-2014-8 read-2014", source)
        self.assertIn("absent-4 : Derive Grants (deny (p-count t-personalwills t-one)) → ⊥", source)
        self.assertIn("absent-4 (given ())", source)
        self.assertIn("absent-4 (rule-personalwillsTwoExcludesOne h) = absent-2 h", source)
        self.assertIn("absent-4 (rule-personalwillsThreeExcludesOne h) = absent-3 h", source)
        self.assertIn("answer-67 : Status Grants (affirm (p-count t-personalwills t-one)) supported",
                      source)
        self.assertIn("answer-67 = proof-1 , absent-4", source)

    def test_open_keeps_both_absences_in_an_empty_context(self):
        source = certify.session_slice(self.rows, 66, reduce_grants=True)
        self.assertIn("data Grants : Grant → Set where", source)
        self.assertNotIn(": Grants (", source)
        self.assertIn("absent-1 : Derive Grants (affirm (p-count t-personalwills t-one)) → ⊥", source)
        self.assertIn("absent-1 (from-2014-8 ())", source)
        self.assertIn("absent-4 : Derive Grants (deny (p-count t-personalwills t-one)) → ⊥", source)
        self.assertIn("answer-66 = absent-1 , absent-4", source)

    def test_council_is_selected_but_cairo_also_supplies_two_natural_wills(self):
        source = certify.session_slice(self.rows, 68, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("read-681 : Grants (book d-681)", source)
        self.assertNotIn("read-2014", source)
        self.assertIn("proof-1 = from-681-7 read-681", source)
        self.assertIn("answer-68 = proof-1 , absent-4", source)

        trial = dialogue.run(["B uses 2014", "B ? count(naturalwills,two)"], quiet=True).samples
        self.assertEqual(trial[0][:4], (("2014",), (), "count(naturalwills,two)", "supported"))
        other = certify.session_slice(trial, 1, reduce_grants=True)
        self.assertIn("proof-1 = from-2014-6 read-2014", other)
        self.assertIn("answer-1 = proof-1 , absent-4", other)

    def test_hypothetical_second_count_replaces_absence_with_a_denial(self):
        books, _, query, _, _ = self.rows[66]
        two = "count(personalwills,two)"
        # Only the sorted, deduplicated sequence puts the needed grant second.
        locals_ = [two, "concord", "concord", "union"]
        verdict = dialogue.status(dialogue.close(books, dict.fromkeys(locals_, "B")), query)
        self.assertEqual(verdict, "both")
        trial = [(books, locals_, query, verdict, "hypothetical")]
        self.assertIn("given input-2", certify.session_slice(trial, 1))
        source = certify.session_slice(trial, 1, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 2)
        self.assertIn("input-1 : Grants (local (affirm (p-count t-personalwills t-two)))", source)
        self.assertIn("proof-1 = from-2014-8 read-2014", source)
        self.assertIn("proof-2 = given input-1", source)
        self.assertIn("proof-3 = rule-personalwillsTwoExcludesOne proof-2", source)
        self.assertNotIn("absent-", source)
        self.assertIn("answer-1 : Status Grants (affirm (p-count t-personalwills t-one)) both", source)
        self.assertIn("answer-1 = proof-1 , proof-3", source)

        # The same two grants invalidate the old blocker for two personal wills.
        def grants(module):
            return module.split("data Grants", 1)[1].split("\n\n", 1)[0]

        stale = stale_context(self.rows)
        self.assertEqual(grants(stale), grants(source))
        self.assertIn("absent-2 : Derive Grants (affirm (p-count t-personalwills t-two)) → ⊥", stale)
        self.assertIn("absent-2 (given ())", stale)
        self.assertIn("answer-67 = proof-1 , absent-4", stale)

    def test_later_rows_still_use_the_full_shared_context(self):
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), (AGDA / "Sessions.agda").read_bytes())
        # Cairo alone would leave concord open. The shared council supports it.
        self.rows.append((*self.rows[66][:2], "concord", "open", "wrong"))
        with self.assertRaisesRegex(ValueError, f"sample {len(self.rows)}: .*derived 'supported'"):
            certify.session_slice(iter(self.rows), 67, reduce_grants=True)
