"""Gregory, Oration 31 §8 and Oration 28 §28 (Mason, 1899).

Short form unchanged from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Reading offsets omit notes and markup and collapse whitespace.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg008/tlg2022.tlg008.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
import unittest
from xml.etree import ElementTree as ET

from casaubon import patristics


TERM = "ἐκπορεύεται"
KEY = "oration-31"


class Oration31VoiceTests(unittest.TestCase):
    def test_editorial_spans_follow_the_printed_clauses(self):
        self.assertTrue(hasattr(patristics, "editorial_spans"))
        xml = patristics.ROOT / "tlg2022.tlg011.1st1K-grc1.xml"
        raw = xml.read_text(encoding="utf-8")
        paragraph = ET.fromstring(raw).find(".//{*}div[@n='8']/{*}p")
        note = ET.fromstring("\n".join(raw.splitlines()[785:787]))
        self.assertIn(note.text, [n.text for n in paragraph.findall("{*}note")])
        self.assertEqual(" ".join(note.text.split()), f"ib. τὸ πν.... {TERM}] John xv 26.")

        # In this paragraph only the text and child tails carry the reading.
        body = paragraph.text + "".join(child.tail or "" for child in paragraph)
        text = " ".join(body.split())
        self.assertEqual(patristics.read_edition(KEY)[2]["8"], text)
        start = text.index("Τὸ πνεῦμα")
        citation, inference, _ = text[start:].split("· ", 2)
        self.assertTrue(citation.endswith(TERM))
        self.assertTrue(inference.endswith(TERM + ", οὐ κτίσμα"))
        spans = patristics.editorial_spans(KEY, "8")
        self.assertEqual(spans, [
            dict(start=508, end=557, attribution="Gospel citation (John 15:26)",
                 evidence="docs/studies/13-procession.md#66"),
            dict(start=559, end=605, attribution="Gregory’s inference",
                 evidence="docs/studies/13-procession.md#79"),
        ])
        self.assertEqual([text[s["start"]:s["end"]] for s in spans], [citation, inference])
        hits = [h for h in patristics.concordance(TERM)["hits"]
                if (h["edition"], h["reference"]) == (KEY, "8")]
        self.assertEqual([(h["start"], h["end"]) for h in hits], [(546, 557), (583, 594)])
        for span, hit in zip(spans, hits):
            self.assertLessEqual(span["start"], hit["start"])
            self.assertLessEqual(hit["end"], span["end"])
        self.assertEqual(patristics.quotation_spans(KEY, "8"), [])
        self.assertEqual(patristics.editorial_spans(KEY, "9"), [])
        self.assertEqual(patristics.editorial_spans("oration-28", "28"), [])
        with self.assertRaises(ValueError):
            patristics.editorial_spans(KEY, "34")

    def test_editorial_attribution_is_exact_and_optional(self):
        self.assertIn("include_editorial", signature(patristics.concordance).parameters)
        result = patristics.concordance(TERM, include_editorial=True, include_region=True)
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["edition"], h["reference"], h["start"], h["end"],
                           h["region"], h["editorial"]) for h in result["hits"]], [
            ("oration-28", "28", 963, 974, "outside", None),
            (KEY, "8", 546, 557, "outside",
             dict(attribution="Gospel citation (John 15:26)",
                  evidence="docs/studies/13-procession.md#66")),
            (KEY, "8", 583, 594, "outside",
             dict(attribution="Gregory’s inference",
                  evidence="docs/studies/13-procession.md#79")),
        ])
        self.assertEqual(patristics.quotation_spans(KEY, "8"), [])
        partial = patristics.concordance(TERM[:-1], include_editorial=True, limit=1000)
        self.assertEqual([h["editorial"] for h in partial["hits"]
                          if h["edition"] == KEY and h["reference"] == "8"], [None, None])

    def test_reading_notes_and_default_output(self):
        text = patristics.read_edition(KEY)[2]["8"]
        self.assertEqual(text.count(TERM), 2)
        self.assertEqual((text[546:557], text[583:594]), (TERM, TERM))
        notes = patristics.search_notes(KEY, TERM, include_offsets=True)
        self.assertEqual([(h["reference"], h["note"], h["start"], h["end"])
                          for h in notes["hits"]], [("8", 1, 91, 102), ("8", 10, 14, 25)])
        rows = [("oration-28", "28", "008", 963), (KEY, "8", "011", 546),
                (KEY, "8", "011", 583)]
        expected = [
            dict(edition=key, reference=ref, urn=f"urn:cts:greekLit:tlg2022.tlg{work}.1st1K-grc1",
                 start=start, end=start + len(TERM), form=TERM, context=TERM)
            for key, ref, work, start in rows
        ]
        self.assertEqual(patristics.concordance(TERM, width=11),
                         {"hits": expected, "truncated": False})
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            patristics.main(["--concordance", TERM, "--width", "11"])
        self.assertEqual(err.getvalue(), "")
        self.assertEqual(out.getvalue(),
                         "Reading text includes quotations and may include editorial prose.\n"
                         + "".join("{edition} [{reference}] {urn} [{start}:{end}] {context}\n"
                                   .format(**hit) for hit in expected))
