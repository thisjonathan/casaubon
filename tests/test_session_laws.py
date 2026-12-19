"""Session laws for a finite language. Only Session is imported from the engine."""
from dataclasses import dataclass, replace
from itertools import product
import unittest

from casaubon.dialogue import Session


NATURAL = "count(naturalwills,one)"
PERSONAL = "count(personalwills,one)"
TWO = "count(principles,two)"
# Cases 07 and 13 projected onto the counts reachable in these scripts.
PAIRS = ((NATURAL, "count(naturalwills,two)"),
         (PERSONAL, "count(personalwills,two)"),
         ("count(principles,one)", TWO))
GRANTS = {"681": (PAIRS[0][1],), "2014": (PAIRS[0][1], PERSONAL),
          "Quicumque": (), "Augustine5": (PAIRS[2][0],)}
POOLS = ("A&B", "B&A")


@dataclass(frozen=True)
class Voice:
    books: tuple = ()
    reading: str | None = None
    claims: tuple = ()


def books(body):
    return () if body == "none" else tuple(body.split())


def context(shared, voices, names):
    docs = list(shared)
    local = {}
    for name in names.split("&"):
        for book in voices[name].books:
            if book not in docs:
                docs.append(book)
        # First speaker wins ties, latest turn wins within that voice.
        for claim, origin in voices[name].claims:
            if claim not in local:
                local[claim] = origin
    return tuple(docs), local


def evidence(docs, local):
    facts = set(local)
    for book in docs:
        facts.update(GRANTS[book])
    for one, two in PAIRS:
        if one in facts:
            facts.add("!" + two)
        if two in facts:
            facts.add("!" + one)
    return facts


def conflicts(facts):
    return {p for p in facts if "!" + p in facts}


class Oracle:
    """Each level binds names to immutable values. History spans all levels."""

    def __init__(self):
        self.frames = [((), {})]
        self.samples = []

    def record(self, line, names, query):
        docs, local = context(*self.frames[-1], names)
        facts = evidence(docs, local)
        opposite = query[1:] if query.startswith("!") else "!" + query
        verdict = ("open", "supported", "opposed", "both")[
            (query in facts) + 2 * (opposite in facts)]
        self.samples.append((docs, tuple(local), query, verdict,
                             f"trial line {line}, {names.replace('&', ' & ')}"))
        return facts

    def header(self):
        _, _, query, verdict, _ = self.samples[-1]
        return f"{verdict.upper()}  {query}"

    def move(self, line, command):
        shared, voices = self.frames[-1]
        if command == "push":
            self.frames.append((shared, voices.copy()))
            return
        if command == "pop":
            self.frames.pop()
            return
        if command.startswith("use "):
            self.frames[-1] = (books(command[4:]), voices)
            return
        name, op, body = command.split(" ", 2)
        if name in POOLS:
            self.record(line, name, body)
            return self.header()
        voice = voices.setdefault(name, Voice())
        if op == "uses":
            voices[name] = replace(voice, books=books(body))
            return
        if op == "read":
            voices[name] = replace(voice, reading=body.split()[1])
            return
        if body == "one will":
            if voice.reading is None:
                return "AMBIGUOUS"
            body = {"natural": NATURAL, "personal": PERSONAL}[voice.reading]
        if op == "~":
            return f"REPORTED  {body}  (no commitment)"
        query = "!" + body if op == "-" else body
        before = self.record(line, name, query)
        header = self.header()
        if op in ("+", "-"):
            claims = dict(voice.claims)
            claims[query] = f"{name}, turn {line}"
            voices[name] = replace(voice, claims=tuple(claims.items()))
            after = evidence(*context(shared, voices, name))
            for clash in sorted(conflicts(after) - conflicts(before)):
                self.record(line, name, clash)
            return "BEFORE COMMITMENT  " + header
        return header


def observe(shared, voices):
    return shared, {name: (v.books, v.lexicon, tuple(v.claims.items()))
                    for name, v in voices.items()}


