"""Can a record of rebuttals determine which replies explain the plural?"""
from pathlib import Path
import unittest

from casaubon.plurals import adequacy_rules, creation_replies
from casaubon.theory import closure


def scores(turns, anticipate):
    rules = adequacy_rules(allow_later_generation=anticipate)
    result = {}
    for name, grants in turns.items():
        facts = closure(grants, rules)
        result[name] = ("rebuttal" in facts, "explanation" in facts)
    return result


def fibres(rows):
    result = {}
    for observed, target in rows:
        result.setdefault(observed, set()).add(target)
    return result


class ExplanationTests(unittest.TestCase):
    def test_two_audiences(self):
        turns = creation_replies()["Genesis Rabbah 8.9"]
        strict, broad = [scores(turns, choice) for choice in (False, True)]
        self.assertEqual(strict, {"visitors": (True, False), "students": (False, False)})
        self.assertEqual(broad, {"visitors": (True, False), "students": (False, True)})
        self.assertEqual(fibres(strict.values()), {True: {False}, False: {False}})
        self.assertEqual(fibres(broad.values()), {True: {False}, False: {True}})
        self.assertEqual(fibres([*strict.values(), *broad.values()]),
                         {True: {False}, False: {False, True}})
        # Retain the entire labelled observation in the Agda example.
        profiles = [tuple(zip(rows["visitors"], rows["students"]))
                    for rows in (strict, broad)]
        self.assertEqual(fibres(profiles),
                         {(True, False): {(False, False), (False, True)}})

        # Only this hypothetical visitor reply contains both sets of grounds.
        trial = {"extended": turns["visitors"] | turns["students"]}
        self.assertEqual(scores(trial, False)["extended"], strict["visitors"])
        extended = scores(trial, True)["extended"]
        self.assertEqual(fibres([broad["visitors"], extended]), {True: {False, True}})

    def test_consultation(self):
        control = creation_replies()["Sanhedrin 38b"]
        for choice in (False, True):
            self.assertEqual(scores(control, choice),
                             {"objection": (True, False), "why_plural": (False, True)})

    def test_agda_audience_profiles(self):
        module = Path(__file__).resolve().parents[1] / "agda/Observations.agda"
        self.assertTrue(module.is_file(), module)
        body = module.read_text(encoding="utf-8").partition(
            "module TwoAudiences where")[2].split("\nmodule ", 1)[0]
        lines = [" ".join(line.split()) for line in body.splitlines()]
        turns = creation_replies()["Genesis Rabbah 8.9"]
        for choice, name in ((False, "first-pair"), (True, "descendants")):
            with self.subTest(choice=choice):
                rows = scores(turns, choice)
                allow = str(choice).lower()
                rebuttal, explanation = (
                    " , ".join(str(bit).lower() for bit in pair)
                    for pair in zip(rows["visitors"], rows["students"])
                )
                # Instantiate the two simple Agda equations, preserving audience order.
                for task, expected in (("rebuttal", rebuttal), ("explanation", explanation)):
                    prefix = f"{task} allow = "
                    actual = [line.removeprefix(prefix).replace("allow", allow)
                              for line in lines if line.startswith(prefix)]
                    self.assertEqual(actual, [expected], task)
                self.assertIn(f"{name} : (rebuttal {allow} , explanation {allow}) "
                              f"≡ (({rebuttal}) , ({explanation}))", lines)
                self.assertIn(f"{name} = refl", lines)

    def test_article_and_proof(self):
        root = Path(__file__).resolve().parents[1]
        article = root / "docs/research/observations.md"
        module = root / "agda/Observations.agda"
        for path in (article, module):
            self.assertTrue(path.is_file(), path)
        section = article.read_text(encoding="utf-8").partition(
            "## Does a rebuttal explain the plural?")[2].split("\n##", 1)[0]
        turns = creation_replies()["Genesis Rabbah 8.9"]
        for choice, scope in enumerate(("First pair alone", "Includes descendants")):
            rows = scores(turns, bool(choice))
            rebuttal, explanation = (tuple(map(int, pair)) for pair in
                                     zip(rows["visitors"], rows["students"]))
            self.assertIn(f"| {scope} | {rebuttal} | {explanation} |", section)
        proof = module.read_text(encoding="utf-8")
        for name, result in (("OnImage", "criterion"), ("TwoAudiences", "obstruction")):
            self.assertIn(f"`{name}.{result}`", section)
            body = proof.partition(f"module {name} ")[2].split("\nmodule ", 1)[0]
            self.assertRegex(body, rf"(?m)^  {result} :")
