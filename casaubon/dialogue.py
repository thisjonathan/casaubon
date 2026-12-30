"""Typed assertions, reports and questions, with explicit sources and derivations."""
from __future__ import annotations

import argparse
from collections.abc import Iterable, Iterator, Mapping
from copy import deepcopy
from dataclasses import dataclass, field
from pathlib import Path
import re
import sys
from types import MappingProxyType

from . import certify
from .registry import CASES, SOURCES
from .terms import TERM_SORT, SortError, _display, parse_claim, require_canonical
from .corpus import SORTS, PREDS, DOCS, RULES, SEVEN


def flip(literal):
    return literal[1:] if literal.startswith("!") else "!" + literal


class Ambiguous(ValueError):
    pass


def typed(text):
    """Return the canonical signed atomic formula, or raise SortError."""
    return str(parse_claim(text))


# A phrase can name several *different* propositions. Do not use the
# active sources to choose the reading most favorable to the speaker.
READINGS = {
    "hypostasis": {
        "essence": "count(essences,{n})",
        "person": "count(hypostases,{n})",
    },
    "will": {
        "natural": "count(naturalwills,{n})",
        "personal": "count(personalwills,{n})",
    },
    "nature": {
        "union": "united",
        "fusion": "fusion",
        "number": "count(natures,one)",
    },
    "suffering": {
        "flesh": "suffered(word,human)",
        "divinity": "suffered(word,divine)",
    },
}
PHRASES = {
    "one hypostasis": ("hypostasis", "one"),
    "three hypostases": ("hypostasis", "three"),
    "one will": ("will", "one"),
    "two wills": ("will", "two"),
    "one nature": ("nature", "one"),
    "one incarnate nature": ("nature", "one"),
    "god suffered": ("suffering", ""),
}


def elaborate(text, lexicon):
    phrase = " ".join(text.lower().split())
    neg = phrase.startswith("!")
    unsigned = phrase[1:].strip() if neg else phrase
    if unsigned not in PHRASES:
        return typed(phrase)
    key, n = PHRASES[unsigned]
    senses = READINGS[key]
    sense = lexicon.get(key)
    if sense is None:
        alternatives = " | ".join(f"{key}={k} → {v.format(n=n)}" for k, v in senses.items())
        raise Ambiguous(f"Choose a reading with NAME read {key} SENSE. {alternatives}")
    return typed(("!" if neg else "") + senses[sense].format(n=n))


def _grant_text(value):
    # A proxy can pass isinstance without having the underlying string storage.
    return str.__str__(value) if issubclass(type(value), str) else value


def validate():
    if len(TERM_SORT) != sum(map(len, SORTS.values())):
        raise ValueError("A term appears at two sorts.")
    for key, doc in DOCS.items():
        for item in doc.occurrences:
            text = _grant_text(item.literal)
            locator = item.locator
            try:
                require_canonical(text)
            except SortError as error:
                path = SOURCES / doc.case / "case.json"
                rendered = _display(text, repr)
                raise ValueError(
                    f"{path} — {_grant_text(key)} passage {_grant_text(locator)!r} "
                    f"has invalid literal {rendered}: {error}"
                ) from error
    for r in RULES.values():
        for p in (*r.premises, r.conclusion):
            if typed(p) != p:
                raise ValueError(p)


@dataclass(frozen=True)
class Proof:
    claim: str
    origin: str
    premises: tuple[Proof, ...] = ()

    def lines(self, depth=0):
        yield "  " * depth + f"{self.claim}  ←  {self.origin}"
        for premise in self.premises:
            yield from premise.lines(depth + 1)