def expected_frame(shared, voices):
    return shared, {name: (v.books, {"will": v.reading} if v.reading else {}, v.claims)
                    for name, v in voices.items()}


def deletions(commands):
    """Delete a turn or matching delimiters, keeping pooled questions legal."""
    openings = []
    for i, command in enumerate(commands):
        if command == "push":
            openings.append(i)
            continue
        if command == "pop":
            j = openings.pop()
            yield commands[:j] + commands[j + 1:i] + commands[i + 1:]
            continue
        candidate = commands[:i] + commands[i + 1:]
        model = Oracle()
        for line, move in enumerate(candidate, 1):
            if move.split()[0] in POOLS and len(model.frames[-1][1]) < 2:
                break
            model.move(line, move)
        else:
            yield candidate


class SessionLaws(unittest.TestCase):
    def replay(self, commands):
        session = Session(label="trial")
        model = Oracle()
        for line, command in enumerate(commands, 1):
            answer = model.move(line, command)
            self.checking = "turn"
            reply = session.turn(command)
            self.checking = "reply"
            if answer == "AMBIGUOUS":
                self.assertTrue(reply[0].startswith("AMBIGUOUS  "))
            elif answer:
                self.assertEqual(reply[0], answer)
            self.checking = "line"
            self.assertEqual(session.line, line)
            self.checking = "frames"
            self.assertEqual([observe(*frame) for frame in session.stack] +
                             [observe(session.books, session.voices)],
                             [expected_frame(*frame) for frame in model.frames])
            shared, voices = model.frames[-1]
            for names in (*voices, *POOLS):
                people = names.split("&")
                if voices.keys() >= set(people):
                    self.checking = "context"
                    self.assertEqual(session.context(people), context(shared, voices, names))
            self.checking = "history"
            self.assertEqual(session.samples, model.samples)
        self.checking = "balance"
        self.assertEqual(session.stack, [])

    def check_script(self, commands):
        try:
            self.replay(commands)
        except (AssertionError, ValueError) as error:
            # Failure only. Replay from empty to recompute lines and provenance.
            original, check = commands, self.checking
            while True:
                for smaller in deletions(commands):
                    try:
                        self.replay(smaller)
                    except (AssertionError, ValueError) as failure:
                        if self.checking != check or type(failure) is not type(error):
                            continue
                        commands, error = smaller, failure
                        break
                else:
                    break
            self.fail(f"{check}: {error}\nOriginal:\n" + "\n".join(original) +
                      "\nDeletion-minimal witness:\n" + "\n".join(commands))

    def test_will_readings(self):
        self.check_script(("use 681", "A ? one will", "A read will natural",
                           "A ? one will", "B read will personal", "B ? one will",
                           "B uses 2014", "B ? one will"))

    def test_procession(self):
        # Case 13, retaining the two participants in the trial.
        self.check_script(("B uses Quicumque", f"B ? {TWO}", "A uses Augustine5",
                           f"A ? {TWO}", "push", f"B + {TWO}", f"B&A ? {TWO}",
                           "pop", f"B&A ? {TWO}"))

    def test_declarations_and_duplicate_origins(self):
        self.check_script(("push", "B ~ !fusion", "A + fusion", "B + fusion",
                           "push", "A + fusion", "B - fusion", "A&B ? fusion",
                           "B&A ? fusion", "pop", "A&B ? fusion", "pop"))

    def test_nested_changes(self):
        # All 12 x 12 ordered choices, one change at each depth, 16 turns.
        start = ("use 681", "A read will natural", "B read will personal",
                 "B uses 2014", "A + one will")
        changes = ("use none", "use 2014 681", "A uses 681 2014", "B uses none",
                   "A read will personal", "B read will natural",
                   "A + one will", "A - one will", "B + one will", "B - one will",
                   "A ~ one will", "B ~ one will")
        for outer, inner in product(changes, repeat=2):
            self.check_script(start + ("push", outer, "push", inner,
                                       f"A&B ? {PERSONAL}", "pop", "A ? one will",
                                       "B ? one will", "pop", f"B&A ? {NATURAL}",
                                       "B ? one will"))
