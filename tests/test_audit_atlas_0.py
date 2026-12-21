"""Repeated uses of a proof need distinct transcription controls."""
import unittest
from unittest.mock import patch

from casaubon import atlas
from casaubon.corpus import RULES, Rule
from tests.test_atlas import snapshot


class AtlasRouteTests(unittest.TestCase):
    def test_shared_intermediate_premise_routes(self):
        pair = ("opposition", "concord")
        rules = {
            "first": Rule(("!fusion",), "opposition", "Trial"),
            "second": Rule(("opposition",), "concord", "Trial"),
            "third": Rule(pair, "united", "Trial"),
        }
        for paired in (False, True):
            if paired:
                rules["fourth"] = Rule(pair, "!united", "Trial")
            with self.subTest(paired=paired), patch.dict(RULES, rules, clear=True):
                page = atlas.render()
                doc = snapshot(page)["documents"]["451"]
                self.assertEqual(doc["statuses"]["united"], "BOTH" if paired else "SUPPORTED")
                for target in (("united", "!united") if paired else ("united",)):
                    self.assertEqual(doc["coverage"][target], {"covered": 2, "total": 2})
                    for path in ("1.1", "2.1.1"):
                        leaf = target
                        for position in path.split("."):
                            leaf = doc["proofs"][leaf]["premises"][int(position) - 1]
                        self.assertEqual(leaf, "!fusion")
                        self.assertEqual([row["id"] for row in doc["passages"][leaf]],
                                         ["chalcedon-natures"])

                # Check the emitted JS wiring. Keyboard replay exercises the DOM.
                trace = " ".join(page.split("function trace(")[1].split("function signs(")[0].split())
                self.assertIn('trace(branch, doc, p, context, "Local premise " + (i + 1) + '
                              '" for " + literal, path.concat(i + 1))', trace)
                self.assertIn('transcriptions(branch, doc.passages[literal] || [], '
                              'context + route + " · " + role', trace)
                self.assertIn('const route = path.length ? " · Path " + path.join(".") : "";', trace)
