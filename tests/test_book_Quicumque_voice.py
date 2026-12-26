"""What can the creed change when the pool already proves all its grants?"""
import inspect
from itertools import product
import unittest

from casaubon import compare, dialogue
from casaubon.registry import DOCS


FATHER = "proceeds(spirit,father)"
BLOCKS = (("John1526", "Augustine5"), ("Quicumque",))
JOHN = ["John1526", "Quicumque"]
AUGUSTINE = ["Augustine5", "Quicumque"]


def procession(rules):
    direct = {key: set(DOCS[key].claims) for block in BLOCKS for key in block}
    collective = dict(direct, Quicumque={"jointorigin(spirit,father,word)", "!created(spirit)"})
    return {"distributive": (direct, rules), "collective": (collective, rules)}


def exhaustive(blocks, readings, query):
    """Independently saturate each intersection in simultaneous rounds."""
    selections = list(product(*blocks))
    merged, successes = {}, {}
    for name, (records, accepted) in readings.items():
        stock = {p for block in blocks for k in block for p in records[k]}

        def proves(groups):
            known = {p for p in stock if all(any(p in records[k] for k in group)
                                             for group in groups)}
            while True:
                heads = {dialogue.RULES[r].conclusion for r in accepted
                         if set(dialogue.RULES[r].premises) <= known}
                if heads <= known:
                    return query in known
                known.update(heads)

        merged[name] = proves(blocks)
        winners = {s for s in selections if proves([(k,) for k in s])}
        if merged[name]:
            successes[name] = winners
    return (merged, {k: [list(s) for s in selections if s in v] for k, v in successes.items()},
            [list(s) for s in selections if all(s in v for v in successes.values())])


class QuicumqueVoiceTests(unittest.TestCase):
    def check_complete(self, blocks, readings, query):
        expected = exhaustive(blocks, readings, query)
        result = compare.common_representatives(blocks, readings, query)
        self.assertEqual((result["merged"], result["selections"], result["intersection"]), expected)
        self.assertFalse(result["truncated"])
        self.assertEqual(result["checked"], result["total"])
        self.assertEqual(result["possible"], bool(expected[2]))
        return result

    def test_common_representatives_change_with_the_creed_reading(self):
        self.assertTrue(callable(getattr(compare, "common_representatives", None)))
        readings = procession(dialogue.RULES)
        result = self.check_complete(BLOCKS, readings, FATHER)
        self.assertEqual(result["merged"], {"distributive": True, "collective": True})
        self.assertEqual(result["selections"], {"distributive": [JOHN], "collective": [AUGUSTINE]})
        self.assertEqual(result["intersection"], [])
        self.assertEqual(result["total"], 2)
        self.assertEqual(set(DOCS["Quicumque"].claims),
                         {FATHER, "proceeds(spirit,word)", "!created(spirit)"})

        reduced = procession(dialogue.RULES.keys() - {"jointfather"})
        result = self.check_complete(BLOCKS, reduced, FATHER)
        self.assertEqual(result["merged"], {"distributive": True, "collective": False})
        self.assertEqual(result["selections"], {"distributive": [JOHN]})
        self.assertEqual(result["intersection"], [JOHN])
        self.assertIn("jointfather", dialogue.RULES)

        mixed = {"accepted": readings["collective"], "withheld": reduced["collective"]}
        result = self.check_complete(BLOCKS, mixed, FATHER)
        self.assertEqual(result["merged"], {"accepted": True, "withheld": False})
        self.assertEqual(result["intersection"], [AUGUSTINE])
        result = self.check_complete(BLOCKS, {"withheld": reduced["collective"]}, FATHER)
        self.assertEqual(result["selections"], {})
        self.assertEqual(result["intersection"], [JOHN, AUGUSTINE])

    def test_common_representatives_truncated_before_uniform_choice(self):
        self.assertTrue(callable(getattr(compare, "common_representatives", None)))
        readings = dict.fromkeys(("first", "second"), procession(dialogue.RULES)["collective"])
        result = self.check_complete(BLOCKS, readings, FATHER)
        self.assertEqual(result["intersection"], [AUGUSTINE])
        for limit in (0, 1, 2):
            trial = compare.common_representatives(BLOCKS, readings, FATHER, max_checks=limit)
            self.assertEqual((trial["max_checks"], trial["checked"], trial["total"]), (limit, limit, 2))
            self.assertEqual(trial["merged"], result["merged"])
            self.assertEqual(trial["truncated"], limit < 2)
            self.assertIs(trial["possible"], None if limit < 2 else True)
            self.assertEqual(trial["intersection"], [] if limit < 2 else [AUGUSTINE])

        early = compare.common_representatives([BLOCKS[0][::-1], BLOCKS[1]], readings,
                                               FATHER, max_checks=1)
        self.assertTrue(early["truncated"])
        self.assertIs(early["possible"], True)
        self.assertEqual(early["intersection"], [AUGUSTINE])
        for limit in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                compare.common_representatives(BLOCKS, readings, FATHER, max_checks=limit)

    def test_common_representatives_compare_whole_selections(self):
        self.assertTrue(callable(getattr(compare, "common_representatives", None)))
        blocks = (("a", "b"), ("c", "d"))
        denial = "!soleorigin(spirit,father)"
        joint = "jointorigin(spirit,father,word)"
        records = {"a": {denial}, "b": {joint}, "c": {denial}, "d": {joint}}
        readings = {"same": (records, ["jointnotsole"]),
                    "swapped": (dict(records, c={joint}, d={denial}), ["jointnotsole"])}
        result = self.check_complete(blocks, readings, denial)
        self.assertEqual(result["selections"], {"same": [["a", "c"], ["b", "d"]],
                                                "swapped": [["a", "d"], ["b", "c"]]})
        self.assertFalse(result["possible"])

        split = {"a": {"god(word)"}, "b": {"born(word,mary,human)"},
                 "c": {"god(word)", "born(word,mary,human)"}, "d": set()}
        result = self.check_complete(blocks, {"split": (split, ["title"])}, "theotokos(mary)")
        self.assertEqual(result["selections"], {"split": []})
        self.assertFalse(result["possible"])

    def test_equal_closures_leave_different_procession_claims_additional(self):
        self.assertTrue(callable(getattr(compare, "matrix", None)))
        self.assertIn("projection", inspect.signature(compare.matrix).parameters)
        base = ["382", "Augustine5"]
        questions = ["proceeds(spirit,father)", "proceeds(spirit,word)",
                     "created(spirit)", "soleorigin(spirit,father)"]
        baseline = set(dialogue.close(base))

        # 382 already denies creation. Augustine's joint origin enables both
        # attributions and the denial of sole origin in every pool.
        for extra, direct, additional in (
            ([], ["open", "open"], ["supported", "supported"]),
            (["John1526"], ["supported", "open"], ["open", "supported"]),
            (["Quicumque"], ["supported", "supported"], ["open", "open"]),
        ):
            with self.subTest(extra=extra):
                docs = base + extra
                self.assertEqual(set(dialogue.close(docs)), baseline)
                full = compare.matrix(docs, questions)
                self.assertEqual(full, compare.matrix(docs, questions, projection="closure"))
                self.assertEqual([row["pooled"] for row in full["rows"]],
                                 ["supported", "supported", "opposed", "opposed"])
                for view, expected in (
                    ("direct", direct + ["opposed", "open"]),
                    ("additional", additional + ["open", "opposed"]),
                    ("enabled", ["supported", "supported", "open", "opposed"]),
                ):
                    rows = compare.matrix(docs, questions, projection=view)["rows"]
                    self.assertEqual([row["pooled"] for row in rows], expected, view)
