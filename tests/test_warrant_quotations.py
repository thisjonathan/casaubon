"""Whose commitment survives the conditional in Against the Arians I?

Greek excerpts from Bright I §§11, 20, First1KGreek, CC BY-SA 4.0.
See docs/history/countervoice.md for edition links and reading conventions.
"""
import unittest

from casaubon import dialogue, patristics, provenance, theory
from casaubon.registry import DOCS


P = "priorabsence(word)"
Q = "truth was not always in God"
WRITTEN = ("arians-1", "11", 734, 782)
IF = ("arians-1", "20", 1105, 1140)
THEN = ("arians-1", "20", 1143, 1173)
REPLY = ("arians-1", "20", 1175, 1249)
READING = (
    ("Opponents", "affirm", P, WRITTEN),
    ("Athanasius", "quote", P, IF),
    ("Athanasius", "press", Q, THEN),
    ("Athanasius", "deny", Q, REPLY),
)


class QuotationTests(unittest.TestCase):
    def test_passages(self):
        sections = patristics.read_edition("arians-1")[2]
        clause = "οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ"
        expected = [
            "γράφοντες εἰρήκατε, ‘ " + clause,
            "Εἰ γὰρ ‘ " + clause,
            "οὐκ ἦν ἀεὶ ἐν τῷ Θεῷ ἡ ἀλήθεια",
            "Ἀλλὰ τοῦτο λέγειν οὐ θέμις· τοῦ γὰρ Πατρὸς ὄντος, ἦν ἀεὶ ἐν αὐτῷ ἡ ἀλήθεια",
        ]
        for (_, _, _, (key, ref, start, end)), words in zip(READING, expected, strict=True):
            self.assertEqual(key, "arians-1")
            self.assertEqual(sections[ref][start:end], words)

    def test_scope_and_speaker(self):
        self.assertTrue(callable(getattr(provenance, "voice_trace", None)), "voice_trace")
        trace = provenance.voice_trace
        self.assertEqual(trace(READING, P), {
            "affirm": [("Opponents", WRITTEN)], "quote": [("Athanasius", IF)],
            "press": [], "deny": []})
        self.assertEqual(trace(READING, Q), {
            "affirm": [], "quote": [], "press": [("Athanasius", THEN)],
            "deny": [("Athanasius", REPLY)]})
        # Changing the reported voice alone cannot manufacture assent.
        quoted = (("Opponents", "quote", P, IF),)
        self.assertEqual(trace(quoted, P)["affirm"], [])
        self.assertEqual(trace(READING[1:], P)["affirm"], [])
        self.assertEqual(trace(READING[:-1], Q)["deny"], [])

        concession = (*READING[:2], ("Opponents", "affirm", Q, THEN), READING[-1])
        self.assertEqual(trace(concession, Q)["affirm"], [("Opponents", THEN)])
        self.assertEqual(trace(concession, Q)["deny"], trace(READING, Q)["deny"])
        # Keep act, target and location fixed. Only the rebutter changes.
        moved = (*READING[:-1], ("Opponents", "deny", Q, REPLY))

        def commitments(rows, speaker):
            evidence = trace(rows, Q, speaker=speaker)
            return {act for act in ("affirm", "deny") if evidence[act]}

        self.assertEqual([commitments(rows, "Opponents")
                          for rows in (READING, concession, moved)],
                         [set(), {"affirm"}, {"deny"}])
        self.assertEqual(commitments(READING, "Athanasius"), {"deny"})
        self.assertEqual(commitments(moved, "Athanasius"), set())
        # A name index that treats every use as assent creates a false clash.
        flattened = (*READING[:2], ("Athanasius", "affirm", Q, THEN), READING[-1])
        self.assertEqual(commitments(flattened, "Athanasius"), {"affirm", "deny"})
        self.assertEqual(trace(moved, Q)["deny"], [("Opponents", REPLY)])
        self.assertEqual(trace(moved, P), trace(READING, P))
        for rows in (READING, moved):
            self.assertEqual([loc for _, loc in trace(rows, Q)["deny"]], [REPLY])
        with self.assertRaises(ValueError):
            trace([("Opponents", "admit?", P, IF)], P)

    def test_independent_controls(self):
        self.assertNotIn("arians-1", DOCS)
        for key, sign, locator in (
            ("Arius", P, "Church History I.4, close of letter"),
            ("325", "!" + P, "Closing anathemas §2"),
        ):
            self.assertEqual(DOCS[key].claims[sign], locator)
            known = theory.closure(DOCS[key].claims)
            self.assertEqual(known & {P, "!" + P}, {sign})
            self.assertEqual(set(dialogue.close((key,))), known)
        # Empty initial context, explicit formula, no phrase readings.
        moves = [f"A ~ {P}", f"A ? {P}", f"A - {P}", f"A ? {P}"]
        for lines in (moves, moves[1:]):
            session = dialogue.run(lines, quiet=True)
            self.assertEqual([s[:4] for s in session.samples], [
                ((), (), P, "open"), ((), (), "!" + P, "open"),
                ((), ("!" + P,), P, "opposed")])
            self.assertFalse(session.stack)

    def test_trace_against_dialogue(self):
        self.assertTrue(callable(getattr(provenance, "voice_trace", None)), "voice_trace")
        # A constructed denial of P, independent of the Greek refusal of Q.
        acts = [("A", "quote", P, 1), ("A", "deny", P, 2), ("B", "affirm", P, 3)]
        moves = [f"A ~ {P}", f"A - {P}", f"B + {P}"]
        session = dialogue.run(moves, quiet=True)
        for speaker, people in (("A", ["A"]), ("B", ["B"]), (None, ["A", "B"])):
            trace = provenance.voice_trace(acts, P, speaker=speaker)
            grants = {sign for act, sign in (("affirm", P), ("deny", "!" + P)) if trace[act]}
            docs, local = session.context(people)
            self.assertFalse(docs)
            self.assertEqual(grants, set(local))
