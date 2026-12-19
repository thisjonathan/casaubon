"""Check the offline reference against the live language and document closures."""
from html import unescape
import re
import unittest
from unittest.mock import patch

from casaubon import catalog, dialogue
from casaubon.corpus import DOCS, PREDS, RULES, SORTS
from casaubon.registry import ROOT
from casaubon.terms import parse_claim


class GlossaryTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / "casaubon/glossary.py").is_file(), "missing glossary")
        from casaubon import glossary
        self.assertTrue(hasattr(glossary, "render"))
        self.render = glossary.render

    def test_signature_links_and_examples(self):
        page = self.render()
        self.assertEqual(page, self.render())
        ids = re.findall(r' id="([^"]+)"', page)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse(set(re.findall(r'href="#([^"]+)"', page)) - set(ids))
        for sort, terms in SORTS.items():
            block = page.split(f'id="sort-{sort}"')[1].split("</section>")[0]
            for term in terms:
                self.assertIn(f"<code>{term}</code>", block)
        for head, domain in PREDS.items():
            block = page.split(f'id="pred-{head}"')[1].split("</article>")[0]
            self.assertIn(f"Arity {len(domain)}", block)
            self.assertEqual(re.findall(r'href="#sort-(\w+)">(\d+) ·', block),
                             [(s, str(i)) for i, s in enumerate(domain, 1)])
            for name, rule in RULES.items():
                relevant = any(parse_claim(p).atom.head == head
                               for p in (*rule.premises, rule.conclusion))
                self.assertEqual(f'href="#rule-{name}"' in block, relevant)
        for name in RULES:
            self.assertIn("rule-" + name, ids)
        literals = re.findall(r'<code class="claim">([^<]+)</code>', page)
        self.assertTrue(literals)
        for literal in literals:
            self.assertEqual(str(parse_claim(literal)), literal)
        self.assertIn("12-gregory/dialogue.txt line 17", page)
        self.assertIn("!fusion", literals)

    def test_leo_grant_to_predicate_and_rule(self):
        page = self.render()
        grant = '<strong>Direct</strong> · Leo28 · <code class="claim">crucified(word,human)</code>'
        self.assertIn(grant, page)
        links = re.findall(r'<a href="#([^"]+)"', page.split(grant)[1].split("</li>")[0])
        self.assertEqual(links, ["pred-crucified", "text-leo-cross"])
        predicate = page.split('id="pred-crucified"')[1].split("<ul>")[0]
        self.assertIn('<a href="#rule-cross">cross</a>', predicate)

    def test_direct_and_derived_by_document(self):
        page = self.render()
        rows = re.findall(r'<li id="(fact-\d+)" tabindex="-1"><strong>(\w+)</strong> · (\w+) · '
                          r'<code class="claim">([^<]+)</code>(.*?)</li>', page)
        anchors = {(key, p): anchor for anchor, _, key, p, _ in rows}
        self.assertCountEqual([(key, p) for _, _, key, p, _ in rows],
                              [(key, p) for key in DOCS for p in dialogue.close([key])])
        passages = catalog.load()
        for anchor, kind, key, p, body in rows:
            doc = DOCS[key]
            self.assertEqual(re.findall(r'<a href="#pred-([^"]+)"', body),
                             [parse_claim(p).atom.head], (key, p))
            self.assertIn(doc.case, body)
            self.assertCountEqual(re.findall(r'href="#text-([^"]+)"', body),
                                  [x.id for x in passages if x.document == key and p in x.grants])
            if p in doc.claims:
                self.assertEqual(kind, "Direct")
                self.assertIn(doc.claims[p], unescape(body))
            else:
                self.assertEqual(kind, "Derived")
                proof = dialogue.close([key])[p]
                self.assertIn('href="#rule-' + proof.origin.split()[0] + '"', body)
                for premise in proof.premises:
                    target = anchors[key, premise.claim]
                    self.assertIn(f'href="#{target}"><code class="claim">{premise.claim}</code>', body)
        for x in passages:
            if x.grants:
                block = page.split(f'id="text-{x.id}"')[1].split("</section>")[0]
                self.assertIn(x.excerpt, unescape(block))
                self.assertCountEqual(re.findall(r'href="#(fact-\d+)"', block),
                                      [anchors[x.document, p] for p in x.grants])

    def test_unused_and_invalid_entries(self):
        with (patch.dict(PREDS, {"idle": ()}), patch.dict(SORTS, {"Spare": ("unused",)}),
              patch.object(dialogue, "TERM_SORT", dict(dialogue.TERM_SORT, unused="Spare"))):
            page = self.render()
            block = page.split('id="pred-idle"')[1].split("</article>")[0]
            self.assertIn("Arity 0", block)
            self.assertIn("Unused", block)
            self.assertIn("<code>idle</code>", block)
            self.assertIn("<code>unused</code> · unused", page)
        with patch.dict(DOCS["681"].claims, {"mind(icon)": "draft"}):
            with self.assertRaisesRegex(ValueError, "needs Person"):
                self.render()

    def test_documented_claims(self):
        guide = ROOT / "docs/glossary/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        literals = re.findall(r"[`'](!?[a-z]+\([a-z,]+\)|!?fusion)[`']", text)
        self.assertIn("suffered(word,human)", literals)
        for p in literals:
            self.assertEqual(str(parse_claim(p)), p)
