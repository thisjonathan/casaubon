"""Case 07 keeps readings and supplementary documents local to each speaker."""
import unittest

from casaubon.dialogue import Session


class WillsTests(unittest.TestCase):
    def test_private_readings_and_temporary_pooling(self):
        session = Session()

        def check(query, expected):
            header = session.turn(query)[0]
            self.assertEqual(header.split()[0], expected, query)

        session.turn("use 681")
        check("A ? one will", "AMBIGUOUS")
        session.turn("A read will natural")
        check("A ? one will", "OPPOSED")
        session.turn("B read will personal")
        check("B ? one will", "OPEN")
        session.turn("B uses 2014")
        check("B ? one will", "SUPPORTED")

        check("A ? one will", "OPPOSED")
        check("A ? count(personalwills,one)", "OPEN")
        check("A&B ? count(personalwills,one)", "SUPPORTED")
        check("A ? count(personalwills,one)", "OPEN")

        session.turn("B uses none")
        check("B ? one will", "OPEN")
        check("B ? count(naturalwills,two)", "SUPPORTED")
        session.turn("use 2014")
        check("A ? count(personalwills,one)", "SUPPORTED")
