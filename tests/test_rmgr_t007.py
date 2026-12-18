import unittest

from casaubon.dialogue import Session


class NestedWillTests(unittest.TestCase):
    def test_private_readings_and_grants_restore_at_each_pop(self):
        session = Session()
        session.turn("use 681")
        session.turn("A read will personal")
        session.turn("A uses 2014")
        session.turn("B read will natural")

        def check(a_books, a_verdict, a_axis, b_verdict="OPPOSED"):
            self.assertEqual(session.voices["A"].books, a_books)
            self.assertEqual(session.voices["B"].books, ())
            self.assertEqual(session.turn("B ? one will")[0].split(),
                             [b_verdict, "count(naturalwills,one)"])
            self.assertEqual(session.turn("A ? one will")[0].split(),
                             [a_verdict, f"count({a_axis}wills,one)"])

        check(("2014",), "SUPPORTED", "personal")
        session.turn("push")
        session.turn("A read will natural")
        session.turn("A uses none")
        check((), "OPPOSED", "natural")

        session.turn("push")
        session.turn("A read will personal")
        session.turn("A uses 681")  # Duplicates the shared grant.
        check(("681",), "OPEN", "personal")
        session.turn("pop")
        check((), "OPPOSED", "natural")
        session.turn("pop")
        check(("2014",), "SUPPORTED", "personal")

        session.turn("use none")
        check(("2014",), "SUPPORTED", "personal", b_verdict="OPEN")
        self.assertEqual(session.context(["A"]), (("2014",), {}))
        self.assertEqual(session.context(["B"]), ((), {}))
