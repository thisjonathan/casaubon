"""Check minimum passage additions independently by forward closure."""
from itertools import combinations
import unittest

from casaubon import catalog, coverage, crosswalk, dialogue
from casaubon.registry import DOCS


CONFESSION = ("451", "Definition, final confession")
UNION = ("553", "Anathemas 4–5")
EXCLUSIONS = ("553", "Anathemas 7–8")


def forward_trials(docs):
    """Keep exact links fixed and try every subset of incomplete locators."""
    inventory = coverage.audit({k: DOCS[k] for k in docs}, catalog.load())
    fixed = {}
    missing = {}
    for doc in inventory["documents"]:
        for row in doc["grants"]:
            if row["count"]:
                fixed[row["grant"]] = doc["key"]
            else:
                unit = doc["key"], row["locator"]
                missing.setdefault(unit, []).append(row["grant"])
    for size in range(len(missing) + 1):
        for choice in combinations(sorted(missing), size):
            extra = {p: key for key, loc in choice for p in missing[key, loc]}
            yield choice, dialogue.close(local=fixed | extra)


class PassageRestoration(unittest.TestCase):
    def setUp(self):
        self.restore = getattr(crosswalk, "minimum_passage_additions", None)
        self.assertTrue(callable(self.restore), "missing minimum_passage_additions")

    def test_tied_grant_and_different_proofs(self):
        docs = ("451", "553")
        trials = dict(forward_trials(docs))
        self.assertEqual(len(trials), 256)
        self.assertEqual(set(trials[()]) & {"union", "!fusion", "!divided"},
                         {"!fusion", "!divided"})
        for sign in ("union", "united"):
            self.assertEqual(dialogue.status(trials[()], sign), "open")
            winners = [choice for choice, known in trials.items() if sign in known]
            best = min(map(len, winners))
            expected = tuple(choice for choice in winners if len(choice) == best)
            self.assertEqual(expected, ((CONFESSION,), (UNION,)))
            self.assertEqual(self.restore(sign, docs=reversed(docs)), expected)
        self.assertIn("count(subjects,one)", trials[(UNION,)])
        self.assertEqual(trials[(UNION,)]["!fusion"].origin, "451")
        self.assertEqual(set(trials[max(trials, key=len)]), set(dialogue.close(docs)))

    def test_registered_answer_keeps_both_passages(self):
        row, = (r for r in crosswalk.build("06")["rows"] if r["line"] == 5)
        answer, = row["answers"]
        self.assertEqual((answer["documents"], answer["query"], answer["verdict"]),
                         (["553"], "united", "supported"))
        leaves = {s["literal"]: (s["document"], s["locator"])
                  for s in answer["lemmas"] if s["kind"] == "document"}
        self.assertEqual(leaves, {"union": UNION, "!divided": UNION, "!fusion": EXCLUSIONS})
        self.assertEqual(self.restore(answer["query"], docs=answer["documents"]),
                         ((UNION, EXCLUSIONS),))

    def test_isolation_and_already_covered_signs(self):
        self.assertEqual(self.restore("union", docs=["451"]), ((CONFESSION,),))
        self.assertEqual(self.restore("!fusion", docs=["451"]), ((),))
        self.assertEqual(self.restore("fusion", docs=["451"]), ())
        self.assertEqual(self.restore("union", docs=["Vincent14", "451"]), ((),))
        self.assertEqual(self.restore("united", docs=["Vincent14"]), ())
        self.assertEqual(self.restore("united", docs=["Vincent14", "451"]), ((),))
        for docs, expected in [(("451",), "open"), (("Vincent14",), "open"),
                               (("451", "Vincent14"), "supported")]:
            _, linked = next(forward_trials(docs))
            self.assertEqual(dialogue.status(linked, "united"), expected)
        self.assertEqual(self.restore("suffered(word,human)", docs=["Leo28"]), ((),))

    def test_longer_incomparable_route_and_cutoff(self):
        trials = dict(forward_trials(["553"]))
        title = "theotokos(mary)"
        indirect = (("553", "Anathema 10"), ("553", "Anathemas 2–3"))
        self.assertIn(title, trials[indirect])
        for unit in indirect:
            self.assertNotIn(title, trials[(unit,)])
        self.assertEqual(self.restore(title, docs=["553"]), ((("553", "Anathema 6"),),))
        with self.assertRaises(ValueError):
            self.restore("union", docs=["451", "553"], max_checks=0)


class JointPassageRestoration(unittest.TestCase):
    def setUp(self):
        self.restore = getattr(crosswalk, "minimum_joint_passage_additions", None)
        self.assertTrue(callable(self.restore), "missing minimum_joint_passage_additions")

    def test_title_with_birth_and_divinity(self):
        docs = ("553",)
        title, birth, divine = "theotokos(mary)", "born(word,mary,human)", "god(word)"
        births = ("553", "Anathemas 2–3")
        direct = ("553", "Anathema 6")
        ten = ("553", "Anathema 10")
        trials = dict(forward_trials(docs))
        self.assertEqual(len(trials), 64)
        self.assertFalse(trials[()])
        self.assertEqual(set(trials[max(trials, key=len)]), set(dialogue.close(docs)))
        for signs, expected in [
            ((title,), ((direct,),)),
            ((birth,), ((births,),)),
            ((divine,), ((ten,),)),
            ((title, birth), ((ten, births), (direct, births))),
            ((title, birth, divine), ((ten, births),)),
        ]:
            with self.subTest(signs=signs):
                winners = [units for units, known in trials.items() if set(signs) <= known.keys()]
                best = min(map(len, winners))
                minima = tuple(units for units in winners if len(units) == best)
                self.assertEqual(minima, expected)
                self.assertEqual(self.restore(reversed(signs), docs=docs), minima)

    def test_joint_links_unreachable_and_budget(self):
        for invalid in ([], "union"):
            with self.assertRaises(ValueError):
                self.restore(invalid, docs=["553"])
        self.assertEqual(self.restore(["!fusion", "united"], docs=["451", "Vincent14"]), ((),))
        self.assertEqual(self.restore(["!fusion", "union"], docs=["451"]), ((CONFESSION,),))
        self.assertEqual(self.restore(["!fusion", "fusion"], docs=["451"]), ())
        signs = ("union", "!divided")
        # Two grants, one joint step and two unions, even at a shared locator.
        with self.assertRaisesRegex(ValueError, "Incomplete passage search"):
            self.restore(signs, docs=["553"], max_checks=4)
        self.assertEqual(self.restore(signs, docs=["553"], max_checks=5), ((UNION,),))
        self.assertEqual(self.restore(["union", "union"], docs=["553"], max_checks=1),
                         ((UNION,),))
