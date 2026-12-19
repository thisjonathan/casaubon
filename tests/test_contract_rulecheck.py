"""Dependency layers for a rule whose premises have unequal depths."""
from dataclasses import replace
import unittest

from casaubon import rulecheck
from casaubon.corpus import RULES


class RuleCheckContractTests(unittest.TestCase):
    def test_title_follows_derived_birth_in_either_premise_order(self):
        query = "theotokos(mary)"
        title = RULES["title"]
        # god(word) is a leaf, but birth must precede title in either order.
        for premises in (title.premises, title.premises[::-1]):
            with self.subTest(premises=premises):
                rules = {"birth": RULES["birth"], "title": replace(title, premises=premises)}
                graph = rulecheck.dependencies(rules, query)
                self.assertEqual(graph.layers[1:], (("born(word,mary,human)",), (query,)))
