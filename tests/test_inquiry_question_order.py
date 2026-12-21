"""Compare reachable Session states with an independent count of saved readings."""
from collections import Counter, deque
from itertools import combinations, product
import unittest

from casaubon.dialogue import Session
from casaubon.registry import ROOT


PAPER = ROOT / "docs/research/question-order.md"
START = ("use 681", "B uses none")
N, P = "B read will natural", "B read will personal"
C, W = "B uses 2014", "B uses none"
Q, T = "B ? one will", "B ? count(personalwills,one)"
LIMIT = 2


def replay(lines):
    session = Session()
    answers = []
    for line in lines:
        report = session.turn(line)
        if " ? " in line:
            answers.append(report[0].split()[0])
    return session, answers


def frames(session):
    return tuple((voices["B"].lexicon.get("will"), bool(voices["B"].books))
                 for _, voices in [*session.stack, (session.books, session.voices)])


def possible(depth):
    # From the first resolution inward each frame must have some reading.
    size = depth + 1
    for blank in range(size + 1):
        for senses in product(("natural", "personal"), repeat=size - blank):
            for books in product((False, True), repeat=size):
                yield tuple(zip((None,) * blank + senses, books))


def expected(frame):
    sense, cairo = frame
    typed = "SUPPORTED" if cairo else "OPEN"
    return ({None: "AMBIGUOUS", "natural": "OPPOSED", "personal": typed}[sense], typed)


class QuestionOrder(unittest.TestCase):
    def setUp(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        self.paper = PAPER.read_text(encoding="utf-8")

    def test_exchange_and_controls(self):
        case = (ROOT / "sources/07-wills/dialogue.txt").read_text(encoding="utf-8")
        lines = case.splitlines()
        self.assertEqual([replay(lines[:i])[1][-1] for i in (3, 5, 11, 14)],
                         ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
        rows = [
            ((C, P, Q, W, Q, T), ["SUPPORTED", "OPEN", "OPEN"]),
            ((C, W, Q, P, Q, T), ["AMBIGUOUS", "OPEN", "OPEN"]),
            ((N, "push", C, P, "pop", Q, T), ["OPPOSED", "OPEN"]),
            ((N, "push", C, "pop", P, Q, T), ["OPEN", "OPEN"]),
            (("push", C, P, Q, "pop", T), ["SUPPORTED", "OPEN"]),
            ((C, "push", P, Q, "pop", T), ["SUPPORTED", "SUPPORTED"]),
            (("push", C, "pop", T), ["OPEN"]),
            ((C, "push", "pop", T), ["SUPPORTED"]),
        ]
        endpoints = []
        for script, answers in rows:
            session, actual = replay(START + script)
            self.assertEqual(actual, answers)
            self.assertFalse(session.stack)
            endpoints.append(frames(session))
        self.assertEqual(endpoints[0], endpoints[1])
        self.assertNotEqual(endpoints[2], endpoints[3])
        self.assertEqual(endpoints[4:6], endpoints[6:])
        for trial, answer in [(("push", "pop", T), "OPEN"), ((C, T), "SUPPORTED")]:
            self.assertEqual(replay(START + trial)[1], [answer])
        self.assertIn("\n".join(START + rows[4][0]), self.paper)
        self.assertIn("\n".join(START + rows[5][0]), self.paper)

    def test_shortest_distinguishing_continuations(self):
        # Explore transitions, then refine by what a query can see after k moves.
        pending = deque([START])
        edges, answers = {}, {}
        while pending:
            path = pending.popleft()
            session, _ = replay(path)
            state = frames(session)
            if state in edges:
                continue
            edges[state] = {}
            answers[state] = tuple(session.turn(q)[0].split()[0] for q in (Q, T))
            self.assertEqual(answers[state], expected(state[-1]))
            self.assertEqual(frames(session), state)
            moves = [N, P, C, W]
            if session.stack:
                moves.append("pop")
            if len(session.stack) < LIMIT:
                moves.append("push")
            for move in moves:
                child = path + (move,)
                target = frames(replay(child)[0])
                edges[state][move] = target
                if target not in edges:
                    pending.append(child)

        for state, moves in edges.items():
            if "pop" in moves:
                self.assertEqual(moves["pop"], state[:-1])
            for read in (N, P):
                for book in (C, W):
                    self.assertEqual(edges[moves[read]][book], edges[moves[book]][read])
                if "pop" in moves:
                    before = edges[moves[read]]["pop"]
                    after = edges[moves["pop"]][read]
                    self.assertEqual(answers[before][1], answers[after][1])
                    self.assertEqual(before == after, state[-2][0] == read.split()[-1])

        colors = answers
        levels = [colors]
        for _ in range(LIMIT):
            colors = {s: (colors[s], tuple(colors[t] for t in edges[s].values()))
                      for s in edges}
            levels.append(colors)
        table = []
        for depth in range(LIMIT + 1):
            states = set(possible(depth))
            self.assertEqual(states, {s for s in edges if len(s) == depth + 1})
            counts = Counter()
            for a, b in combinations(states, 2):
                first = next(i for i in range(depth + 1) if a[-1-i] != b[-1-i])
                self.assertEqual([level[a] != level[b] for level in levels],
                                 [k >= first for k in range(LIMIT + 1)])
                counts[first] += 1
            table.append((depth, len(states), counts[0], counts[1], counts[2]))
        self.assertEqual(table, [(0, 6, 15, 0, 0), (1, 28, 316, 62, 0),
                                 (2, 120, 5616, 1272, 252)])
        self.assertIn("\n".join("| " + " | ".join(map(str, row)) + " |"
                                for row in table), self.paper)
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        table_text = index.partition("## Investigations")[2].strip().partition("\n\n")[0]
        self.assertIn("| [Can withdrawing a grant change the answer to “one will”?]"
                      "(question-order.md) | Reading and clearing Cairo commute. "
                      "In 252 pairs two discharges are needed to reveal a difference. "
                      "| [Order test](../../tests/test_inquiry_question_order.py) |", table_text)
