"""Which part of the creed supplies each answer about the Son?"""
import unittest

from casaubon import catalog, crosswalk


BEGETTING = "begotten(word,father)"
DENIAL = "!priorabsence(word)"
PROFESSION = ("325", "Profession §1")
ANATHEMAS = ("325", "Closing anathemas §2")


def sources(steps):
    return [step["local"] if "local" in step else (step["document"], step["locator"])
            for step in steps]


class NicaeaSonTests(unittest.TestCase):
    def setUp(self):
        self.entries = {e.id: e for e in catalog.load() if e.document == "325"}

    def only(self, *free):
        return crosswalk.PassageReading(without_links={
            (entry.id, sign) for entry in self.entries.values() if entry.id not in free
            for sign in entry.grants
        })

    def recover(self, expected, *readings):
        answers = crosswalk.minimum_passages_across_readings(
            (BEGETTING, DENIAL), docs=("325",), readings=readings)
        self.assertEqual(set(answers), {expected})
        graphs = answers[expected]
        self.assertEqual(len(graphs), len(readings))
        for graph in graphs:
            self.assertEqual(sources(graph[BEGETTING]), [PROFESSION])
        return graphs

    def test_joint_recovery_and_sources(self):
        greek = self.entries["nicaea-son"].grants
        self.assertEqual(set(greek), {"!created(word)", "sameessence(word,father)"})
        self.assertCountEqual(self.entries["nicaea-latin"].grants, greek)

        for free in (("nicaea-son",), ("nicaea-son", "nicaea-latin")):
            with self.subTest(free=free):
                graph, = self.recover((ANATHEMAS, PROFESSION), self.only(*free))
                self.assertEqual(sources(graph[DENIAL]), [ANATHEMAS])

        graph, = self.recover((PROFESSION,), crosswalk.PassageReading())
        self.assertEqual(sources(graph[DENIAL]), ["nicaea-before"])

    def test_shared_passage_keeps_independent_citations(self):
        restricted, full = self.recover(
            (ANATHEMAS, PROFESSION), self.only("nicaea-son"), crosswalk.PassageReading())
        self.assertCountEqual(sources(full[DENIAL]), [ANATHEMAS, "nicaea-before"])
        self.assertEqual(sources(restricted[DENIAL]), [ANATHEMAS])

        # Mark the wider citation as redundant only in the full reader's copy.
        wider, = (step for step in full[DENIAL] if "document" in step)
        wider["redundant"] = True
        self.assertNotIn("redundant", restricted[DENIAL][0])
