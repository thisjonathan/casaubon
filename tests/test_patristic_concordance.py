"""Cross-check occurrences against the numbered XML paragraphs.

Short search forms from Open Greek and Latin, First1KGreek, CC BY-SA 4.0
https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data
Local sections below. Queries vary case, accents and Unicode normalization.
"""

from contextlib import redirect_stderr, redirect_stdout
import io
import json
import re
import unicodedata
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics
from casaubon.commands import command_inventory


def xml_matches():
    # Walk in document order, recovering numbers from ancestors. Blank the
    # apparatus in place before collecting paragraph text with itertext().
    root = patristics.ROOT
    manifest = json.loads((root / "editions.json").read_text(encoding="utf-8"))
    matches = []
    for key, entry in manifest["editions"].items():
        body = ET.parse(root / entry["file"]).find(".//{*}body/{*}div")
        parents = {child: node for node in body.iter() for child in node}
        for tag in ("note", "del"):
            for node in body.findall(".//{*}" + tag):
                tail = node.tail
                node.clear()
                node.tail = tail
        for div in body.findall(".//{*}div"):
            paragraphs = div.findall("{*}p")
            if not paragraphs:
                continue
            numbers = []
            while div is not body:
                numbers.append(div.get("n"))
                div = parents[div]
            ref = ".".join(reversed(numbers))
            text = "\n".join(" ".join("".join(p.itertext()).split()) for p in paragraphs)
            for match in re.finditer("ἐκπορεύεται|Nicomedensium|Schwartz|πανταχόθεν ἐξ αὐτῶν", text):
                matches.append((key, body.get("n"), ref, match.start(), match.end(),
                                match.group(), text))
    return matches


class GuideTests(unittest.TestCase):
    def test_guide_links_use_manifest_revision(self):
        root = patristics.ROOT
        commit = json.loads((root / "editions.json").read_text(encoding="utf-8"))["commit"]
        guide = (root / "README.md").read_text(encoding="utf-8")
        for kind in ("tree", "blob"):
            self.assertIn(f"First1KGreek/{kind}/{commit}/data", guide)


class ConcordanceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "concordance"))

    def test_xml_order_offsets_and_exact_limit(self):
        expected = xml_matches()
        self.assertEqual([(m[0], m[2], m[3]) for m in expected], [
            ("oration-28", "28", 963), ("oration-31", "8", 546),
            ("oration-31", "8", 583), ("decrees-lat", "1.1", 31),
            ("decrees-lat", "1.1", 113),
            ("arians-3", "67", 2881),
        ])
        for term, rows in [("ΕΚΠΟΡΕΥΕΤΑΙ", expected[:3]),
                           (unicodedata.normalize("NFD", "ἐκπορεύεται"), expected[:3]),
                           ("schwartz", expected[3:4]), ("nicomedensium", expected[4:5]),
                           ("πανταχοθεν εξ αυτων", expected[5:])]:
            with self.subTest(term=term):
                result = patristics.concordance(term, width=31, limit=len(rows))
                self.assertFalse(result["truncated"])
                self.assertEqual(len(result["hits"]), len(rows))
                for hit, (key, urn, ref, start, end, form, text) in zip(result["hits"], rows):
                    self.assertEqual((hit["edition"], hit["urn"], hit["reference"],
                                      hit["start"], hit["end"], hit["form"]),
                                     (key, urn, ref, start, end, form))
                    left = start - (31 - len(form)) // 2
                    self.assertEqual(hit["context"], text[left:left + 31])

    def test_note_and_absent(self):
        xml = ET.parse(patristics.ROOT / "tlg2035.tlg003.1st1K-grc1.xml")
        self.assertTrue(any("Nachr" in "".join(n.itertext())
                            for n in xml.findall(".//{*}body//{*}note")))
        for term in ("Nachr", "absentxyzzy"):
            self.assertEqual(patristics.concordance(term), {"hits": [], "truncated": False})

    def test_exact_width_truncation_and_cli(self):
        result = patristics.concordance("εκπορευεται", limit=2, width=11)
        self.assertTrue(result["truncated"])
        self.assertEqual([h["context"] for h in result["hits"]], ["ἐκπορεύεται"] * 2)
        out = io.StringIO()
        with redirect_stdout(out):
            patristics.main(["--concordance", "εκπορευεται", "--limit", "2", "--width", "11"])
        self.assertEqual(out.getvalue().splitlines(), [
            "Reading text includes quotations and may include editorial prose.",
            "oration-28 [28] urn:cts:greekLit:tlg2022.tlg008.1st1K-grc1 [963:974] ἐκπορεύεται",
            "oration-31 [8] urn:cts:greekLit:tlg2022.tlg011.1st1K-grc1 [546:557] ἐκπορεύεται",
            "Truncated after 2 matches.",
        ])
        row = next(r for r in command_inventory() if r["name"] == "casaubon.patristics")
        self.assertIn("concordance", row["summary"])
        guide = (patristics.ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("--concordance εκπορευεται", guide)

    def test_original_offsets_and_section_edges(self):
        with patch.object(patristics, "editions", return_value={"key": {}}), \
             patch.object(patristics, "read_edition",
                          return_value=("", "urn", {"1": "ábc bć", "2": "aaaa"})):
            hits = patristics.concordance("bc", width=5)["hits"]
            self.assertEqual([(h["start"], h["end"], h["context"]) for h in hits],
                             [(2, 4, "bc b"), (5, 8, "c bć")])
            overlaps = patristics.concordance("aa", width=2)["hits"]
            self.assertEqual([h["start"] for h in overlaps], [0, 1, 2])

    def test_whitespace_after_folding_is_rejected_before_lookup(self):
        term = "\u0301 \u0301"
        with patch.object(patristics, "editions", return_value={}) as editions:
            with self.subTest(entry="API"), self.assertRaises(ValueError):
                patristics.concordance(term)
            with self.subTest(entry="CLI"), redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    patristics.main(["--concordance", term])
                self.assertEqual(error.exception.code, 2)
            editions.assert_not_called()

    def test_single_edition_rejects_folded_whitespace_before_reading(self):
        for key in ("oration-31", "decrees-lat"):
            out = io.StringIO()
            with (
                self.subTest(edition=key),
                patch.object(patristics, "read_edition", wraps=patristics.read_edition) as read,
                redirect_stdout(out),
                redirect_stderr(io.StringIO()),
            ):
                with self.assertRaises(SystemExit) as error:
                    patristics.main([key, "--search", "\u0301 \u0301"])
                self.assertEqual(error.exception.code, 2)
                read.assert_not_called()
                self.assertEqual(out.getvalue(), "")

    def test_accented_phrase_preserves_internal_space(self):
        phrase = "πατρὸς ἐκπορεύεται"
        term = unicodedata.normalize("NFD", phrase)
        result = patristics.concordance(term, width=len(phrase))
        self.assertEqual([(h["edition"], h["reference"], h["start"], h["end"], h["form"])
                          for h in result["hits"]], [("oration-31", "8", 539, 557, phrase)])
        out = io.StringIO()
        with redirect_stdout(out):
            patristics.main(["oration-31", "--search", term])
        self.assertEqual(re.findall(r"^\[(.*?)\]", out.getvalue(), re.MULTILINE), ["8"])
        self.assertIn(phrase, out.getvalue())

    def test_invalid_modes_and_bounds(self):
        for options in ({"limit": 0}, {"limit": 1001}, {"width": 0}, {"width": 241},
                        {"width": 2}, {"width": True}):
            with self.assertRaises(ValueError):
                patristics.concordance("abc", **options)
        for args in (["--concordance", "́"], ["--concordance", " "],
                     ["oration-31", "--concordance", "abc"], ["--width", "4"],
                     ["--search", "abc"], ["--concordance", "abc", "--search", "x"]):
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                patristics.main(args)
            self.assertEqual(error.exception.code, 2)
