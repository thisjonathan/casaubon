"""Case 07 keeps B's supplementary grant private across a pooled query."""
from copy import deepcopy
import unittest

from casaubon.dialogue import Session


class WillScopeTests(unittest.TestCase):
    def test_personal_will_supplement_and_pool(self):
        session = Session()
        personal = "count(personalwills,one)"

        def verdict(question):
            return session.turn(question)[0].split()[0]

        def private_view():
            probes = ("one will", "two wills", personal, "count(naturalwills,one)")
            reports = [session.turn(f"A ? {probe}") for probe in probes]
            return deepcopy(session.voices["A"]), session.context(["A"]), reports

        session.turn("use 681")
        self.assertEqual(verdict("A ? one will"), "AMBIGUOUS")
        session.turn("A read will natural")
        self.assertEqual(verdict("A ? one will"), "OPPOSED")
        session.turn("B read will personal")
        self.assertEqual(verdict("B ? one will"), "OPEN")

        before = private_view()
        session.turn("B uses 2014")
        self.assertEqual(private_view(), before)
        self.assertEqual(verdict("B ? one will"), "SUPPORTED")
        self.assertEqual(verdict(f"A&B ? {personal}"), "SUPPORTED")
        self.assertEqual(private_view(), before)
        self.assertEqual(verdict(f"A ? {personal}"), "OPEN")

        session.turn("B uses none")
        self.assertEqual(verdict("B ? one will"), "OPEN")
        self.assertEqual(verdict("B ? count(naturalwills,two)"), "SUPPORTED")
