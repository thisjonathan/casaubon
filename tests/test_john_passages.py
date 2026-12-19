"""Keep the supplied John excerpts separate from the case 13 reading."""
import unittest

from casaubon import catalog
from casaubon.registry import DOCS, ROOT


GREEK = "Westcott and Hort 1881, via Bible Hub", "https://biblehub.com/wht/john/1.htm"
LATIN = ("Nova Vulgata, Vatican",
         "https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html")
ROW = "Westcott and Hort 1881 row, via Bible Hub", "https://biblehub.com/texts/john/15-26.htm"
PACKET = {
    "john-word-grc": ("grc", GREEK, "John 1:1, final clause", "καὶ θεὸς ἦν ὁ λόγος"),
    "john-word-la": ("la", LATIN, "John 1:1, final clause", "et Deus erat Verbum"),
    "john-flesh-grc": ("grc", GREEK, "John 1:14, opening clause", "Καὶ ὁ λόγος σὰρξ ἐγένετο"),
    "john-flesh-la": ("la", LATIN, "John 1:14, opening clause", "Et Verbum caro factum est"),
    "john-spirit-grc": ("grc", ROW, "John 15:26, description of the Spirit",
                        "τὸ πνεῦμα τῆς ἀληθείας ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται"),
}


class JohnPassages(unittest.TestCase):
    def test_packet_citations_and_guide(self):
        passages = {p.id: p for p in catalog.load()}
        guide = ROOT / "docs/john/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        for key, expected in PACKET.items():
            with self.subTest(key=key):
                self.assertIn(key, passages)
                p = passages[key]
                self.assertEqual((p.language, (p.edition, p.url), p.locator, p.excerpt), expected)
                self.assertEqual((p.document, p.case, p.grants), (None, None, ()))
                self.assertIn(key, text)

    def test_excerpt_words(self):
        passages = catalog.load()
        for language, query, form, expected in (
            ("grc", "λογος", "λόγος", ["john-word-grc", "john-flesh-grc"]),
            ("la", "verbum", "Verbum", ["john-word-la", "john-flesh-la"]),
            ("grc", "εκπορευεται", "ἐκπορεύεται", ["john-spirit-grc"]),
            ("la", "procedit", "procedit", ["john-spirit"]),
        ):
            with self.subTest(query=query):
                rows = catalog.concordance(catalog.search(passages, language=language), query)
                self.assertEqual(len(rows), 1)
                hits = [(h["id"], h["form"]) for h in rows[0]["occurrences"]
                        if h["id"].startswith("john-")]
                self.assertEqual(hits, [(key, form) for key in expected])

    def test_only_latin_maps_to_john1526(self):
        passages = catalog.load()
        pair = {p.id: p for p in catalog.search(passages, "15:26")}
        self.assertEqual(set(pair), {"john-spirit", "john-spirit-grc"})
        latin = pair["john-spirit"]
        self.assertEqual(latin.excerpt, "Spiritum veritatis, qui a Patre procedit")
        self.assertEqual(list(catalog.search(passages, document="John1526")), [latin])
        grant = "proceeds(spirit,father)"
        self.assertEqual(latin.grants, (grant,))
        self.assertEqual(set(DOCS["John1526"].claims), {grant})
        self.assertEqual(list(catalog.search(passages, "15:26", grant=grant)), [latin])
