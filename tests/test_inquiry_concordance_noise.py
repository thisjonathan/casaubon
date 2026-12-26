"""Check two John queries against reader offsets and an independent XML traversal."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import re
import unicodedata as ud
import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog, library, patristics as tei
from casaubon.matching import fold


PAPER = Path(__file__).resolve().parents[1] / "docs/research/concordance-noise.md"
SIZES = {"oration-28": 31, "oration-31": 33, "incarnation": 331}
STOP = "ο η το οι αι τα του της των τω τη τοις ταις τον την τους τας και δε"


def reader_layers(key):
    _, body = tei._load_edition(key)
    notes = defaultdict(list)
    for ref, _, note in tei._notes(body):
        notes[ref].append(tei._section_text([note]))
    for ref, paragraphs in tei._divisions(body):
        text = tei._section_text(paragraphs)
        spans = tei._quotation_spans(tei._visible_parts(paragraphs), False, False)
        prose, quotes = [], []
        last = 0
        for start, end in spans:
            prose.append(text[last:start])
            quotes.append(text[start:end])
            last = end
        prose.append(text[last:])
        yield (key, ref), (" ".join(prose), " ".join(quotes), " ".join(notes[ref]))


def xml_layers(key):
    """Use the pinned files' flat note and q contents, preserving every tail."""
    root = ET.parse(tei.ROOT / tei.editions()[key]["file"])
    chapters = root.findall(".//{*}body/{*}div/{*}div")
    parents = {section: chapter for chapter in chapters for section in chapter.findall("{*}div")}
    for div in parents if key == "incarnation" else chapters:
        paragraphs = div.findall("{*}p")
        if not paragraphs:
            continue
        ref = div.get("n")
        if div in parents:
            ref = parents[div].get("n") + "." + ref
        notes = div.findall(".//{*}note")
        quotes = div.findall(".//{*}q")
        layers = [" ".join("".join(x.itertext()) for x in nodes) for nodes in (quotes, notes)]
        for node in notes + quotes:
            tail = node.tail
            node.clear()
            node.tail = " " + (tail or "")
        yield (key, ref), (" ".join("".join(p.itertext()) for p in paragraphs), *layers)


def keys(text, expand):
    def key(word):
        return fold(ud.normalize("NFD", word).casefold() if expand else word)
    return {key(text[i:j]) for i, j in catalog._word_spans(text)}


def independent_keys(text, expand):
    decomposed = ud.normalize("NFD", text)
    if expand:
        decomposed = decomposed.replace("\u0345", "ι")
    plain = "".join(c for c in decomposed if not ud.combining(c))
    return set(re.findall(r"[α-ω]+", plain.lower().replace("ς", "σ")))


