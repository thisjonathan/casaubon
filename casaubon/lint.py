"""Check dialogue transcripts without emitting certificates."""
import argparse
from dataclasses import dataclass, field
from io import StringIO
import json
from pathlib import Path
import re
import sys

from .dialogue import PHRASES, Session, close, flip, typed
from .terms import SortError


def diagnostic(file, line, code, message, severity="error"):
    return dict(file=file, line=line, severity=severity, code=code, message=message)


def _phrase_key(body):
    # Match dialogue.elaborate, leaving any second denial marker in the key.
    return " ".join(body.lower().split()).removeprefix("!").strip()


@dataclass
class _Binding:
    line: int
    depth: int
    speaker: str
    kind: str
    value: str
    state: str = "active"
    end: int | None = None
    shadows: list = field(default_factory=list)
    queries: list = field(default_factory=list)
    utterances: list = field(default_factory=list)
    masked: list = field(default_factory=list)

    def explain(self, label, commitment_queries=None):
        links = None
        if self.kind == "reading" and commitment_queries is not None:
            # Utterances retain the reading used at assertion time, even after a pop.
            links = [dict(commitment=line, query=query) for line in self.utterances
                     for query in commitment_queries.get(line, ())]
        parts = [f"{self.speaker} {self.kind} {self.value}"]
        parts.extend(f"shadowed at {start}, restored at {stop}" for start, stop in self.shadows)
        parts.append(f"{self.state} at {self.end}" if self.end else "active at EOF")
        if self.utterances:
            parts.append("other utterances " + ", ".join(map(str, self.utterances)))
        if self.queries:
            parts.append("query lines " + ", ".join(map(str, self.queries)))
        elif links is not None:
            parts.append("no direct queries")
        else:
            parts.append("never queried" if self.kind == "reading" else "never used in a query proof")
        parts.extend(f"query {item['line']} used {item['origin']} instead" for item in self.masked)
        if links:
            parts.extend(f"query {link['query']} via commitment {link['commitment']}" for link in links)
        row = diagnostic(label, self.line, "BINDING", " · ".join(parts), "info")
        row.update(vars(self))
        if links is not None:
            row["proof_links"] = links
        return row


class _Bindings:
    def __init__(self):
        self.history = []
        self.active = {}
        self.stack = []

    def bind(self, line, speaker, kind, key, value):
        slot = speaker, kind, key
        previous = self.active.get(slot)
        if previous:
            if previous.depth == len(self.stack):
                previous.state, previous.end = "superseded", line
            else:
                previous.shadows.append([line, None])
        binding = _Binding(line, len(self.stack), speaker, kind, value)
        self.active[slot] = binding
        self.history.append(binding)

    def observe(self, session, text, prior):
        line = session.line
        if len(session.stack) > len(self.stack):
            # Share the history objects so inherited uses survive restoration.
            self.stack.append(self.active.copy())
            return
        if len(session.stack) < len(self.stack):
            saved = self.stack.pop()
            for slot, binding in self.active.items():
                if binding is not saved.get(slot):
                    binding.state, binding.end = "popped", line
                    if slot in saved:
                        saved[slot].shadows[-1][1] = line
            self.active = saved
            return

        command = text.partition("#")[0].strip()
        if command.startswith("use "):
            return
        actor, op, body = command.split(None, 2)
        if op == "read":
            key, sense = body.split()
            self.bind(line, actor, "reading", key, f"{key}={sense}")
            return
        if op not in ("?", "~", "+", "-"):
            return
        phrase = _phrase_key(body)
        if phrase in PHRASES:
            reading = self.active[actor, "reading", PHRASES[phrase][0]]
            (reading.queries if op == "?" else reading.utterances).append(line)
        if op == "~":
            return
        # The first sample contains the signed assertion, before any new clashes.
        query = session.samples[prior][2]
        if op == "?":
            self.question(session, actor.split("&"), query)
        else:
            self.bind(line, actor, "commitment", query, query)

    def question(self, session, people, query):
        docs, local = session.context(people)
        if not local:
            return
        # Follow both displayed derivations, respecting document and pool order.
        known = close(docs, local)
        pending = [p for p in (query, flip(query)) if p in known]
        seen = set()
        while pending:
            claim = pending.pop()
            if claim in seen:
                continue
            seen.add(claim)
            proof = known[claim]
            pending.extend(p.claim for p in proof.premises)
            if claim in local:
                for name in dict.fromkeys(people):
                    binding = self.active.get((name, "commitment", claim))
                    if binding is None:
                        continue
                    if proof.origin == session.voices[name].claims[claim]:
                        binding.queries.append(session.line)
                    else:
                        binding.masked.append(dict(line=session.line, origin=proof.origin))


def _turn_range(number, text):
    # Match Session.turn's comment boundary and trim, before any elaboration.
    command = text.partition("#")[0].rstrip()
    start = len(command) - len(command.lstrip())
    # All leading whitespace is in the BMP. Count supplementary characters twice.
    end = len(command) + sum(ord(c) > 0xffff for c in command)
    return dict(start=dict(line=number - 1, character=start),
                end=dict(line=number - 1, character=end))


