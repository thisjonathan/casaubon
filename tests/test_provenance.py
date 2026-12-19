"""Alternative derivations in the same contexts as the dialogue interpreter."""
from importlib.util import find_spec
import json
import os
import unittest
from unittest.mock import patch

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import close, examples, flip, status
from tests.test_sources import invoke


HUMAN = "suffered(word,human)"
CROSS = "crucified(word,human)"
BOOKS = ("Cyril12", "Leo28", "431")


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.provenance"), "missing proof explorer")
        from casaubon import provenance
        self.api = provenance

    def test_direct_and_two_rules_share_the_crucifixion_choices(self):
        report = self.api.explore(HUMAN, BOOKS + ("Leo28",))
        graph = report["graph"]
        direct, passion, cross = graph[HUMAN]
        self.assertEqual(direct["document"], "Cyril12")
        self.assertEqual([passion["rule"], cross["rule"]], ["passion", "cross"])
        self.assertEqual(cross["premises"], [CROSS])
        self.assertEqual([(e["document"], e["locator"]) for e in graph[CROSS]], [
            ("Cyril12", "Twelve Anathemas, 12"),
            ("Leo28", "Letter 28 to Flavian, V, opening paragraph"),
        ])
        trees = report["signs"][HUMAN]["proofs"]
        self.assertEqual([t["choice"] for t in trees], [0, 1, 2, 2])
        self.assertEqual([t["premises"][0]["choice"] for t in trees[2:]], [0, 1])
        self.assertEqual(close(BOOKS)[HUMAN].origin, "Cyril12 · Twelve Anathemas, 12")
        self.assertNotIn("god(word)", graph)

    def test_nested_choices_multiply_and_limits_are_exact(self):
        title = "theotokos(mary)"
        docs = ("431", "1994")
        report = self.api.explore(title, docs, limit=5)
        side = report["signs"][title]
        self.assertFalse(side["truncated"])
        direct, *derived = side["proofs"]
        self.assertEqual(direct["premises"], [])
        self.assertEqual([(a["choice"], b["choice"]) for a, b in
                          (t["premises"] for t in derived)], [(0, 0), (0, 1), (1, 0), (1, 1)])
        self.assertEqual(len(derived[-1]["premises"][0]["premises"]), 2)
        small = self.api.explore(title, docs, limit=2)
        self.assertEqual(small["graph"], report["graph"])
        self.assertTrue(small["signs"][title]["truncated"])
        self.assertEqual(small["signs"][title]["proofs"], side["proofs"][:2])

    def test_conflict_and_independent_budgets(self):
        p = "priorabsence(word)"
        docs = ("325", "Arius")
        result = self.api.explore(flip(p), docs, {p: "A, turn 2"}, limit=1)
        self.assertEqual(result["status"], "both")
        for claim, code in [(p, "Arius"), (flip(p), "325")]:
            self.assertEqual(result["graph"][claim][0]["document"], code)
            self.assertEqual(len(result["signs"][claim]["proofs"]), 1)
            self.assertEqual(result["signs"][claim]["truncated"], claim == p)
        self.assertEqual(result["graph"][p][1]["local"], "A, turn 2")
        self.assertEqual(self.api.explore("fusion", docs)["graph"], {})
        shared = "begotten(word,father)"
        origins = []
        for order in (docs, docs[::-1]):
            origins.append(close(order)[shared].origin)
            graph = self.api.build_graph(order)
            self.assertEqual([e["document"] for e in graph[shared]], list(order))
            self.assertEqual(status(graph, p), "both")
        self.assertNotEqual(*origins)

    def test_graph_matches_closure_and_all_enabled_rules(self):
        all_premises = {p: "trial" for rule in RULES.values() for p in rule.premises}
        contexts = [((), {}), (tuple(DOCS), {}), ((), all_premises)]
        contexts.extend(((code,), {}) for code in DOCS)
        contexts.extend((docs, dict.fromkeys(local, "trial")) for docs, local, *_ in examples())
        for docs, local in contexts:
            graph = self.api.build_graph(docs, local)
            known = close(docs, local)
            self.assertEqual(set(graph), set(known))
            seen = set()
            for claim, alternatives in graph.items():
                self.assertTrue(alternatives)
                for edge in alternatives:
                    self.assertTrue(seen.issuperset(edge.get("premises", [])))
                seen.add(claim)
                self.assertEqual([(e["document"], e["locator"]) for e in alternatives
                                  if "document" in e],
                                 [(d, DOCS[d].claims[claim]) for d in docs if claim in DOCS[d].claims])
                self.assertEqual([(e["rule"], e["premises"]) for e in alternatives if "rule" in e],
                                 [(k, list(r.premises)) for k, r in RULES.items()
                                  if r.conclusion == claim and all(p in known for p in r.premises)])

    def test_cli_utf8_and_signed_queries(self):
        args = ("-B", "-m", "casaubon.provenance")
        with patch.dict(os.environ, PYTHONIOENCODING="ascii"):
            text = invoke(*args, "325", "Arius", "priorabsence(word)")
            self.assertIn("Closing anathemas §2", text)
            self.assertIn("BOTH", text)
        result = json.loads(invoke(*args, "none", "!union", "--local", "union", "--json"))
        self.assertEqual(result["status"], "opposed")
        self.assertEqual(result["graph"]["union"], [{"local": "command line"}])
        result = self.api.explore(HUMAN, ("Nestorius",))
        self.assertEqual(result["status"], "open")
        for p in (HUMAN, flip(HUMAN)):
            self.assertEqual(result["signs"][p], {"proofs": [], "truncated": False})

    def test_cli_and_validation(self):
        args = ("-B", "-m", "casaubon.provenance", *BOOKS, HUMAN, "--limit", "1")
        text = invoke(*args)
        self.assertEqual(text, invoke(*args))
        for part in ("SUPPORTED", "TRUNCATED", "Letter 28 to Flavian", "passion", "cross"):
            self.assertIn(part, text)
        raw = invoke(*args, "--json")
        self.assertEqual(raw, invoke(*args, "--json"))
        self.assertEqual(json.loads(raw), self.api.explore(HUMAN, BOOKS, limit=1))
        for value in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                self.api.explore(HUMAN, BOOKS, limit=value)
        for tail in [("none", HUMAN, "--limit", "0"), ("missing", HUMAN),
                     ("431", "suffered(divine,human)"), ("none", HUMAN, "--local", "god(icon)")]:
            error = invoke(*args[:3], *tail, ok=False)
            self.assertNotIn("Traceback", error)
        with self.assertRaises(ValueError):
            self.api.build_graph((), {"god( word )": "trial"})
