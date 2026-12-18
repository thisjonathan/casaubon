import unittest

from casaubon.dialogue import Session


class WillsScopeTests(unittest.TestCase):
    def test_supplement_stays_local_after_pooling(self):
        turn = Session().turn

        def check_query(move, verdict, formula):
            self.assertEqual(turn(move)[0].split(), [verdict, formula], move)
        turn("use 681")
        self.assertTrue(turn("A ? one will")[0].startswith("AMBIGUOUS"))
        turn("A read will natural")
        check_query("A ? one will", "OPPOSED", "count(naturalwills,one)")

        personal = "count(personalwills,one)"
        turn("B read will personal")
        check_query("B ? one will", "OPEN", personal)
        turn("B uses 2014")
        check_query("B ? one will", "SUPPORTED", personal)
        check_query(f"A&B ? {personal}", "SUPPORTED", personal)
        check_query(f"A ? {personal}", "OPEN", personal)

        turn("B uses none")
        check_query("B ? one will", "OPEN", personal)
        check_query("B ? count(naturalwills,two)", "SUPPORTED", "count(naturalwills,two)")
