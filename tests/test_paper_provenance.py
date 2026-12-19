"""Trace the provenance study's two crucifixion witnesses to their grants."""
from contextlib import redirect_stdout
from io import StringIO
import json
import re
import unittest

from casaubon.provenance import compare_proofs, explore, main, proof_counts
from casaubon.registry import DOCS, ROOT


class ProvenanceStudyTests(unittest.TestCase):
    def test_hypothetical_suffering_stays_local(self):
        page = ROOT / "docs/provenance/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8").splitlines()
        question = "suffered(word,human)"
        self.assertEqual(set(DOCS["Leo28"].claims), {"crucified(word,human)"})
        for docs, baseline in ((("Leo28",), 1), (("Cyril12", "Leo28", "431"), 4)):
            with self.subTest(docs=docs):
                command = f"python3.12 -B -m casaubon.provenance {' '.join(docs)}"
                self.assertIn(f"{command} '{question}' --local '{question}'", guide)
                output = StringIO()
                with redirect_stdout(output):
                    main([*docs, question, "--local", question, "--json"])
                trial = json.loads(output.getvalue())
                original = explore(question, docs)
                for report, count in ((trial, baseline + 1), (original, baseline)):
                    self.assertEqual(report["status"], "supported")
                    self.assertEqual(proof_counts(report), {question: count, "!" + question: 0})
                steps = trial["graph"][question]
                direct = [steps[t["choice"]] for t in trial["signs"][question]["proofs"]
                          if not t["premises"]]
                local = {"local": "command line"}
                self.assertIn(local, direct)
                self.assertEqual([s for s in steps if s != local], original["graph"][question])

    def test_cross_witnesses_and_withholding_leos_grant(self):
        page = ROOT / "docs/provenance/README.md"
        catalog = ROOT / "sources/catalog.json"
        self.assertTrue(page.is_file())
        self.assertTrue(catalog.is_file())
        guide = page.read_text(encoding="utf-8")
        lines = catalog.read_text(encoding="utf-8").splitlines()
        question = "suffered(word,human)"
        premise = "crucified(word,human)"
        witnesses = []
        for pid, key, grants in (
            ("cyril-cross", "Cyril12", {question, premise}),
            ("leo-cross", "Leo28", {premise}),
        ):
            link = re.search(
                rf"\[{pid}\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide
            )
            self.assertIsNotNone(link, pid)
            start, end = map(int, link.groups())
            record = json.loads("\n".join(lines[start - 1:end]).rstrip(","))
            self.assertEqual((record["id"], record["document"]), (pid, key))
            self.assertEqual(set(record["grants"]), grants)
            self.assertEqual(set(DOCS[key].claims), grants)
            witnesses.append(record["document"])

        pool = explore(question, (*witnesses, "431"), limit=4)
        self.assertEqual(pool["status"], "supported")
        self.assertEqual(proof_counts(pool), {question: 4, "!" + question: 0})
        root, split = compare_proofs(pool, question, 2, 3)["rows"]
        self.assertEqual(root["relation"], "same rule")
        self.assertEqual(pool["graph"][question][root["left"]]["rule"], "cross")
        self.assertEqual((split["path"], split["claim"]), ([0], premise))
        self.assertEqual([pool["graph"][premise][split[side]]["document"]
                          for side in ("left", "right")], witnesses)

        # Removing Leo's only grant leaves Cyril's use of cross intact.
        reduced = explore(question, ("Cyril12", "431"))
        self.assertEqual(reduced["status"], "supported")
        self.assertEqual(proof_counts(reduced), {question: 3, "!" + question: 0})
        self.assertEqual([s["document"] for s in reduced["graph"][premise]], ["Cyril12"])
        self.assertEqual(explore(question, ("Leo28",))["status"], "supported")
        self.assertEqual(explore(question)["status"], "open")
