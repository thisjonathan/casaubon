"""Case 07 distinguishes private readings, pooled grants and shared documents."""
import unittest

from casaubon.dialogue import Session


class WillsTests(unittest.TestCase):
    def setUp(self):
        self.session = Session()
        self.session.turn("use 681")

    def assertVerdict(self, question, expected):
        reply = self.session.turn(question)
        self.assertEqual(reply[0].split()[0], expected, question)

    def test_one_will_readings(self):
        self.assertVerdict("A ? one will", "AMBIGUOUS")
        self.session.turn("A read will natural")
        self.assertVerdict("A ? one will", "OPPOSED")
        self.session.turn("B read will personal")
        self.assertVerdict("B ? one will", "OPEN")
        self.session.turn("B uses 2014")
        self.assertVerdict("B ? one will", "SUPPORTED")

    def test_pooling_does_not_give_a_the_supplement(self):
        pooled = "A&B ? count(personalwills,one)"
        self.session.turn("A read will personal")
        self.assertVerdict("A ? one will", "OPEN")
        self.session.turn("B read will natural")
        self.session.turn("B uses 2014")
        self.assertVerdict("B ? one will", "OPPOSED")
        self.assertVerdict(pooled, "SUPPORTED")
        self.assertVerdict("A ? one will", "OPEN")
        self.session.turn("B uses none")
        self.assertVerdict(pooled, "OPEN")
        self.session.turn("use 2014")
        self.assertVerdict("A ? one will", "SUPPORTED")
