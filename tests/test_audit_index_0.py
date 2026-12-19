"""Keep distinct registry passages identifiable after Markdown whitespace folding."""
from dataclasses import replace
from pathlib import Path
import re
import unittest
from unittest.mock import patch


class PassageLabelTests(unittest.TestCase):
    def test_colliding_locators_keep_their_grants_in_either_order(self):
        root = Path(__file__).resolve().parents[1]
        for module in ("index", "registry"):
            self.assertTrue((root / "casaubon" / f"{module}.py").is_file(), module)
        from casaubon import index, registry
        self.assertTrue(callable(getattr(index, "render", None)))
        self.assertTrue(hasattr(registry, "DOCS"))
        from tests.test_source_index import sections

        doc = registry.DOCS["325"]
        first = "ref-passage-325-profession-1-59ad4f6a0ab2"
        second = "ref-passage-325-profession-1-0d1494aed223"
        original = "ref-passage-325-closing-anathemas-2-ca6ba0421fa2"
        baseline = sections(index.render())
        self.assertIn(f"[Profession §1](#{first}) · [Closing anathemas §2](#{original})",
                      baseline["ref-doc-325"])
        self.assertTrue(baseline[first].startswith("#### Profession §1\n"))
        self.assertTrue(baseline[original].startswith("#### Closing anathemas §2\n"))

        # Hypothetical locator edit only. Keep the four profession grants together.
        claims = {grant: "Profession §1 " if loc == "Closing anathemas §2" else loc
                  for grant, loc in doc.claims.items()}
        previous = None
        for order in (claims, dict(reversed(list(claims.items())))):
            with patch.dict(registry.DOCS, {"325": replace(doc, claims=order)}):
                blocks = sections(index.render())
            links = re.findall(r"\[([^]]+)\]\(#(ref-passage-325-[^)]+)\)", blocks["ref-doc-325"])
            self.assertEqual([target for _, target in links],
                             [first, second] if previous is None else [second, first])
            self.assertNotEqual(links[0][0], links[1][0])
            labels = {target: label for label, target in links}
            if previous is not None:
                self.assertEqual(labels, previous)
            previous = labels
            for target, old in ((first, first), (second, original)):
                title, body = blocks[target].split("\n", 1)
                self.assertEqual(title, "#### " + labels[target])
                # Includes the exact grants, signed claim links and excerpt links.
                self.assertEqual(body, baseline[old].split("\n", 1)[1])
                for claim in re.findall(r"\[Claim\]\(#([^)]+)\)", body):
                    self.assertIn(f"[`325` · {labels[target]}](#{target})", blocks[claim])
        self.assertEqual(sections(index.render()), baseline)
