"""Directional controls in certificate provenance."""
from dataclasses import replace
import unittest
from unittest.mock import patch

from casaubon import certify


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

    def test_bidi_controls_in_provenance(self):
        controls = "\u061c\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069"
        escaped = "".join(f"\\u{ord(c):04X}" for c in controls)
        text = f"  λόγος\t\r\nvoluntās\u2028{controls}12  "
        visible = f"λόγος voluntās {escaped}12"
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
        for control in controls:
            self.assertNotIn(control, source + kernel)
