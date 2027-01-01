"""Check the route from the summary example to its evidence and proofs."""
from pathlib import Path
import re
import unittest

from casaubon import registry, theory


ROOT = Path(__file__).resolve().parents[1]
ESSAY = ROOT / "docs/research/what-survives.md"


class SummaryEvidence(unittest.TestCase):
    def test_birth_on_common_premises(self):
        birth = "born(word,mary,human)"
        grants = {k: set(registry.DOCS[k].claims) for k in ("431", "451", "1994")}
        original = grants["431"]
        self.assertNotIn(birth, original)
        explicit = original | {birth}
        self.assertEqual(theory.closure(original), theory.closure(explicit))
        for key, expected in (("451", (True, True)), ("1994", (False, True))):
            with self.subTest(partner=key):
                self.assertEqual(tuple(birth in theory.closure(record & grants[key])
                                       for record in (original, explicit)), expected)

    def test_recovery_and_comparison_routes(self):
        self.assertTrue(ESSAY.is_file(), ESSAY)
        links = {}
        for href in re.findall(r"\]\(([^)]+)\)", ESSAY.read_text(encoding="utf-8")):
            path, _, anchor = href.partition("#")
            if path.startswith("https://"):
                continue
            target = (ESSAY.parent / path).resolve()
            self.assertTrue(target.is_file(), href)
            links.setdefault(target, []).append(anchor)

        for source in ("sources/catalog.json", "sources/_editions/passages.json",
                       "sources/_editions/alternative.json"):
            self.assertIn(ROOT / source, links)

        # A different theorem in the same module would be misleading.
        for module, declarations in (
            ("Observations", ("criterion", "combine")),
            ("Presentations", ("pool-equivalent", "necessary", "sufficient")),
        ):
            proof = ROOT / "agda" / (module + ".agda")
            lines = proof.read_text(encoding="utf-8").splitlines()
            cited = set()
            for anchor in links.get(proof, []):
                span = re.fullmatch(r"L(\d+)-L(\d+)", anchor)
                if span:
                    start, end = map(int, span.groups())
                    self.assertTrue(1 <= start <= end <= len(lines))
                    cited.update(line.strip().partition(" : ")[0] for line in lines[start-1:end])
            self.assertLessEqual(set(declarations), cited)

        geometry = ESSAY.with_name("agreement-topology.md")
        section = "when-one-triangle-replaces-another"
        self.assertIn(section, links.get(geometry, []))
        headings = re.findall(r"^## (.+)$", geometry.read_text(encoding="utf-8"), re.M)
        self.assertIn(section, [title.lower().replace(" ", "-") for title in headings])
