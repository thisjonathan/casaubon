"""Follow the guide's transcript and proof links for A's natural reading."""
from pathlib import Path
import re
import unittest

from casaubon import certify, dialogue


ROOT = Path(__file__).resolve().parents[1]


class CertificateGuideTests(unittest.TestCase):
    def test_natural_count_from_turn_to_status(self):
        guide = ROOT / "docs/certificates/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")

        def linked_lines(path, marker):
            lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
            pattern = r"\(\.\./\.\./" + re.escape(path) + r"#L(\d+)-L(\d+)\)"
            for first, last in re.findall(pattern, text):
                start, end = int(first), int(last)
                self.assertTrue(1 <= start <= end <= len(lines))
                excerpt = lines[start - 1:end]
                if any(marker in line for line in excerpt):
                    return excerpt
            self.fail(f"No link to {marker} in {path}")

        moves = linked_lines("sources/07-wills/dialogue.txt", "A read will natural")
        session = dialogue.run(moves, quiet=True)
        self.assertEqual([row[:4] for row in session.samples], [
            (("681",), (), "count(naturalwills,one)", "opposed"),
        ])
        self.assertEqual(session.voices["A"].lexicon["will"], "natural")

        # Answer numbers and lemma names belong to the full collection.
        _, answers = certify.session_trace(dialogue.examples())
        answer = next(a for a in answers if a.note == "07-wills/dialogue.txt line 5, A")
        self.assertEqual((answer.documents, answer.assumptions, answer.query, answer.verdict),
                         session.samples[0][:4])
        proof = [line.strip() for line in linked_lines("agda/Sessions.agda", answer.note)]
        self.assertIn(f"module {answer.scope} where", proof)
        for equation in (f"{answer.left} (given ())",
                         f"{answer.name} = {answer.left} , {answer.right}"):
            self.assertIn(equation, proof)
            name = equation.split()[0]
            types = [line for line in proof if line.startswith(f"{name} :")]
            self.assertTrue(types, name)
            self.assertIn(types[0], text)
            self.assertIn(equation, text)
