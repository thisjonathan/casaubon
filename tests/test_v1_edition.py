"""Compare the optional reading with the registered documents in isolation."""
from dataclasses import asdict
import json
import re
import unittest

from casaubon import registry
from casaubon.dialogue import examples, status
from casaubon.theory import closure


EDITION = registry.SOURCES / "_editions" / "alternative.json"
TITLE = "theotokos(mary)"
EVENT = "suffered(word,human)"
DIVINE = "!suffered(word,divine)"
EXCLUSIONS = {"!fusion", "!changed", "!divided", "!separated"}
EARLY = "Exposition, following the five synods"
LATE = "Exposition, natural volitions and action"
PAIR = "Anathemas 2–3"
PASSION = "Ep. CI, attribution of the passion and the Marian title"


class ParallelEditionTests(unittest.TestCase):
    def setUp(self):
        self.reference = registry.discover()[1]
        records = {}
        if EDITION.is_file():
            records = json.loads(EDITION.read_text(encoding="utf-8"),
                                 object_pairs_hook=registry._unique)
        self.edited = {
            key: registry._document(key, record, registry.SOURCES / self.reference[key].case)
            for key, record in records.items()
        }
        self.parallel = self.reference | self.edited

    def test_excerpt_routes(self):
        paper = EDITION.with_name("comparison.md")
        self.assertTrue(paper.is_file(), paper)
        text = paper.read_text(encoding="utf-8")
        packet = EDITION.with_name("passages.json").read_text(encoding="utf-8")
        links = re.findall(r"\[(E\d+)\]\(passages\.json#L(\d+)-L(\d+)\)", text)
        records = {r["id"]: r for r in json.loads(packet)}
        self.assertCountEqual([key for key, _, _ in links], records.keys())
        for key, start, end in links:
            row = records[key]
            span = "\n".join(packet.splitlines()[int(start)-1:int(end)])
            self.assertEqual(json.loads(span.rstrip(",")), row)
            self.assertIn(f"[{row['locator']}]({row['url']})", text)

    def test_round_trip_and_reference_isolation(self):
        changes = {
            "553": (PAIR, {TITLE, EVENT}, set()),
            "681": (EARLY, EXCLUSIONS, set()),
            "1994": ("Union and Marian titles", EXCLUSIONS, set()),
            "Gregory101": (PASSION, set(), {EVENT, DIVINE}),
        }
        self.assertEqual(set(self.edited), set(changes))
        for key, doc in self.edited.items():
            with self.subTest(key=key):
                original = self.reference[key]
                self.assertEqual((doc.title, doc.url), (original.title, original.url))
                expected = original.passage_grants()
                loc, added, removed = changes[key]
                expected[loc] = (expected[loc] - removed) | added
                self.assertEqual(doc.passage_grants(), expected)
                self.assertEqual(set(doc.claims), frozenset.union(*expected.values()))
                passages = {}
                for occurrence in doc.occurrences:
                    item = {k: v for k, v in asdict(occurrence).items() if v is not None}
                    anchor = item.pop("locator")
                    value = item["literal"] if item["role"] == "unspecified" else item
                    passages.setdefault(anchor, []).append(value)
                record = dict(title=doc.title, url=doc.url, passages=passages)
                copy = json.loads(json.dumps(record))
                self.assertEqual(registry._document(key, copy, registry.SOURCES / doc.case), doc)
        self.assertEqual(registry.DOCS, self.reference)
        self.assertEqual(sum(len(d.claims) for d in registry.DOCS.values()), 114)
        self.assertEqual(len(examples()), 150)

    def test_council_routes(self):
        doc = self.parallel["553"]
        self.assertEqual([(o.locator, o.role, o.speaker, o.grant)
                          for o in doc.occurrences if o.literal == TITLE],
                         [(PAIR, "presupposed", "council", True),
                          ("Anathema 6", "argued", "council", True)])
        self.assertEqual(doc.claims[TITLE], PAIR)
        self.assertEqual([(o.literal, o.role) for o in doc.occurrences
                          if o.locator == "Anathema 10"],
                         [("crucified(word,human)", "presupposed"), ("god(word)", "asserted")])
        self.assertIn(TITLE, closure(doc.claims.keys() - {TITLE}))
        self.assertEqual(registry.DOCS["553"].claims[TITLE], "Anathema 6")
        self.assertEqual(closure(doc.claims), closure(self.reference["553"].claims))
        for council, result in ((self.reference["553"], "open"), (doc, "supported")):
            rows = council.passage_grants()
            del rows["Anathema 10"]
            self.assertEqual(status(closure(frozenset.union(*rows.values())), EVENT), result)

    def test_shared_premise_depends_on_both_readings(self):
        for council in (self.reference, self.parallel):
            for letter in (self.reference, self.parallel):
                a = council["553"].claims.keys()
                b = letter["Gregory101"].claims.keys()
                self.assertIn(EVENT, closure(a | b))
                self.assertEqual(EVENT in closure(a & b),
                                 council is self.parallel and letter is self.reference)

    def test_dissent_and_capacity(self):
        doc = self.parallel["Gregory101"]
        self.assertEqual([(o.locator, o.speaker, o.role, o.grant)
                          for o in doc.occurrences if o.literal == "!" + TITLE],
                         [(PASSION, "hypothetical dissenter", "quoted", False)])
        self.assertEqual(doc.passage_grants()[PASSION], {TITLE})
        questions = (TITLE, EVENT, "suffered(word,divine)", "crucified(word,human)", "mind(word)")
        for letter, answers in (
            (self.reference["Gregory101"], ("supported", "supported", "opposed", "open", "supported")),
            (doc, ("supported", "open", "open", "open", "supported")),
        ):
            self.assertEqual(tuple(status(closure(letter.claims), q) for q in questions), answers)

    def test_exclusions_do_not_move_the_wills(self):
        for key in ("681", "1994"):
            before = closure(self.reference[key].claims)
            after = closure(self.parallel[key].claims)
            self.assertEqual(status(before, "united"), "open")
            self.assertEqual(after, before | EXCLUSIONS | {"united"})
        rows = self.parallel["681"].passage_grants()
        self.assertEqual(rows[LATE], {"count(naturalwills,two)", "count(operations,two)",
                                     "concord", "!opposition"})
        self.assertIn("united", closure(rows[EARLY]))
        self.assertEqual(status(closure(self.parallel["681"].claims),
                                "count(personalwills,one)"), "open")