def _reason(text, session, error):
    """Classify a failed turn without interpreting the English diagnostic."""
    command = text.partition("#")[0].strip()
    if error is None:
        # Single-speaker warnings retain only the message. Recover the structured
        # error from the same normalized formula, without taking another turn.
        body = command.split(None, 2)[2]
        try:
            typed(" ".join(body.lower().split()))
        except SortError as problem:
            return problem.code
        return "ill_typed"
    if command == "pop":
        return "unmatched_pop"
    if command.startswith("use "):
        return "unknown_source"
    parts = command.split(None, 2)
    if len(parts) != 3:
        return "syntax"
    actor, op, body = parts
    names = actor.split("&")
    if not all(re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", name) for name in names):
        return "syntax"
    if len(names) > 1 and op in ("uses", "read", "by", "?", "+", "-", "~"):
        if op != "?" or any(name not in session.voices for name in names):
            return "invalid_pool"
        # Replay can reject a phrase either before or during formula parsing.
        if _phrase_key(body) in PHRASES:
            return "pooled_phrase"
        return error.code if isinstance(error, SortError) else "syntax"
    return {"uses": "unknown_source", "read": "unknown_reading",
            "by": "unknown_rule"}.get(op, "syntax")


def lint(lines, label, *, bindings=False, ranges=False, proof_links=False):
    """Continue after rejected turns, using the interpreter's recovery contract."""
    session = Session(label=label)
    tracker = _Bindings() if bindings or proof_links else None
    binding_ranges = {}
    openings = []
    issues = []

    def report(text, code, message, severity="error", error=None):
        row = diagnostic(label, session.line, code, message, severity)
        if ranges:
            row["range"] = _turn_range(session.line, text)
            row["reason"] = (_reason(text, session, error)
                             if code in ("REJECTED", "ILL-TYPED") else code.lower())
        return row

    for line in lines:
        depth = len(session.stack)
        prior = len(session.samples)
        try:
            reply = session.turn(line)
        except ValueError as error:
            tracker = None  # File replay would stop here. Discard speculative histories.
            issues.append(report(line, "REJECTED", str(error), error=error))
            continue
        if len(session.stack) > depth:
            openings.append(report(line, "UNCLOSED", "Supposition needs a matching pop."))
        elif len(session.stack) < depth:
            openings.pop()
        if reply:
            code, _, message = reply[0].partition("  ")
            if code in ("AMBIGUOUS", "ILL-TYPED"):
                issues.append(report(line, code, message, "warning"))
            elif tracker:
                tracker.observe(session, line, prior)
                if ranges and tracker.history and tracker.history[-1].line == session.line:
                    binding_ranges[session.line] = _turn_range(session.line, line)

    issues.extend(openings)
    if tracker and not openings:
        commitment_queries = None
        if proof_links:
            commitment_queries = {b.line: b.queries for b in tracker.history if b.kind == "commitment"}
        for binding in tracker.history:
            row = binding.explain(label, commitment_queries)
            if ranges:
                row.update(reason="binding", range=binding_ranges[binding.line])
            issues.append(row)
    return sorted(issues, key=lambda issue: issue["line"])


def check_input(path, *, bindings=False, ranges=False, proof_links=False):
    label = str(path) if path is not None else "<stdin>"
    try:
        data = sys.stdin.buffer.read() if path is None else Path(path).read_bytes()
    except (OSError, ValueError) as error:
        # NUL raises ValueError, as does an unencodable name (UnicodeEncodeError).
        message = getattr(error, "strerror", None) or str(error)
        row = diagnostic(label, None, "INPUT", message)
        if ranges:
            row.update(reason="unreadable", range=None)
        return [row]

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as error:
        prefix = data[:error.start].decode("utf-8")
        line = prefix.count("\n") + 1 if path is None else len((prefix + "?").splitlines())
        row = diagnostic(label, line, "INPUT", f"Invalid UTF-8 at byte {error.start + 1}.")
        if ranges:
            row.update(reason="invalid_utf8", range=None,
                       byte_range=dict(start=error.start, end=error.end))
        return [row]

    # Piped dialogue iterates stdin, where a bare CR stays inside a turn.
    # File replay uses read_text().splitlines(), including Unicode separators.
    lines = StringIO(text, newline="\n") if path is None else text.splitlines()
    return lint(lines, label, bindings=bindings, ranges=ranges, proof_links=proof_links)


def human(issue):
    location = issue["file"]
    if issue["line"] is not None:
        location += f':{issue["line"]}'
    line = f'{location}: {issue["severity"]} {issue["code"]} {issue["message"]}'
    return "".join(c if c.isprintable() else ascii(c)[1:-1] for c in line)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", help="UTF-8 transcripts (default: stdin)")
    parser.add_argument("--strict", action="store_true", help="fail on warnings too")
    parser.add_argument("--json", action="store_true", help="print a JSON array")
    parser.add_argument("--ranges", action="store_true",
                        help="print JSON with UTF-16 command ranges and machine reasons")
    parser.add_argument("--bindings", action="store_true",
                        help="explain reading and commitment lifetimes and query lines")
    parser.add_argument("--proof-links", action="store_true",
                        help="include bindings and link readings to selected query proofs through commitments")
    args = parser.parse_args(argv)
    issues = [issue for path in args.files or [None]
              for issue in check_input(path, bindings=args.bindings, ranges=args.ranges,
                                       proof_links=args.proof_links)]
    if args.json or args.ranges:
        output = json.dumps(issues, ensure_ascii=False) + "\n"
    else:
        output = "".join(human(issue) + "\n" for issue in issues)
    # A raw binary stream can accept only part of the encoded array.
    pending = memoryview(output.encode("utf-8", errors="backslashreplace"))
    stream = sys.stdout.buffer
    while pending:
        written = stream.write(pending)
        if written is None or written <= 0:
            raise OSError("No progress writing lint diagnostics")
        pending = pending[written:]
    if any(issue["code"] == "INPUT" for issue in issues):
        return 2
    return int(any(issue["severity"] == "error" or
                   (args.strict and issue["severity"] == "warning") for issue in issues))


if __name__ == "__main__":
    sys.exit(main())