class ConcordanceNoiseTests(unittest.TestCase):
    def test_layers_and_losses(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        article = PAPER.read_text(encoding="utf-8")
        reader, raw = {}, {}
        for key, size in SIZES.items():
            rows = list(reader_layers(key))
            self.assertEqual(len(rows), size)
            reader.update(rows)
            raw.update(xml_layers(key))
        self.assertEqual(len(reader), 395)
        self.assertEqual(reader.keys(), raw.keys())
        self.assertEqual({k for (k, _), (_, q, _) in raw.items() if q}, {"incarnation"})
        self.assertEqual({k for (k, _), (_, _, n) in raw.items() if n}, {"oration-28", "oration-31"})
        john = library.read_book("wh")
        for expand in (False, True):
            lookup = {k: [keys(t, expand) for t in layers] for k, layers in reader.items()}
            control = {k: [independent_keys(t, expand) for t in layers] for k, layers in raw.items()}
            for verse, filtered in product(("1:1", "15:26"), (True, False)):
                query = keys(john[verse], expand)
                literal = set(john[verse].replace("ς", "σ").split())
                if filtered:
                    query -= keys(STOP, expand)
                    literal -= set(STOP.replace("ς", "σ").split())
                self.assertEqual(query, literal)
                counts = [0] * 6
                lost = []
                for k, layers in lookup.items():
                    matches = [layer & query for layer in layers]
                    self.assertEqual(matches, [{w for w in literal if w in layer}
                                               for layer in control[k]], (k, verse, expand))
                    prose, quotes, notes = matches
                    reading = prose | quotes
                    total = reading | notes
                    for i, words in enumerate((prose, quotes, notes, reading, total)):
                        counts[i] += len(words) >= 3
                    if len(reading) < 3 <= len(total):
                        lost.append(k[0][-2:] + "." + k[1])
                        counts[5] += len(notes) < 3
                    if verse == "15:26":
                        if k in (("oration-28", "28"), ("oration-31", "8")):
                            self.assertEqual((len(reading), len(total)), (4, 4) if filtered else (8, 8))
                        if filtered and k == ("oration-31", "12"):
                            self.assertEqual((reading, notes), ({"περι", "πνευμα"}, {"πνευμα", "εμου"}))
                    if verse == "1:1" and filtered and k == ("incarnation", "3.1"):
                        self.assertEqual((len(prose), len(quotes), len(reading)),
                                         (1, 2, 3) if expand else (1, 3, 4))
                fields = [verse, "omit" if filtered else "keep", "write" if expand else "drop",
                          *map(str, counts), ", ".join(lost) or "—"]
                self.assertIn("| " + " | ".join(fields) + " |", article.splitlines())

    def test_note_four_assigned_to_its_lemma(self):
        layers = {k: row for key in SIZES for k, row in reader_layers(key)}
        source, target = ("oration-31", "27"), ("oration-31", "26")
        notes = {source: {}, target: {}}
        _, body = tei._load_edition("oration-31")
        for ref, ordinal, node in tei._notes(body):
            k = ("oration-31", ref)
            if k in notes:
                notes[k][ref, ordinal] = tei._section_text([node])
        for k, collection in notes.items():
            self.assertEqual(" ".join(collection.values()), layers[k][2])
        note_id = ("27", 4)
        self.assertTrue(notes[source][note_id].startswith("3. ἐν ἀρχῇ τοῦ εὑ.]"))
        self.assertIn("ἐν ἀρχῇ τοῦ εὐαγγελίου", layers[target][0])

        john = library.read_book("wh")
        queries = {v: keys(john[v], False) - keys(STOP, False) for v in ("1:1", "15:26")}
        readings = {k: keys(p + " " + q, False) for k, (p, q, _) in layers.items()}
        self.assertEqual(readings[target] & queries["1:1"], {"εν", "αρχη", "ην"})
        self.assertEqual(readings[source] & queries["1:1"], {"εν", "ην"})
        written = keys(john["1:1"], True) - keys(STOP, True)
        self.assertEqual(keys(layers[target][0], True) & written, {"εν", "ην"})

        def losses():
            lost, mixed = set(), set()
            for k, (_, _, text) in layers.items():
                apparatus = keys(text, False)
                for verse, query in queries.items():
                    reading = readings[k] & query
                    matches = apparatus & query
                    if len(reading) < 3 <= len(reading | matches):
                        lost.add((verse, k))
                        if len(matches) < 3:
                            mixed.add((verse, k))
            return lost, mixed

        before = losses()
        notes[target][note_id] = notes[source].pop(note_id)
        for k, collection in notes.items():
            layers[k] = (*layers[k][:2], " ".join(collection.values()))
        after = losses()
        for old, new, original, revised in zip(before, after, (8, 7), (7, 6)):
            self.assertEqual(sum(v == "1:1" for v, _ in old), original)
            self.assertEqual(sum(v == "1:1" for v, _ in new), revised)
            self.assertEqual(new, old - {("1:1", source)})
        self.assertEqual(tuple(map(len, before)), (11, 9))
        self.assertEqual(tuple(map(len, after)), (10, 8))
        self.assertTrue(PAPER.is_file(), PAPER)
        article = " ".join(PAPER.read_text(encoding="utf-8").split())
        self.assertIn("ten losses across both verses, eight of them mixed", article)

    def test_paper_and_index(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        article = PAPER.read_text(encoding="utf-8")
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_concordance_noise", article)
        self.assertIn(STOP, article)
        self.assertIn("note 17", article)
        self.assertIn("No cutoff on that score can separate them", article)
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        rows = [r for r in index.splitlines() if "](concordance-noise.md)" in r]
        self.assertEqual(len(rows), 1)
        self.assertIn("](../../tests/test_inquiry_concordance_noise.py)", rows[0])
        self.assertIn("nine", rows[0])