def close(docs=(), local=None):
    """Compute signed ground closure, keeping one proof per sign.

    Local keys must be canonical signed literals. Use elaborate(text, lexicon)
    for dialogue input and pass the same canonical keys to certificates.
    """
    known = {}
    for code in docs:
        for p, anchor in DOCS[code].claims.items():
            known.setdefault(p, Proof(p, code + " · " + anchor))
    for p, who in (local or {}).items():
        require_canonical(p)
        known.setdefault(p, Proof(p, who))
    changed = True
    while changed:
        changed = False
        for key, rule in RULES.items():
            q = rule.conclusion
            if q not in known and all(p in known for p in rule.premises):
                known[q] = Proof(q, key + " · " + rule.reason,
                                 tuple(known[p] for p in rule.premises))
                changed = True
    return known


def _missing_premises(rule, known) -> tuple[str, ...]:
    return tuple(p for p in rule.premises if p not in known)


def status(known, p):
    """Return the verdict for a canonical signed literal in a closure."""
    require_canonical(p)
    return { (True, False): "supported", (False, True): "opposed",
             (False, False): "open", (True, True): "both" }[p in known, flip(p) in known]


def clashes(known):
    return {p for p in known if not p.startswith("!") and flip(p) in known}


def documents(text):
    names = text.split()
    if not names:
        raise ValueError("Give document codes, seven, or none.")
    if names == ["none"]:
        return ()
    docs = dict.fromkeys(x for n in names for x in (SEVEN if n == "seven" else (n,)))
    for code in docs:
        if code not in DOCS:
            raise ValueError(f"Unknown source {code}. See --sources.")
    return tuple(docs)


@dataclass
class Speaker:
    books: tuple[str, ...] = ()
    lexicon: dict[str, str] = field(default_factory=dict)
    claims: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class SpeakerSnapshot:
    """Supplementary documents, current readings and signed local origins."""
    books: tuple[str, ...]
    lexicon: Mapping[str, str]
    claims: Mapping[str, str]


@dataclass(frozen=True, slots=True)
class SessionSnapshot:
    """Shared documents and declared speakers in the active scope."""
    label: str
    line: int
    depth: int
    books: tuple[str, ...]
    voices: Mapping[str, SpeakerSnapshot]


def _speaker_names(people):
    if isinstance(people, (str, bytes, bytearray, memoryview)):
        raise TypeError("Pass a sequence of speaker names, e.g. ('Alice',).")
    def checked(name):
        if not issubclass(type(name), str):
            raise TypeError("All speaker names must be strings.")
        return str.__str__(name)

    try:
        names = map(checked, people)
    except TypeError as error:
        raise TypeError("Pass an iterable of speaker names.") from error
    return tuple(names)


def _context(books, voices, people):
    docs, local = dict.fromkeys(books), {}
    for name in people:
        speaker = voices.get(name)
        if speaker is not None:
            docs.update(dict.fromkeys(speaker.books))
            for p, who in speaker.claims.items():
                local.setdefault(p, who)
    return tuple(docs), local


