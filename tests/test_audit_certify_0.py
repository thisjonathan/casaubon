"""Directional controls in certificate provenance."""
from dataclasses import replace
import unittest
from unittest.mock import patch

from casaubon import certify

CONTROLS = "\u061c\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069"


class CertificateComments(unittest.TestCase):
    def test_reduced_directional_note(self):
        note = "\u202e12"
        row = ((), (), "concord", "open", note)
        source, (answer,) = certify.session_trace([row])
        self.assertEqual(answer.note, note)
        self.assertIn(r"  -- \u202E12" + "\n", source)
        self.assertNotIn("\u202e", source)
        self.assertEqual(source.replace(r"\u202E12", ""),
                         certify.sessions([(*row[:4], "")]))

        literal = r"\u202E12"
        other, (trace,) = certify.session_trace([(*row[:4], literal)])
        self.assertEqual(trace.note, literal)
        self.assertNotEqual(source, other)
        self.assertEqual(other, source.replace(r"\u202E12", r"\\u202E12"))

    def test_bidi_controls_in_provenance(self):
        escaped = "".join(f"\\u{ord(c):04X}" for c in CONTROLS)
        text = f"  λόγος\t\r\nvoluntās\u2028{CONTROLS}12  "
        visible = f"λόγος voluntās {escaped}12"
        self.check_provenance(text, visible)

    def test_backslash_runs_in_provenance(self):
        plain = r"λόγος\voluntās \\ \u202e \u2029 \u206A \u202"
        for count in range(5):
            slashes = "\\" * count
            pairs = []
            expected = []
            for control in CONTROLS:
                digits = f"u{ord(control):04X}12"
                pairs.extend((slashes + control + "12", slashes + "\\" + digits))
                expected.extend("\\" * (2 * count + n) + digits for n in (1, 2))
            with self.subTest(count=count):
                text = "\t".join([plain, *pairs])
                self.check_provenance(text, " ".join([plain, *expected]))

    def check_provenance(self, text, visible):
        row = ((), (), "concord", "open", text)
        source, (answer,) = certify.session_trace([row])
        self.assertEqual(answer.note, text)
        self.assertIn(f"  -- {visible}\n", source)

        doc = certify.DOCS["681"]
        rule = certify.RULES["cross"]
        trial = replace(doc, claims={**doc.claims, "concord": "locator " + text})
        with patch.object(certify, "DOCS", {**certify.DOCS, "681": trial}), \
             patch.dict(certify.RULES, cross=replace(rule, reason="reason " + text)):
            kernel = certify.kernel()
        self.assertIn(f"  -- locator {visible}\n", kernel)
        self.assertIn(f"  -- reason {visible}\n", kernel)
        for control in CONTROLS:
            self.assertNotIn(control, source + kernel)
