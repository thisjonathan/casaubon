"""Check the guide's bounded comparison against Cyril's first proof."""
from contextlib import redirect_stdout
from io import StringIO
import json
import shlex
import unittest

from casaubon.corpus import RULES
from casaubon.dialogue import close, status
from casaubon.provenance import main
from casaubon.registry import ROOT


class ProvenanceGuideTests(unittest.TestCase):
    def test_cyril_alone_has_a_second_ground_at_the_same_locator(self):
        page = ROOT / "docs/provenance/README.md"
        self.assertTrue(page.is_file())
        query = "suffered(word,human)"
        premise = "crucified(word,human)"
        known = close(("Cyril12",))
        self.assertEqual(known[query].premises, ())
        self.assertEqual(known[query].origin, known[premise].origin)
        self.assertEqual((RULES["cross"].premises, RULES["cross"].conclusion),
                         ((premise,), query))

        # Read argument lists as data. Only the explorer's parser sees them.
        reports = {}
        for line in page.read_text(encoding="utf-8").splitlines():
            if " -m casaubon.provenance " not in line:
                continue
            args = shlex.split(line.split(" -m casaubon.provenance ", 1)[1])
            if args[:2] != ["Cyril12", query] or "--limit" not in args:
                continue
            output = StringIO()
            with redirect_stdout(output):
                main([*args, "--json"])
            report = json.loads(output.getvalue())
            reports[report["limit"]] = report

        self.assertIn(1, reports)
        self.assertIn(2, reports)
        small, full = reports[1], reports[2]
        self.assertEqual(small["graph"], full["graph"])
        for report in (small, full):
            self.assertEqual(report["status"], status(known, query))
            self.assertEqual(report["signs"]["!" + query], {"proofs": [], "truncated": False})
        direct, inferred = full["signs"][query]["proofs"]
        self.assertFalse(full["signs"][query]["truncated"])
        self.assertEqual(small["signs"][query], {"proofs": [direct], "truncated": True})
        self.assertEqual(full["graph"][query][inferred["choice"]]["rule"], "cross")
        child, = inferred["premises"]
        self.assertEqual(child["claim"], premise)
        for leaf in (direct, child):
            step = full["graph"][leaf["claim"]][leaf["choice"]]
            self.assertEqual(f"{step['document']} · {step['locator']}", known[query].origin)
        self.assertIn("comparison", full)
        self.assertEqual([(row["path"], row["relation"]) for row in full["comparison"]["rows"]],
                         [([], "first difference"), ([0], "right only")])
