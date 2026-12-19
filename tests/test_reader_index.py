"""Check the signed claim entries against the local mappings and rules."""
from dataclasses import replace
import re
import unittest
from unittest.mock import patch

from casaubon import catalog, dialogue, index
from casaubon.registry import DOCS
from tests.test_source_index import sections


class ReaderIndexTests(unittest.TestCase):
    def test_all_claims_and_single_document_routes(self):
        blocks = sections(index.render())
        self.assertIn("ref-signed-claims", blocks.keys())
        entries = {body.splitlines()[0]: body for anchor, body in blocks.items()
                   if anchor.startswith("ref-claim-")}
        grants = {g for doc in DOCS.values() for g in doc.claims}
        rules = dialogue.RULES
        claims = grants | {rule.conclusion for rule in rules.values()}
        self.assertEqual(set(entries), {f"### `{g}`" for g in claims})
        excerpts = catalog.load()
        closures = {k: set(dialogue.close([k])) for k in DOCS}
        for claim in claims:
            direct, routes = entries[f"### `{claim}`"].split("**Possible rules**")
            expected = []
            for key, doc in DOCS.items():
                if claim in doc.claims:
                    locator = doc.claims[claim]
                    expected.append([index.passage_id(key, locator)] + sorted(
                        "ref-excerpt-" + p.id for p in excerpts
                        if p.document == key and claim in p.grants))
            rows = [re.findall(r"\]\(#([^)]+)\)", line)
                    for line in direct.splitlines() if line.startswith("- ")]
            self.assertCountEqual(rows, expected, claim)
            actual = {}
            for name, tail in re.findall(r"^- `(\w+)` (.*)$", routes, re.M):
                actual[name] = re.findall(r"#ref-doc-(\w+)", tail)
            self.assertEqual(actual, {
                name: sorted(k for k, known in closures.items() if known.issuperset(rule.premises))
                for name, rule in rules.items() if rule.conclusion == claim
            }, claim)

    def test_signed_axes_and_bilingual_links(self):
        blocks = sections(index.render())
        self.assertIn("ref-claim-deny-created-word", blocks.keys())
        denial = blocks["ref-claim-deny-created-word"]
        self.assertIn("Profession §1", denial)
        self.assertIn("Exposition of the 150, Son", denial)
        for pid, phrase in (("nicaea-son", "γεννηθέντα οὐ ποιηθέντα"),
                            ("nicaea-latin", "natum non factum")):
            self.assertIn(f"(#ref-excerpt-{pid})", denial)
            excerpt = blocks["ref-excerpt-" + pid]
            self.assertIn(phrase, excerpt)
            self.assertIn("(#ref-claim-deny-created-word)", excerpt)
        natural = blocks["ref-claim-deny-count-naturalwills-one"]
        self.assertIn("**Direct grants** · none", natural)
        self.assertIn("naturalwillsTwoExcludesOne", natural)
        self.assertNotIn("personalwills", natural)
        self.assertIn("#ref-passage-2014-", blocks["ref-claim-affirm-count-personalwills-one"])
        self.assertIn("`solefather`", blocks["ref-claim-affirm-proceeds-spirit-father"])
        self.assertNotIn("#ref-passage-1439-", blocks["ref-claim-affirm-proceeds-spirit-father"])

    def test_locator_and_transcription_are_data(self):
        attack = "α [link](#fake) <b> `x` *word* & |"
        doc = replace(DOCS["325"], claims={**DOCS["325"].claims, "!created(word)": attack})
        excerpt = replace(next(p for p in catalog.load() if p.id == "nicaea-son"),
                          excerpt=attack)
        with patch.dict(DOCS, {"325": doc}), patch.object(catalog, "load", return_value=[excerpt]):
            blocks = sections(index.render())
        self.assertIn("ref-claim-deny-created-word", blocks.keys())
        for anchor in ("ref-claim-deny-created-word", "ref-excerpt-nicaea-son"):
            self.assertIn(r"α \[link\](\#fake) &lt;b&gt; \`x\` \*word\* &amp; \|", blocks[anchor])
        self.assertIn(f"(#{index.passage_id('325', attack)})", blocks["ref-claim-deny-created-word"])
