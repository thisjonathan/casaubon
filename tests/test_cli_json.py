"""Exercise the versioned CLI over real stdout and stderr."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from casaubon import certify, dialogue
from casaubon.registry import CASES, DOCS, ROOT


class JsonTests(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run(
            [sys.executable, "-B", "-m", "casaubon", *args], cwd=ROOT,
            capture_output=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "ascii"},
        )

    def read(self, command, *args):
        result = self.invoke(command, "--json", *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        data = json.loads(result.stdout)
        self.assertEqual(data["version"], 1)
        self.assertEqual(data["command"], command)
        return data

    def assert_error(self, *args):
        result = self.invoke(*args, "--json")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)
        self.assertNotIn("unrecognized arguments", result.stderr)

    def test_registry_and_passages(self):
        self.assertEqual(self.read("list")["cases"], [
            {"number": c.number, "name": c.name, "question": c.question,
             "documents": list(c.books)} for c in CASES.values()
        ])
        for key, doc in DOCS.items():
            with self.subTest(key=key):
                data = self.read("source", key)
                self.assertEqual((data["document"], data["case"], data["title"], data["url"]),
                                 (key, doc.case, doc.title, doc.url))
                self.assertEqual(data["path"], f"sources/{doc.case}/case.json")
                self.assertIsNone(data["query"])
                self.assertIsNone(data["verdict"])
                self.assertEqual(data["blocked"], [])
                self.assertEqual(data["passages"], [
                    {"locator": loc, "grants": [p for p, anchor in doc.claims.items() if anchor == loc]}
                    for loc in dict.fromkeys(doc.claims.values())
                ])
                self.assertEqual([p["claim"] for p in data["proofs"]],
                                 [p for p in dialogue.close([key]) if p not in doc.claims])

    def test_signed_proofs_and_blocked_rules(self):
        def check_tree(node, proof):
            self.assertEqual((node["claim"], node["origin"]), (proof.claim, proof.origin))
            for child, premise in zip(node["premises"], proof.premises, strict=True):
                check_tree(child, premise)

        for key, query in [("431", "theotokos(mary)"), ("431", "!theotokos(mary)"),
                           ("681", " count(naturalwills, one) "), ("681", "!opposition"),
                           ("Nestorius", "!theotokos(mary)"), ("431", "proceeds(spirit,word)"),
                           ("681", "created(word)")]:
            with self.subTest(key=key, query=query):
                data = self.read("source", key, query)
                known = dialogue.close([key])
                p = dialogue.typed(query)
                signs = (p, dialogue.flip(p))
                self.assertEqual(data["query"], p)
                self.assertEqual(data["verdict"], dialogue.status(known, p))
                expected = [known[q] for q in signs if q in known]
                for node, proof in zip(data["proofs"], expected, strict=True):
                    check_tree(node, proof)
                self.assertEqual(data["blocked"], [] if expected else [
                    {"rule": name, "conclusion": r.conclusion,
                     "missing": [q for q in r.premises if q not in known]}
                    for name, r in dialogue.RULES.items() if r.conclusion in signs
                ])

    def test_replay_order_and_status(self):
        data = self.read("run", "all")
        self.assertEqual(data["cases"], [case.name for case in CASES.values()])
        for row, sample in zip(data["samples"], dialogue.examples(), strict=True):
            docs, local, query, verdict, provenance = sample
            self.assertEqual(row, dict(documents=list(docs), local=list(local), query=query,
                                       verdict=verdict, provenance=provenance))
            known = dialogue.close(docs, dict.fromkeys(local, "local"))
            self.assertEqual(dialogue.status(known, query), verdict)

    def test_quiet_and_emit(self):
        args = ("10", "wills", "10")
        data = self.read("run", *args)
        self.assertEqual(data["cases"], ["10-premises", "07-wills", "10-premises"])
        self.assertEqual(self.read("run", *args, "--quiet"), data)
        samples = [s for n in ("10", "07", "10")
                   for s in dialogue.replay(CASES[n].path, quiet=True).samples]
        with TemporaryDirectory() as folder:
            for module, flags in [("Trial", []), ("Quiet", ["--quiet"])]:
                path = Path(folder) / (module + ".agda")
                options = [*args, *flags, "--emit", str(path)]
                self.assertEqual(self.read("run", *options), data)
                self.assert_error("run", *options)
                self.assertEqual(path.read_text(encoding="utf-8"), certify.sessions(samples, module))

    def test_errors(self):
        for args in [("source", "absent"), ("source", "431", "mind(icon)"),
                     ("run", "07", "absent"), ("run", "07", "--emit", "bad.txt")]:
            with self.subTest(args=args):
                self.assert_error(*args)