@dataclass
class Session:
    books: tuple[str, ...] = ()
    voices: dict[str, Speaker] = field(default_factory=dict)
    stack: list = field(default_factory=list)
    samples: list = field(default_factory=list)
    line: int = 0
    label: str = "session"

    def snapshot(self) -> SessionSnapshot:
        """Capture the current scope without taking a turn or recording a judgment."""
        voices = {
            name: SpeakerSnapshot(tuple(voice.books),
                                  MappingProxyType(dict(voice.lexicon)),
                                  MappingProxyType(dict(voice.claims)))
            for name, voice in self.voices.items()
        }
        return SessionSnapshot(self.label, self.line, len(self.stack),
                               tuple(self.books), MappingProxyType(voices))

    def context(self, people):
        return _context(self.books, self.voices, _speaker_names(people))

    def judge(self, people, p, *, detail=True):
        people = _speaker_names(people)
        docs, local = _context(self.books, self.voices, people)
        known = close(docs, local)
        verdict = status(known, p)
        self.samples.append((docs, tuple(local), p, verdict,
                             f"{self.label} line {self.line}, {' & '.join(people)}"))
        report = [f"{verdict.upper()}  {p}"]
        if detail:
            for lit in (p, flip(p)):
                if lit in known:
                    report += list(known[lit].lines(1))
        return report

    def turn(self, text):
        """Rejected commands advance only the line. Displayed answers can declare a speaker."""
        self.line += 1
        text = text.partition("#")[0].strip()
        if not text:
            return []
        if text.startswith("use "):
            books = documents(text[4:])
            self.books = books
            return ["Shared documents = " + (", ".join(books) or "none")]
        if text == "push":
            self.stack.append((self.books, deepcopy(self.voices)))
            return ["Supposition opened."]
        if text == "pop":
            if not self.stack:
                raise ValueError("No open supposition.")
            self.books, self.voices = self.stack.pop()
            return ["Supposition discharged. Earlier context restored."]
        m = re.fullmatch(r"([A-Za-z][A-Za-z0-9]*(?:&[A-Za-z][A-Za-z0-9]*)*)\s+"
                         r"(uses|read|by|[?+~-])\s+(.+)", text)
        if not m:
            raise ValueError("Expected use, push, pop, or NAME followed by uses/read/by/?/+/-/~ and an argument.")
        name, op, body = m.groups()
        people = name.split("&")
        if len(people) > 1:
            if op != "?" or any(n not in self.voices for n in people):
                raise ValueError("Pool declared speakers for questions only.")
            if body.lower().lstrip("!") in PHRASES:
                raise ValueError("Use an explicit typed formula when pooling speakers.")
            return self.judge(people, typed(body))
        if op == "uses":
            books = documents(body)
            self.voices.setdefault(name, Speaker()).books = books
            return [name + " uses supplementary documents = " + (", ".join(books) or "none")]
        if op == "read":
            parts = body.split()
            if len(parts) != 2 or parts[1] not in READINGS.get(parts[0], {}):
                raise ValueError("Unknown reading. See --language.")
            key, sense = parts
            self.voices.setdefault(name, Speaker()).lexicon[key] = sense
            return [f"{name} reads {key} as {sense} from here on."]
        if op == "by":
            if body not in RULES:
                raise ValueError(f"Unknown rule {body}. See --rules.")
            self.voices.setdefault(name, Speaker())
            rule = RULES[body]
            docs, local = self.context(people)
            known = close(docs, local)
            missing = _missing_premises(rule, known)
            if missing:
                return ["BLOCKED  " + body + " needs " + ", ".join(missing)]
            tree = Proof(rule.conclusion, body + " · " + rule.reason,
                         tuple(known[p] for p in rule.premises))
            return ["APPLIES  " + body, *tree.lines(1),
                    *self.judge(people, rule.conclusion, detail=False)]
        # An ambiguous or ill-typed utterance still names a participant.
        voice = self.voices.setdefault(name, Speaker())
        try:
            p = elaborate(body, voice.lexicon)
        except Ambiguous as e:
            return [f"AMBIGUOUS  {e}"]
        except SortError as e:
            return [f"ILL-TYPED  {e}"]
        if op == "~":
            return [f"REPORTED  {p}  (no commitment)"]
        if op == "-":
            p = flip(p)
        report = self.judge(people, p)
        if op == "?":
            return report
        # The verdict is relative to the speaker's PRIOR context. Then
        # record the claim even when opposed, preserving both proofs.
        before = clashes(close(*self.context(people)))
        voice.claims[p] = f"{name}, turn {self.line}"
        after = clashes(close(*self.context(people)))
        report[0] = "BEFORE COMMITMENT  " + report[0]
        report.append(f"{name} commits to {p}.")
        for conflict in sorted(after - before):
            report.extend(self.judge(people, conflict))
        return report


def _turns(session, lines):
    for s in lines:
        try:
            reply = session.turn(s)
        except ValueError as e:
            raise ValueError(f"{session.label}:{session.line} {e}") from e
        if reply:
            yield s, reply
    if session.stack:
        raise ValueError(f"{session.label} has unclosed suppositions")


