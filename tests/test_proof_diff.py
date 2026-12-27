import inspect
import json
import subprocess
import sys
import unittest

from casaubon import compare, dialogue
from casaubon.registry import DOCS, ROOT


class ProofDiffTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(compare, "proof_diff"))
        self.diff = compare.proof_diff

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-m", "casaubon.compare",
                               "--proof-diff", *args], cwd=ROOT,
                              capture_output=True, encoding="utf-8")

    def test_case_13(self):
        args = ("Quicumque", "Augustine5", "proceeds(spirit, word)")
        default = compare.compare(*args)
        result = self.diff(*args)
        claim = "proceeds(spirit,word)"
        self.assertEqual(result["query"], claim)
        self.assertEqual([r["claim"] for r in result["rows"]], [claim])
        row = result["rows"][0]
        for side, kind in (("left", "direct"), ("right", "derived")):
            self.assertEqual(row[side]["kind"], kind)
            self.assertEqual(row[side]["status"], default["query"][side])
            self.assertEqual(row[side]["steps"][0], {"claim": claim, **default[side][claim]})
        self.assertEqual(row["right"]["steps"][1]["claim"], "jointorigin(spirit,father,word)")
        report = self.cli(*args)
        self.assertEqual(report.returncode, 0, report.stderr)
        for part in ("direct", "derived", "SUPPORTED", "Quicumque · Latin version",
                     "jointson ·", "Augustine5 · V.14.15"):
            self.assertIn(part, report.stdout)
        self.assertNotIn("jointfather", report.stdout)
        self.assertEqual(json.loads(self.cli(*args, "--json").stdout), result)

    def test_direct_origins_on_selected_steps(self):
        self.assertIn("direct_origins", inspect.signature(self.diff).parameters)
        left = dialogue.Speaker(books=("John1526", "Quicumque", "John1526"))
        args = (left, "Augustine5", "proceeds(spirit, father)")
        default = self.diff(*args)
        enriched = self.diff(*args, direct_origins=True)
        row, = enriched["rows"]
        direct, = row["left"]["steps"]
        rule, premise = row["right"]["steps"]
        self.assertTrue(direct["origin"].startswith("John1526 · "))
        self.assertNotIn("direct_origins", rule)
        for step, keys in ((direct, ["John1526", "Quicumque"]), (premise, ["Augustine5"])):
            self.assertEqual(step.pop("direct_origins"), [
                {"document": key, "locator": DOCS[key].claims[step["claim"]], "url": DOCS[key].url}
                for key in keys
            ])
        self.assertEqual(enriched, default)

    def test_local_denial_has_no_document_origins(self):
        self.assertIn("direct_origins", inspect.signature(self.diff).parameters)
        claim = "!count(naturalwills,one)"
        trial = dialogue.Speaker(claims={claim: "trial", claim[1:]: "other"})
        row, = self.diff("681", trial, direct_origins=True)["rows"]
        self.assertEqual(row["claim"], claim)
        self.assertEqual(row["right"]["status"], "both")
        self.assertEqual(row["right"]["steps"][0]["direct_origins"], [])

    def test_document_pairs_against_original_grants(self):
        known = {key: set(dialogue.close((key,))) for key in DOCS}
        for a in DOCS:
            for b in DOCS:
                expected = sorted((known[a] & known[b]) &
                                  (DOCS[a].claims.keys() ^ DOCS[b].claims.keys()))
                self.assertEqual([r["claim"] for r in self.diff(a, b)["rows"]], expected, (a, b))

    def test_signed_local_and_multiple_steps(self):
        p = "!count(naturalwills,one)"
        trial = dialogue.Speaker(claims={p: "trial · A", p[1:]: "trial · B"})
        row, = self.diff("681", trial, p)["rows"]
        self.assertEqual((row["left"]["status"], row["right"]["status"]), ("supported", "both"))
        self.assertEqual(row["right"]["kind"], "direct")
        self.assertEqual(self.diff("681", trial, p[1:])["rows"], [])
        trial = dialogue.Speaker(claims={"theotokos(mary)": "trial"})
        row, = self.diff(trial, "431")["rows"]
        steps = row["right"]["steps"]
        self.assertEqual([s["origin"].split(" · ")[0] for s in steps],
                         ["title", "birth", "431", "431", "431"])

    def test_books_iterator_survives_validation(self):
        class SharedCursor(tuple):
            def __init__(self, keys):
                self.cursor = super().__iter__()

            def __iter__(self):
                return self.cursor

        class CursorTuple(SharedCursor):
            def __iter__(self):
                return self

            def __next__(self):
                return next(self.cursor)

        for factory in (iter, CursorTuple, SharedCursor):
            for query in (None, "god(icon)"):
                for side in ("left", "right"):
                    with self.subTest(factory=factory, query=query, side=side):
                        books = factory(["John1526"])
                        speaker = dialogue.Speaker(books=books)
                        args = (speaker, "Augustine5") if side == "left" else ("Augustine5", speaker)
                        with self.assertRaisesRegex(ValueError, rf"{side}.*Speaker\.books.*tuple"):
                            self.diff(*args, query)
                        self.assertEqual(next(iter(books), None), "John1526")

        left = dialogue.Speaker(books=("John1526",))
        recovered = self.diff(left, "Augustine5")
        self.assertEqual(recovered["documents"]["left"], ["John1526"])
        self.assertEqual(recovered, self.diff("John1526", "Augustine5"))
        self.assertEqual([r["claim"] for r in recovered["rows"]], ["proceeds(spirit,father)"])
        row = recovered["rows"][0]
        self.assertEqual((row["left"]["kind"], row["right"]["kind"]), ("direct", "derived"))
        self.assertTrue(row["right"]["steps"][0]["origin"].startswith("jointfather · "))

        reverse = self.diff("Augustine5", left)
        self.assertEqual(reverse["documents"]["right"], ["John1526"])
        self.assertEqual(reverse["rows"], [
            {"claim": row["claim"], "left": row["right"], "right": row["left"]}
        ])

    def test_invalid_comparison_sides(self):
        for side in (["John1526"], None):
            with self.subTest(side=side):
                with self.assertRaises((ValueError, AttributeError)) as caught:
                    self.diff("Augustine5", side)
                self.assertIsInstance(caught.exception, ValueError)
                self.assertRegex(str(caught.exception), "right.*document key.*Speaker")
        with self.assertRaisesRegex(ValueError, r"left.*Speaker\.books.*tuple"):
            self.diff(dialogue.Speaker(books="John1526"), "Augustine5")

    def test_empty_and_invalid(self):
        self.assertEqual(self.diff("John1526", "Quicumque")["rows"], [])
        for args in [("325", "Arius", "god(icon)"), ("--matrix", "325", "--claim", "union")]:
            report = self.cli(*args)
            self.assertEqual(report.returncode, 2)
            self.assertEqual(report.stdout, "")
            self.assertNotIn("Traceback", report.stderr)
