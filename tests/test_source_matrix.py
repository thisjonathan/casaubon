import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import compare
from casaubon.registry import DOCS, ROOT, Document
from casaubon.terms import SortError


class SourceMatrixTests(unittest.TestCase):
    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-m", "casaubon.compare", *args],
                              cwd=ROOT, capture_output=True, encoding="utf-8")

    def test_signed_rows_and_repeated_selectors(self):
        self.assertTrue(hasattr(compare, "matrix"))
        docs = ["Arius", "325", "381", "Arius"]
        p = "priorabsence(word)"
        claims = ["!" + p, p, "!priorabsence( word )"]
        result = compare.matrix(docs, claims)
        negative = {"claim": "!" + p, "statuses": ["opposed", "supported", "open", "opposed"],
                    "pooled": "both"}
        positive = {"claim": p, "statuses": ["supported", "opposed", "open", "supported"],
                    "pooled": "both"}
        self.assertEqual(result, {"documents": docs, "rows": [negative, positive, negative]})
        args = ["--matrix", *docs, "--claim", claims[0], "--claim", p, "--claim", claims[2]]
        report = self.cli(*args)
        self.assertEqual(report.returncode, 0, report.stderr)
        self.assertEqual([line.split() for line in report.stdout.splitlines()], [
            ["Claim", *docs, "POOLED"],
            ["!" + p, "OPPOSED", "SUPPORTED", "OPEN", "OPPOSED", "BOTH"],
            [p, "SUPPORTED", "OPPOSED", "OPEN", "SUPPORTED", "BOTH"],
            ["!" + p, "OPPOSED", "SUPPORTED", "OPEN", "OPPOSED", "BOTH"],
        ])
        payload = self.cli("--json", *args)
        self.assertEqual(payload.returncode, 0, payload.stderr)
        self.assertEqual(json.loads(payload.stdout), result)

    def test_shared_support_and_distributed_premises(self):
        self.assertTrue(hasattr(compare, "matrix"))
        shared = compare.matrix(["Quicumque", "Augustine5"], ["proceeds(spirit,word)"])
        self.assertEqual(shared["rows"][0]["statuses"], ["supported", "supported"])
        # Hypothetical grants from the case 10 supposition, split across three columns.
        grants = ["born(child,mary,human)", "god(word)", "sameperson(child,word)"]
        trials = {key: Document("Trial", "", {p: "supposition"}, "10-premises")
                  for key, p in zip(("A", "B", "C"), grants)}
        with patch.dict(DOCS, trials):
            result = compare.matrix(["A", "B", "C"], ["theotokos(mary)"])
            self.assertEqual(result["rows"], [{"claim": "theotokos(mary)",
                                                "statuses": ["open"] * 3, "pooled": "supported"}])
            self.assertEqual(compare.matrix(["A", "B"], ["theotokos(mary)"])["rows"][0]["pooled"],
                             "open")

    def test_matrix_phrase_needs_an_explicit_formula(self):
        with self.assertRaises(SortError) as failure:
            compare.matrix(["681"], ["union", "one will"])
        error = failure.exception
        self.assertEqual((error.code, error.value), ("syntax", "one will"))
        report = self.cli("--matrix", "681", "--claim", "union", "--claim", "one will")
        self.assertEqual(report.returncode, 2)
        self.assertEqual(report.stdout, "")
        self.assertNotIn("Traceback", report.stderr)
        for message in (str(error), report.stderr):
            with self.subTest(message=message):
                self.assertIn("matrix claim 2", message.lower())
                self.assertIn("explicit signed formula", message.lower())
                self.assertNotIn("registered phrase", message.lower())

    def test_matrix_term_diagnostic_stays_on_one_line(self):
        claim = "god(a\nb)"
        with self.assertRaises(SortError) as failure:
            compare.matrix(["681"], [claim])
        error = failure.exception
        self.assertEqual((error.code, error.head, error.position, error.expected,
                          error.actual, error.value),
                         ("unknown_term", "god", 1, "Person", None, "a\nb"))
        self.assertIn("a\nb", str(error))
        self.assertEqual(error.diagnostic().splitlines(), [error.diagnostic()])
        self.assertIn(r"god argument 1 needs Person, got a\nb", error.diagnostic())
        for flags in ((), ("--json",)):
            with self.subTest(flags=flags):
                report = self.cli("--matrix", "681", "--claim", claim, *flags)
                self.assertEqual(report.returncode, 2)
                self.assertEqual(report.stdout, "")
                self.assertNotIn("Traceback", report.stderr)
                detail = report.stderr.split("error: ", 1)[-1].splitlines()
                self.assertEqual(detail, [error.diagnostic()])
                self.assertIn("matrix claim 1", detail[0].lower())
                self.assertIn(r"god argument 1 needs Person, got a\nb", detail[0])

    def test_single_claim_recovery_keeps_the_council_fixed(self):
        with self.assertRaisesRegex(ValueError, "Unknown document 'missing'"):
            compare.matrix(["681", "missing"], ["one will"])
        with self.assertRaises(ValueError) as failure:
            compare.matrix(["681"], ["one will"])
        message = str(failure.exception)
        personal = "count(personalwills,one)"
        expected = {"documents": ["681"], "rows": [
            {"claim": personal, "statuses": ["open"], "pooled": "open"},
        ]}
        self.assertEqual(compare.matrix(["681"], [personal]), expected)
        for flags in ((), ("--json",)):
            with self.subTest(flags=flags):
                bad = self.cli("--matrix", "681", "missing", "--claim", "one will", *flags)
                self.assertEqual((bad.returncode, bad.stdout), (2, ""))
                self.assertIn("Unknown document 'missing'", bad.stderr)
                self.assertNotIn("Matrix claim", bad.stderr)

                phrase = self.cli("--matrix", "681", "--claim", "one will", *flags)
                self.assertEqual((phrase.returncode, phrase.stdout), (2, ""))
                self.assertEqual(phrase.stderr.split("error: ", 1)[-1].splitlines(), [message])
                self.assertIn("Matrix claim 1 requires an explicit signed formula", message)
                self.assertNotIn("registered phrase", message.lower())

                recovered = self.cli("--matrix", "681", "--claim", personal, *flags)
                self.assertEqual((recovered.returncode, recovered.stderr), (0, ""))
                if flags:
                    self.assertEqual(json.loads(recovered.stdout), expected)
                else:
                    self.assertEqual([line.split() for line in recovered.stdout.splitlines()],
                                     [["Claim", "681", "POOLED"], [personal, "OPEN", "OPEN"]])
                self.assertIn("typed arguments", message)
                self.assertIn("optional leading '!'", message)

    def test_matrix_document_error_precedes_claim_and_recovery(self):
        with self.assertRaisesRegex(ValueError, "Unknown document 'missing'"):
            compare.matrix(["681", "missing"], ["union", "one will"])
        report = self.cli("--matrix", "681", "missing", "--claim", "union",
                          "--claim", "one will", "--json")
        self.assertEqual(report.returncode, 2)
        self.assertEqual(report.stdout, "")
        self.assertIn("Unknown document 'missing'", report.stderr)
        self.assertNotIn("matrix claim", report.stderr.lower())
        self.assertNotIn("Traceback", report.stderr)

        natural, personal = "count(naturalwills,one)", "count(personalwills,one)"
        expected = {"documents": ["681", "2014"], "rows": [
            {"claim": natural, "statuses": ["opposed", "opposed"], "pooled": "opposed"},
            {"claim": personal, "statuses": ["open", "supported"], "pooled": "supported"},
        ]}
        self.assertEqual(compare.matrix(["681", "2014"], [natural, personal]), expected)
        report = self.cli("--matrix", "681", "2014", "--claim", natural,
                          "--claim", personal, "--json")
        self.assertEqual(report.returncode, 0, report.stderr)
        self.assertEqual(report.stderr, "")
        self.assertEqual(json.loads(report.stdout), expected)

    def test_invalid_selection_has_no_partial_output(self):
        self.assertTrue(hasattr(compare, "matrix"))
        for docs, claims in [([], ["union"]), (["325"], []), (["missing"], ["union"]),
                             (["325"], ["union", "god(icon)"]), (["325"], ["one will"])]:
            with self.subTest(docs=docs, claims=claims), self.assertRaises(ValueError):
                compare.matrix(docs, claims)
        for args in [("--matrix", "325"), ("325", "Arius", "--claim", "union"),
                     ("--matrix", "325", "--claim", "union", "--claim", "god(icon)")]:
            report = self.cli(*args)
            self.assertEqual(report.returncode, 2)
            self.assertEqual(report.stdout, "")
            self.assertNotIn("Traceback", report.stderr)