_Sample = tuple[tuple[str, ...], tuple[str, ...], str, str, str]


@dataclass(frozen=True, slots=True)
class HistoryMove:
    """One accepted command with its original judgments and resulting scope."""
    text: str
    op: str
    actors: tuple[str, ...]
    reply: tuple[str, ...]
    samples: tuple[_Sample, ...]
    after: SessionSnapshot

    @property
    def line(self) -> int:
        return self.after.line

    @property
    def missing_premises(self) -> tuple[str, ...] | None:
        """Return underivable premises in rule order, or None for other moves.

        An empty tuple means the rule applied. A blocked attempt describes
        only this rule in the recorded scope. Other proofs may still exist.

        >>> from casaubon.dialogue import iter_history
        >>> adoption, attempt = iter_history(["N uses Nestorius", "N by title"])
        >>> attempt.missing_premises
        ('born(word,mary,human)',)
        """
        if self.op != "by":
            return None
        # A by move leaves the actor's grants unchanged.
        key = self.text.partition("#")[0].strip().split(None, 2)[2]
        return _missing_premises(RULES[key], close(*self.post_context()))

    def post_context(
        self, people: Iterable[str] | None = None
    ) -> tuple[tuple[str, ...], Mapping[str, str]]:
        """Return ordered documents and read-only local origins after this move.

        Defaults to the move's actors (shared documents only on use, push
        and pop). A bare string, bytes or a non-string member raises
        TypeError. Undeclared names contribute nothing. The first speaker
        granting each signed literal supplies its latest local origin, even
        when a document supplies the displayed proof. This inspects only
        the active scope and records no judgment.

        >>> from casaubon.dialogue import iter_history
        >>> use, add = iter_history(["use 2014", "A + count(personalwills,one)"])
        >>> books, local = add.post_context()
        >>> books, local["count(personalwills,one)"]
        (('2014',), 'A, turn 2')
        """
        if people is None:
            people = self.actors
        docs, local = _context(self.after.books, self.after.voices, _speaker_names(people))
        return docs, MappingProxyType(local)

    def post_status(self, claim: str, people: Iterable[str] | None = None) -> str:
        """Check a canonical signed literal after this move, defaulting to its actors."""
        return status(close(*self.post_context(people)), claim)


def iter_history(lines: Iterable[str], label: str = "session") -> Iterator[HistoryMove]:
    """Replay physical lines lazily from an empty session, skipping silent turns."""
    session = Session(label=label)
    for text, reply in _turns(session, lines):
        # Only inspect the operator after turn has accepted the command.
        command = text.partition("#")[0].strip()
        if command in ("push", "pop") or command.startswith("use "):
            actors, op = (), command.split(None, 1)[0]
        else:
            name, op, _ = command.split(None, 2)
            actors = tuple(name.split("&"))
        samples = tuple(session.samples)
        session.samples.clear()
        yield HistoryMove(text, op, actors, tuple(reply), samples, session.snapshot())


@dataclass(frozen=True, slots=True)
class JudgmentTrace:
    """One original sample, its complete dialogue move and its backward answer."""
    move: HistoryMove
    sample: _Sample
    answer: certify.AnswerTrace


def trace_judgments(lines: Iterable[str], label: str = "session") -> tuple[JudgmentTrace, ...]:
    """Replay a finite transcript from empty and pair judgments in sample order.

    The displayed witness in move.reply can differ from the certificate
    witness in answer. Here the hypothetical pool lists Quicumque first,
    while backward search finds John1526 first in the document registry.

    >>> from casaubon.dialogue import trace_judgments
    >>> rows = trace_judgments(["Q uses Quicumque", "A uses John1526",
    ...                         "Q&A ? proceeds(spirit,father)"], "trial")
    >>> row, = rows
    >>> row.move.line, row.move.reply[1]
    (3, '  proceeds(spirit,father)  ←  Quicumque · Latin version, Spiritus Sanctus a Patre et Filio')
    >>> next(s.constructor for s in row.answer.lemmas if s.name == row.answer.left)
    'from-John1526-1'

    This buffers judgments and generates certificates in memory without
    running Agda. Equal grants share a scope within this call. Moves with
    no samples contribute no rows. A commitment and its clashes share the
    full move reply but each retains its own grants at judgment time.
    """
    records = [(move, sample) for move in iter_history(lines, label)
               for sample in move.samples]
    _, answers = certify.session_trace(sample for _, sample in records)
    return tuple(JudgmentTrace(move, sample, answer)
                 for (move, sample), answer in zip(records, answers, strict=True))


