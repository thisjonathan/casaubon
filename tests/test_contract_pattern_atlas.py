"""Check initial witness selection and alignment across arrow relations."""

from html.parser import HTMLParser
import importlib.util
import json
import unittest


class AtlasData(HTMLParser):
    in_data = False
    cases = None

    def handle_starttag(self, tag, attrs):
        self.in_data = tag == "script" and dict(attrs).get("id") == "data"

    def handle_data(self, data):
        if self.in_data:
            self.cases = json.loads(data)

    def handle_endtag(self, tag):
        self.in_data = False


class PatternAtlasContractTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.pattern_atlas"))
        from casaubon import pattern_atlas

        parser = AtlasData()
        parser.feed(pattern_atlas.render())
        parser.close()
        self.assertIsNotNone(parser.cases)
        self.cases = parser.cases

    def test_initial_unnamed_witness(self):
        # The vertex selector starts from the first unfiltered comparison.
        first = self.cases[0]
        self.assertIs(first["reach"], False)
        self.assertEqual(first["order"], ["a", "b", "c"])
        product = first["product"]
        witness = next((v for v in product["vertices"]
                        if v not in product["names"].values()
                        and v in first["core"]["vertices"]), None)
        self.assertEqual(witness, ["a", "b"])

    def test_relation_switch_preserves_alignment(self):
        # The selector gets its labels from immediate cases. Both modes
        # look up the selected index within their own filtered sequence.
        immediate = [c["order"] for c in self.cases if not c["reach"]]
        reachable = [c["order"] for c in self.cases if c["reach"]]
        self.assertEqual(immediate[0], ["a", "b", "c"])
        self.assertEqual(reachable, immediate)
