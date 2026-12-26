"""Check both records of XII without changing the registered calculus."""
from itertools import product
from pathlib import Path
import unittest

from casaubon.corpus import DOCS, RULES
from casaubon.standpoints import Reader, compare, grounds


AGDA = Path(__file__).resolve().parents[1] / "agda"
K = "crucified(word,human)"
P = "suffered(word,human)"
TOKEN = "accept:cross"


def explicit(grants, accepted, *, issue=False):
    # Evaluate the acyclic fragment in dependency order.
    facts = set(grants)
    if "cross" in accepted or (issue and K in facts):
        facts.add(TOKEN)
    if {K, TOKEN} <= facts:
        facts.add(P)
    return facts - {TOKEN}


class CommonRule(unittest.TestCase):
    def test_agreement_exports_both_translations_and_boundary(self):
        self.assertIn("import Agreement", (AGDA / "All.agda").read_text().splitlines())
        source = (AGDA / "Agreement.agda").read_text()
        self.assertIn("module SharedDisagreement where", source)
        permissions = source.partition("module Permissions where")[2]
        self.assertIn("equivalent : ∀ p → (Restricted p → Guarded p) × (Guarded p → Restricted p)",
                      permissions)
        self.assertIn("necessary : (∀ {p} → Guarded p → Restricted p) → Closed", permissions)
        self.assertIn("sufficient : Closed → ∀ {p} → Guarded p → Restricted p", permissions)
        self.assertIn("inspect : Closed → Test", permissions)
        self.assertIn("recover : Test → ∀ {p} → Guarded p → Restricted p", permissions)
        self.assertIn("failure : Short.Trial.Closed → ⊥", permissions)
        self.assertIn("harmless : Full.Trial.Closed", permissions)
        guide = (AGDA / "README.md").read_text()
        self.assertIn("Permissions.Program.equivalent", guide)
        self.assertIn("python3.12 -B -m unittest tests.test_grounds_common_rule", guide)

    def test_two_records_and_two_voices(self):
        full = frozenset(DOCS["Cyril12"].claims)
        self.assertEqual(full, {K, P})
        self.assertEqual((RULES["cross"].premises, RULES["cross"].conclusion), ((K,), P))
        readers = [Reader(record, rules) for record, rules in product(
            (full, full - {P}), (RULES, RULES.keys() - {"cross"}))]
        supported = 0
        for a, b in product(readers, repeat=2):
            grants = a.grants & b.grants
            accepted = a.accepts & b.accepts
            expected = explicit(grants, accepted)
            self.assertEqual(a.common(b).closure(), expected)
            self.assertEqual(compare(a, b, P)["shared"],
                             "supported" if P in expected else "open")
            routes = grounds(grants, {"cross"}, P)
            self.assertEqual(any(r.grants <= grants and r.accepts <= accepted
                                 for r in routes), P in expected)
            supported += P in expected
        self.assertEqual(supported, 7)

    def test_derived_permission_separates_only_the_short_record(self):
        for record in (set(), {P}, {K}, {K, P}):
            restricted = Reader(record, set()).closure()
            self.assertEqual(explicit(record, set()), restricted)
            issued = explicit(record, set(), issue=True)
            self.assertEqual(issued, {K, P} if K in record else record)
            self.assertEqual(issued - restricted, {P} if record == {K} else set())
            self.assertEqual(issued == restricted, K not in restricted or P in restricted)

    def test_transfer_and_xii_declarations(self):
        source = (AGDA / "Agreement.agda").read_text()
        self.assertIn("module Comparison ", source)
        comparison, _, example = source.partition("module XII where")
        self.assertIn("Conservative = ∀ {p} → Guarded p → Restricted p", comparison)
        self.assertIn("separate :", comparison)
        self.assertIn("Reconcile = ∀ r {xs} → producer r xs → Premises xs → Premises (body r) →",
                      comparison)
        self.assertIn("Both (head r) → Common.Restricted (head r)", comparison)
        self.assertIn("transfer : L.Conservative → R.Conservative → C.Conservative ↔ Reconcile",
                      comparison)
        self.assertIn("individual : Pair.L.Conservative × Pair.R.Conservative", example)
        self.assertIn("common-open : (Common.Restricted P → ⊥) ×", example)
        self.assertIn("common-supported : C.Guarded P × (C.Guarded (opposite P) → ⊥)", example)
        self.assertIn("no-transfer : C.Conservative → ⊥", example)
        self.assertIn("no-reconciliation : Pair.Reconcile → ⊥", example)
        self.assertIn("Permissions.Comparison.transfer", (AGDA / "README.md").read_text())

    def test_conservativity_on_common_grounds(self):
        full = frozenset(DOCS["Cyril12"].claims)
        without = RULES.keys() - {"cross"}
        readers = [Reader(record, rules) for record, rules in product(
            (full, full - {P}), (RULES, without))]
        self.assertEqual(len(set(readers)), 4)

        def conservative(reader):
            before = reader.closure()
            after = explicit(reader.grants, reader.accepts, issue=True)
            # Every record and intersection grants K, so the trial licenses cross.
            self.assertIn(K, reader.grants)
            self.assertEqual(after, Reader(reader.grants, reader.accepts | {"cross"}).closure())
            self.assertEqual(after, {K, P})
            return before == after

        failures = []
        stable_pairs = 0
        for a, b in product(readers, repeat=2):
            common = Reader(a.grants & b.grants, a.accepts & b.accepts)
            left, right, shared = map(conservative, (a, b, common))
            if left and right:
                stable_pairs += 1
                if not shared:
                    self.assertEqual(common.closure(), {K})
                    self.assertEqual(compare(a, b, P), dict(
                        editor="supported", left="supported", right="supported", shared="open"))
                    failures.append((a, b))
        self.assertEqual(stable_pairs, 9)
        direct, inferred = Reader({K, P}, without), Reader({K}, RULES)
        self.assertCountEqual(failures, [(direct, inferred), (inferred, direct)])