def run(lines, label="session", quiet=False):
    session = Session(label=label)
    for s, reply in _turns(session, lines):
        if not quiet:
            print(f"\n{session.line:>3}  {s.strip()}")
            for t in reply:
                print("     " + t)
    return session


def examples():
    samples = []
    for case in CASES.values():
        samples += replay(case.path, quiet=True).samples
    return samples


def replay(path, quiet=False):
    label = path.parent.name + "/dialogue.txt" if path.name == "dialogue.txt" else path.name
    return run(path.read_text(encoding="utf-8").splitlines(), label, quiet=quiet)


def emit(samples, path):
    if path.suffix != ".agda" or not re.fullmatch("[A-Z][A-Za-z0-9]*", path.stem):
        raise ValueError("Choose a fresh module name, e.g. Trial.agda")
    result, answers = certify.session_trace(samples, module=path.stem)
    with path.open("x", encoding="utf-8") as f:
        f.write(result)
    print(f"Wrote {len(answers)} query certificates to {path}.")


def main(argv=None):
    validate()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--sources", action="store_true", help="show documents and anchors")
    parser.add_argument("--language", action="store_true", help="list terms, predicates, and readings")
    parser.add_argument("--rules", action="store_true", help="show the explicit rules")
    parser.add_argument("--common", nargs="+", help="intersect consequences of separate documents")
    parser.add_argument("--emit", type=Path, help="write fresh Agda certificates for the input")
    parser.add_argument("--quiet", action="store_true", help="omit the transcript")
    args = parser.parse_args(argv)
    if args.sources:
        for code, doc in DOCS.items():
            print(code, doc.title, doc.url, sep="  ")
            for p, anchor in doc.claims.items():
                print(f"  {p:<39} {anchor}")
    if args.language:
        for k, v in SORTS.items():
            print(k, "=", ", ".join(v))
        for k, v in PREDS.items():
            print(k + ("(" + ",".join(v) + ")" if v else ""))
        for phrase, (key, n) in PHRASES.items():
            for sense, expr in READINGS[key].items():
                print(f"{phrase:<23} read {key} {sense:<10} {expr.format(n=n)}")
    if args.rules:
        for name, r in RULES.items():
            print(f"{name}   {' & '.join(r.premises)} → {r.conclusion}   {r.reason}")
    if args.common:
        docs = documents(" ".join(args.common))
        if not docs:
            parser.error("--common needs at least one document")
        shared = set.intersection(*(set(close([d])) for d in docs))
        print("\n".join(sorted(shared)) or "(no common signed atoms)")
    if any((args.sources, args.language, args.rules, args.common)):
        return
    samples = []
    if not args.files and sys.stdin.isatty():
        print("Type 'use 431' then 'A ? theotokos(mary)'. Exit with Ctrl-D.")
        current = Session()
        while True:
            try:
                reply = current.turn(input("› "))
                if reply:
                    print("\n".join(reply))
            except ValueError as e:
                print(e)
            except EOFError:
                break
        samples = current.samples
    elif not args.files:
        samples = run(sys.stdin, quiet=args.quiet).samples
    else:
        for path in args.files:
            if not args.quiet:
                print("\n" + path.name)
            samples += replay(path, args.quiet).samples
    if args.emit:
        emit(samples, args.emit)


if __name__ == "__main__":
    main()
