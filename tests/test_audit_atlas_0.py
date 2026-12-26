"""Repeated uses of a proof need distinct transcription controls."""
import unittest
from unittest.mock import patch

from casaubon import atlas
from casaubon.corpus import RULES, Rule
from tests.test_atlas import snapshot


class AtlasRouteTests(unittest.TestCase):
    def test_shared_proof_under_blocked_alternatives(self):
        rules = {
            "shared": Rule(("!fusion",), "opposition", "Trial"),
            "viaConcord": Rule(("opposition", "concord"), "united", "Trial"),
            "viaFusion": Rule(("opposition", "fusion"), "united", "Trial"),
        }
        with patch.dict(RULES, rules, clear=True):
            page = atlas.render()
        data = snapshot(page)
        doc = data["documents"]["451"]
        self.assertEqual(doc["statuses"]["united"], "OPEN")
        self.assertNotIn("united", doc["coverage"])
        routes = []
        for rule in data["rules"]["united"]:
            missing = [p for p in rule["premises"] if p not in doc["proofs"]]
            for i, premise in enumerate(rule["premises"], 1):
                if premise in missing:
                    continue
                for j, leaf in enumerate(doc["proofs"][premise]["premises"], 1):
                    routes.append((rule["name"], f"{i}.{j}", leaf, missing))
        self.assertEqual(routes, [
            ("viaConcord", "1.1", "!fusion", ["concord"]),
            ("viaFusion", "1.1", "!fusion", ["fusion"]),
        ])
        self.assertEqual([row["id"] for row in doc["passages"]["!fusion"]],
                         ["chalcedon-natures"])

        # Both paths have identical positions. The rule must survive the
        # next local proof step in the context passed to transcriptions.
        trace = " ".join(page.split("function trace(")[1].split("function signs(")[0].split())
        self.assertIn('rule.premises.forEach((p, i) => trace(branch, doc, p, '
                      'context + " · Candidate rule " + rule.name, '
                      '"Candidate premise for " + rule.name, path.concat(i + 1)))', trace)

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

                # Both signs reuse the paths. Follow the published document
                # and signed target through to the transcription summary.
                panel = page.split("function panel(")[1].split("const formulaIndex")[0]
                self.assertIn('index ? "Second document" : "First document"', panel)
                self.assertIn('const side = label.textContent + " · " + select.value;', panel)
                self.assertIn('signs(result, doc, q, side, index);', panel)
                signs = page.split("function signs(")[1].split("function trialProofs(")[0]
                self.assertIn('for (const [sign, p] of [["Affirmation", q.formula], '
                              '["Denial", q.opposite]])', signs)
                self.assertIn('const context = side + " · " + sign + " · " + p;', signs)
                self.assertIn('trace(box, doc, p, context,', signs)
                self.assertIn('context + route + " · " + role + '
                              '(role === "Local conclusion" ? "" : " · " + literal)', trace)
                controls = page.split("function disclosure(")[1].split("function coverageControl(")[0]
                self.assertIn('disclosure(parent, "Transcriptions (" + rows.length + ")", context)', controls)
                self.assertIn('summary.setAttribute("aria-label", title + " · " + context)', controls)
