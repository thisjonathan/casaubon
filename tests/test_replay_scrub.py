"""Inspect consecutive snapshots, including the transition out of a scope."""
import unittest

from casaubon import replay_html
from casaubon.registry import CASES


class ReplayScrubTests(unittest.TestCase):
    def pages(self, lines):
        steps = replay_html.trace(lines)
        html = replay_html.render("trial", "What changed?", steps)
        nav = html.split("<nav")[-1].split("</nav>")[0]
        self.assertIn('id="speaker"', nav)
        self.assertIn('href="#line-1"', nav)
        return [part.split("</article>")[0] for part in html.split("<article ")[1:]]

    def test_wills(self):
        pages = self.pages(CASES["07"].path.read_text(encoding="utf-8").splitlines())
        self.assertIn("AMBIGUOUS", pages[2])
        self.assertNotIn("Evidence changed", pages[2])
        self.assertNotIn("will = natural", pages[2])
        self.assertIn("Reading will · none → natural", pages[3])
        self.assertNotIn("2014", pages[10])
        self.assertIn("OPEN", pages[10])
        a, b = pages[12].split("<section>")[1:]
        self.assertNotIn("2014", a)
        self.assertIn("Supplementary documents · none → 2014", b)
        self.assertIn("count(personalwills,one)  ←  2014 · §8", b)
        self.assertIn("SUPPORTED", pages[13])
        self.assertNotIn("Evidence changed", pages[13])

    def test_filtered_pooled_proof_keeps_hypothetical_origin(self):
        page = self.pages(["Third uses 681", "Monothelite + count(naturalwills,one)",
                           "Third&Monothelite ? count(naturalwills,two)"])[-1]
        # Selecting Third hides Monothelite's section but leaves the move visible.
        move, state = page.split("<aside>")
        self.assertIn("<strong>BOTH</strong>", move)
        self.assertIn("count(naturalwills,two)  ←  681 · Exposition, natural volitions and action", move)
        self.assertIn("!count(naturalwills,two)  ←  naturalwillsOneExcludesTwo", move)
        self.assertIn("count(naturalwills,one)  ←  Monothelite, turn 2", move)
        self.assertIn("Direct signed grants", state)
        self.assertIn("Premises marked with a turn number are hypothetical.", move)

    def test_counterpositions_qualify_only_the_count_in_dispute(self):
        pages = self.pages(CASES["11"].path.read_text(encoding="utf-8").splitlines())
        for line, faculty, origin in (
            (40, "naturalwills", "Monothelite, turn 38"),
            (41, "operations", None),
            (42, "naturalwills", None),
            (43, "operations", "Monoenergist, turn 39"),
        ):
            with self.subTest(line=line):
                move = pages[line - 1].split("<aside>")[0]
                self.assertIn(f"count({faculty},two)  ←  681 · Exposition, natural volitions and action", move)
                if origin:
                    self.assertIn("<strong>BOTH</strong>", move)
                    self.assertIn(f"count({faculty},one)  ←  {origin}", move)
                    self.assertIn("Premises marked with a turn number are hypothetical.", move)
                else:
                    self.assertIn("<strong>SUPPORTED</strong>", move)
                    self.assertEqual(move.count("<pre>"), 1)
                    self.assertNotIn("hypothetical", move.lower())

    def test_requested_rule_alone_uses_turn_premises(self):
        page = self.pages(["use 681", "A + born(child,mary,human)",
                           "A + sameperson(child,word)", "A by title"])[-1]
        move = page.split("<aside>")[0]
        disclosure, judgment = move.split("</details>")
        self.assertIn("requested rule", disclosure)
        self.assertIn("born(child,mary,human)  ←  A, turn 2", disclosure)
        self.assertIn("theotokos(mary)  ←  681 · Exposition", judgment)
        self.assertNotIn(", turn ", judgment)
        self.assertIn("Premises marked with a turn number are hypothetical.", move)

    def test_withdrawn_proof_keeps_hypothetical_origin(self):
        page = self.pages(["push", "B + fusion", "pop"])[-1]
        self.assertIn("No speakers in scope.", page)
        departed = page.split('<div class="departed">')[1]
        self.assertIn("Commitment fusion · B, turn 2 → none", departed)
        self.assertIn("<b>Before only</b><pre>fusion  ←  B, turn 2</pre>", departed)
        self.assertIn("Premises marked with a turn number are hypothetical.", departed)

    def test_nested_restoration(self):
        pages = self.pages(["A read will natural", "A - fusion", "push",
                            "A read will personal", "A - fusion", "push",
                            "a + fusion", "pop", "pop", "A ~ fusion"])
        self.assertNotIn("turn 5", "".join(pages[:4]))
        self.assertIn("Commitment !fusion · A, turn 2 → A, turn 5", pages[4])
        self.assertIn("Speaker a left scope", pages[7])
        self.assertIn("Commitment fusion · a, turn 7 → none", pages[7])
        self.assertIn("Reading will · personal → natural", pages[8])
        self.assertIn("Commitment !fusion · A, turn 5 → A, turn 2", pages[8])
        self.assertIn("!fusion  ←  A, turn 2", pages[8])
        self.assertNotIn("turn 5", pages[9])
        self.assertNotIn("Evidence changed", pages[9])

    def test_shared_order_changes_premise_without_changing_rule(self):
        pages = self.pages(["A ~ union", "use 681 2014", "use 2014 681", "use none"])
        self.assertIn("Shared · 681, 2014 → 2014, 681", pages[2])
        proofs = pages[2].split("<section>")[1]
        self.assertEqual(proofs.count("united  ←  united ·"), 2)
        self.assertLess(proofs.index("\n  union  ←  681"), proofs.index("\n  union  ←  2014"))
        self.assertIn("Before only", pages[3])
        self.assertNotIn("After only", pages[3])

    def test_no_judgments_and_no_future_speaker(self):
        pages = self.pages(["", "A by title", "A ~ fusion", "A ? one will", "B + fusion"])
        for page in pages[:4]:
            self.assertNotIn("<strong>", page)
            self.assertNotIn("B, turn", page)
            self.assertNotIn('class="speaker-id">B', page)
            self.assertNotIn("Evidence changed", page)
        self.assertIn("After only", pages[4])
