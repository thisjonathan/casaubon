"""Check visible registry labels independently of their raw fragment inputs."""
from dataclasses import replace
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import unittest
from unittest.mock import patch


def displayed(label):
    # Decode the Markdown punctuation escapes used by these fixtures.
    return unescape(re.sub(r"\\([\\*])", r"\1", label))


class InvisibleLabelTests(unittest.TestCase):
    def test_zero_width_space_and_literal_spelling_in_both_orders(self):
        root = Path(__file__).resolve().parents[1]
        for path in ("casaubon/index.py", "casaubon/registry.py", "tests/test_source_index.py"):
            self.assertTrue((root / path).is_file(), path)
        from casaubon import index, registry
        from tests import test_source_index
        self.assertTrue(callable(getattr(index, "render", None)))
        self.assertTrue(callable(getattr(test_source_index, "sections", None)))
        self.assertIn("325", getattr(registry, "DOCS", {}))
        doc = registry.DOCS["325"]
        for tail, visible, slug in (("\u200b", r"\u200b", "text"),
                                    (r"\u200b", r"\\u200b", "u200b")):
            names = {"Profession §1": "*", "Closing anathemas §2": "*" + tail}
            claims = {grant: names[loc] for grant, loc in doc.claims.items()}
            expected = {"*": "*", "*" + tail: "*" + visible}
            for reverse in (False, True):
                with self.subTest(tail=tail, reverse=reverse):
                    order = dict(reversed(list(claims.items()))) if reverse else claims
                    trial = replace(doc, title=tail, claims=order)
                    with patch.dict(registry.DOCS, {"325": trial}):
                        blocks = test_source_index.sections(index.render())
                    document = blocks["ref-doc-325"]
                    title = displayed(document.splitlines()[0].partition(" · ")[2])
                    self.assertTrue(title.replace("\u200b", "").strip())
                    self.assertEqual(title, visible)
                    links = re.findall(r"\[([^]]*)\]\(#(ref-passage-325-[^)]+)\)", document)
                    locators = list(dict.fromkeys(order.values()))
                    self.assertEqual(len(links), len(locators))
                    for loc, (label, target) in zip(locators, links):
                        suffix = sha256(loc.encode("utf-8")).hexdigest()[:12]
                        self.assertEqual(target, f"ref-passage-325-{'text' if loc == '*' else slug}-{suffix}")
                        self.assertTrue(label.startswith(r"\*"))
                        self.assertEqual(displayed(label), expected[loc])
                        heading, body = blocks[target].split("\n", 1)
                        self.assertEqual(heading, "#### " + label)
                        rows = re.findall(r"^- \[`([^`]+)`\].*?\[Claim\]\(#([^)]+)\)", body, re.M)
                        self.assertCountEqual([g for g, _ in rows],
                                              [g for g, name in claims.items() if name == loc])
                        for grant, claim in rows:
                            self.assertTrue(blocks[claim].startswith(f"### `{grant}`\n"))
                            self.assertIn(f"[`325` · {label}](#{target})", blocks[claim])
