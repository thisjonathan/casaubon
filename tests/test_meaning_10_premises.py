import unittest

from casaubon import readings


class LocalReadingTests(unittest.TestCase):
    def test_signed_suffering_and_title_in_three_local_contexts(self):
        self.assertTrue(hasattr(readings, "local_reading_comparison"))
        questions = ["God suffered", "theotokos(mary)", "!God suffered", "!theotokos(mary)"]
        flesh, divine = {"suffering": "flesh"}, {"suffering": "divinity"}
        identity = {"sameperson(child,word)": "B"}
        passion = {**identity, "suffered(child,human)": "hypothetical"}
        pooled = {**identity, "born(child,mary,human)": "A", "god(word)": "B"}
        human, deity = "suffered(word,human)", "suffered(word,divine)"
        title = "theotokos(mary)"

        def answers(rows, side):
            return [(r[side]["claim"], r[side]["verdict"]) for r in rows]

        for local, positive, negative, mother, denial in (
            (identity, "open", "open", "open", "open"),
            (passion, "supported", "opposed", "open", "open"),
            (pooled, "open", "open", "supported", "opposed"),
        ):
            with self.subTest(local=local):
                rows = readings.local_reading_comparison(questions, local, flesh, divine)
                self.assertEqual([(r["position"], r["question"]) for r in rows],
                                 list(enumerate(questions, 1)))
                self.assertEqual(answers(rows, "left"),
                                 [(human, positive), (title, mother),
                                  ("!" + human, negative), ("!" + title, denial)])
                self.assertEqual(answers(rows, "right"),
                                 [(deity, "open"), (title, mother),
                                  ("!" + deity, "open"), ("!" + title, denial)])

        delta = readings.reading_delta(questions, "431", flesh, divine)
        self.assertEqual([r["position"] for r in delta], [1, 3])
        self.assertEqual(answers(delta, "left"), [(human, "supported"), ("!" + human, "opposed")])
        self.assertEqual(answers(delta, "right"), [(deity, "opposed"), ("!" + deity, "supported")])
        with self.assertRaises(ValueError):
            readings.reading_delta(questions, None, flesh, divine)

    def test_missing_reading_and_repeated_occurrences(self):
        self.assertTrue(hasattr(readings, "local_reading_comparison"))
        compare = readings.local_reading_comparison
        questions = [" One WILL ", " One WILL "]
        rows = compare(questions, {}, {}, {"will": "personal"})
        self.assertEqual(rows, [
            {"position": i, "question": q,
             "left": {"claim": None, "verdict": None, "ambiguous": True},
             "right": {"claim": "count(personalwills,one)", "verdict": "open", "ambiguous": False}}
            for i, q in enumerate(questions, 1)
        ])
        with self.assertRaises(ValueError):
            compare(questions, {}, {}, {"nature": "personal"})
        with self.assertRaises(ValueError):
            compare(questions, {"God suffered": "B"}, {}, {})
