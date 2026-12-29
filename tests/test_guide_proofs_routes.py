"""Follow the proof guide from Gregory's clause to the two sides of the trial."""
from pathlib import Path
import re
import unittest

from casaubon import dialogue


GUIDE = Path(__file__).resolve().parents[1] / "docs/laws/README.md"


class ProofGuideTests(unittest.TestCase):
    def test_gregory_trial_and_proof(self):
        self.assertTrue(GUIDE.is_file())
        links = re.findall(r"\]\(([^)#]+)(?:#([^)]+))?\)", GUIDE.read_text(encoding="utf-8"))
        for guide in ("Healing", "KnowledgeOrder", "Conversation", "Patterns", "Fourfold", "Origins"):
            path = GUIDE.with_name(guide + ".md")
            self.assertTrue(path.is_file(), path)
            self.assertTrue(any((GUIDE.parent / p).resolve() == path for p, _ in links), guide)

        def excerpt(target, *markers):
            path = (GUIDE.parent / target).resolve()
            self.assertTrue(path.is_file(), path)
            lines = path.read_text(encoding="utf-8").splitlines()
            for link, fragment in links:
                if (GUIDE.parent / link).resolve() != path:
                    continue
                span = re.fullmatch(r"L(\d+)-L(\d+)", fragment)
                if span:
                    first, last = map(int, span.groups())
                    self.assertTrue(1 <= first <= last <= len(lines), link)
                    selection = lines[first - 1:last]
                    content = " ".join(" ".join(selection).split())
                    if all(marker in content for marker in markers):
                        return selection
            self.fail(f"No linked passage in {target} covering {markers}")

        maxim, healing, objection = "requires(intellect)", "healed(intellect)", "!mind(word)"
        excerpt("../../sources/catalog.json", "gregory-healing", "Gregory101", maxim)
        moves = excerpt("../../sources/12-gregory/dialogue.txt", "Reader - mind(word)")
        session = dialogue.run(moves, quiet=True)
        answers = [row[:4] for row in session.samples]
        self.assertIn(((), (maxim, healing), "mind(word)", "open"), answers)
        self.assertIn(((), (maxim, healing, objection), healing, "both"), answers)
        self.assertIn(((), (maxim, healing), healing, "supported"), answers)
        excerpt("../../agda/Councils.agda", "rule-healing", "p-requires t-intellect",
                "deny (p-mind t-word)", "deny (p-healed t-intellect)")
        excerpt("../../agda/Healing.agda", "conflict : Status Trial healing both",
                "given (keep hope)", "rule-healing (given (keep premise)) (given denyMind)")
