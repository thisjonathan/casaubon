"""Trace the two signs of prior absence through the guide's evidence links."""
from pathlib import Path
import re
import unittest

from casaubon import catalog, certify, dialogue


ROOT = Path(__file__).resolve().parents[1]


class RegenerationGuideTests(unittest.TestCase):
    def test_quoted_claim_from_catalog_to_pooled_certificate(self):
        guide = ROOT / "docs/regeneration/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")

        def excerpts(path):
            lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
            pattern = r"\]\(\.\./\.\./" + re.escape(path) + r"#L(\d+)-L(\d+)\)"
            ranges = re.findall(pattern, text)
            self.assertTrue(ranges, f"Missing evidence link to {path}")
            for first, last in ranges:
                self.assertTrue(1 <= int(first) <= int(last) <= len(lines))
                yield "\n".join(lines[int(first) - 1:int(last)])

        entries = list(excerpts("sources/catalog.json"))
        records = {p.id: p for p in catalog.load()}
        claim = "priorabsence(word)"
        for key, book, sign in (("arius-before", "Arius", claim),
                                ("nicaea-before", "325", "!" + claim)):
            passage = records[key]
            self.assertEqual((passage.document, passage.grants), (book, (sign,)))
            self.assertTrue(any(key in row and passage.excerpt in row and
                                f'"{sign}"' in row for row in entries), key)

        moves = next(excerpts("sources/01-nicaea/dialogue.txt"))
        samples = dialogue.run(moves.splitlines(), quiet=True).samples
        self.assertEqual([(docs, local, verdict) for docs, local, query, verdict, _ in samples
                          if query == claim], [
            (("Arius",), (), "supported"),
            (("325",), (), "opposed"),
            (("Arius", "325"), (), "both"),
        ])

        # Resolve numbered names in the full run, not the shortened exchange.
        _, answers = certify.session_trace(dialogue.examples())
        pooled = next(a for a in answers if a.note == "01-nicaea/dialogue.txt line 11, Reader & Defender")
        self.assertEqual((pooled.query, pooled.verdict), (claim, "both"))
        session = "\n".join(excerpts("agda/Sessions.agda"))
        self.assertIn(f"{pooled.name} = {pooled.left} , {pooled.right}", session)
        kernel = "\n".join(excerpts("agda/Councils.agda"))
        steps = {step.name: step for step in pooled.lemmas}
        for root, book, sign in ((pooled.left, "Arius", "affirm"),
                                 (pooled.right, "325", "deny")):
            constructor = steps[root].constructor
            self.assertIn(f"{constructor} : Γ (book d-{book}) → Derive Γ "
                          f"({sign} (p-priorabsence t-word))", kernel)
            self.assertIn(f"{root} = {constructor} read-{book}", session)

        handwritten = "\n".join(excerpts("agda/Attribution.agda"))
        self.assertIn("quotedAnswer : Status (quoted A) p opposed", handwritten)
        self.assertIn(f"quotedAnswer = missing , {steps[pooled.right].constructor} ", handwritten)
