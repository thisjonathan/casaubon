"""Watch a signed formula through a case, from one speaker's or a pool's perspective."""
import argparse
import json
import re
import sys

from . import completions, dialogue
from .provenance import build_graph
from .registry import get_case


def _snapshot(session, people, question):
    documents, local = session.context(people)
    known = dialogue.close(documents, local)
    speakers = {}
    for name in people:
        voice = session.voices.get(name, dialogue.Speaker())
        speakers[name] = {
            "documents": list(voice.books),
            "claims": voice.claims.copy(),
            "readings": voice.lexicon.copy(),
        }
    return {
        "depth": len(session.stack),
        "shared": list(session.books),
        "speakers": speakers,
        "documents": list(documents),
        "local": local,
        "verdict": dialogue.status(known, question).upper(),
        "proofs": {
            p: list(known[p].lines()) if p in known else None
            for p in (question, dialogue.flip(question))
        },
    }


def _changes(before, after):
    changes = {}
    for sign, old in before["proofs"].items():
        new = after["proofs"][sign]
        if old != new:
            changes[sign] = "gained" if old is None else "lost" if new is None else "replaced"
    return changes


def trace(lines, who, question, label="session"):
    """Return the actual Session and a JSON-ready record of its nonempty turns."""
    people = who.split("&")
    if not all(re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", name) for name in people):
        raise ValueError("Expected a speaker or an &-separated pool, e.g. A or A&B.")
    if " ".join(question.lower().split()).lstrip("! ") in dialogue.PHRASES:
        raise ValueError("Watch an explicit signed formula, e.g. count(naturalwills,one).")
    try:
        question = dialogue.typed(question)
    except ValueError as error:
        raise ValueError(f"Watch an explicit signed formula. {error}") from error

    session = dialogue.Session(label=label)
    before = _snapshot(session, people, question)
    turns = []
    record = {"source": label, "perspective": who, "question": question,
              "initial": before, "turns": turns}
    openings = []
    for line in lines:
        try:
            reply = session.turn(line)
        except ValueError as error:
            raise ValueError(f"{label}:{session.line} {error}") from error
        if not reply:
            continue
        after = _snapshot(session, people, question)
        if after["depth"] > before["depth"]:
            openings.append(session.line)
        elif after["depth"] < before["depth"]:
            openings.pop()
        turns.append({
            "line": session.line, "text": line.strip(), "reply": reply,
            "before": before, "after": after,
            "verdict_changed": before["verdict"] != after["verdict"],
            "evidence_changes": _changes(before, after),
        })
        before = after
    if openings:
        raise ValueError(f"{label}:{openings[-1]} Unclosed supposition (missing pop).")
    return session, record


def _grounds(documents, local, signs):
    """One witness per available last step, even under a direct grant."""
    graph = build_graph(documents, local)
    known = dialogue.close(documents, local)
    grounds = {}
    for sign in signs:
        for step in graph.get(sign, ()):
            if "rule" in step:
                key = step["rule"]
                proof = dialogue.Proof(sign, key + " · " + step["reason"],
                                       tuple(known[p] for p in step["premises"]))
                grounds[sign, "deduction", key] = list(proof.lines())
            else:
                origin = (step["document"] + " · " + step["locator"]
                          if "document" in step else step["local"])
                grounds[sign, "direct", origin] = list(dialogue.Proof(sign, origin).lines())
    return grounds


def _view_context(state, name, pool):
    if name == pool:
        return state["documents"], state["local"]
    voice = state["speakers"][name]
    return list(dict.fromkeys(state["shared"] + voice["documents"])), voice["claims"]


def _leaves(proof):
    if not proof.premises:
        yield proof.claim, proof.origin
    for premise in proof.premises:
        yield from _leaves(premise)


def _direct(claim, docs, local, origin=None):
    if claim in local and (origin is None or local[claim] == origin):
        return True
    for key in docs:
        locator = dialogue.DOCS[key].claims.get(claim)
        if locator is not None and (origin is None or key + " · " + locator == origin):
            return True
    return False


def _additions(context, sign, leaves):
    """Delete redundant leaves in canonical order. Closure is monotone."""
    docs, local = context
    needed = leaves.copy()
    for claim in sorted(leaves):
        origin = needed.pop(claim)
        if sign not in dialogue.close(docs, local | needed):
            needed[claim] = origin
    return sorted(needed)


def _alternatives(state, contexts, sign, max_checks):
    """Offer direct grants from the whole pool, including unused proof routes."""
    candidates = set(state["local"])
    for key in state["documents"]:
        candidates.update(dialogue.DOCS[key].claims)
    results = {}
    for name, (docs, local) in contexts.items():
        report = completions.analyze(sign, candidates, docs=docs, local=local,
                                     max_checks=max_checks)
        results[name] = dict(max_checks=max_checks, checked=report["checked"],
                             truncated=report["truncated"],
                             sets=[solution["add"] for solution in report["solutions"]])
    return results


def _perspective(record):
    pool = record.get("perspective")
    if not isinstance(pool, str):
        raise ValueError("Trace perspective must be a string such as 'A' or 'A&B'.")
    return pool, pool.split("&")


def _check_snapshot_speakers(record, pool, people):
    expected = set(people)

    def check_speakers(snapshot, location):
        speakers = snapshot.get("speakers")
        if not isinstance(speakers, dict) or speakers.keys() != expected:
            raise ValueError(f"Trace perspective {pool!r} disagrees with {location} snapshot speakers.")
        # Session.context keeps the first holder in pool order, even after JSON key sorting.
        local = {}
        for name in people:
            voice = speakers[name]
            if not isinstance(voice, dict) or not isinstance(voice.get("claims"), dict):
                raise ValueError(f"Invalid claims for {name!r} in {location} snapshot.")
            for claim, origin in voice["claims"].items():
                local.setdefault(claim, origin)
        if snapshot.get("local") != local:
            raise ValueError(f"Trace perspective {pool!r} disagrees with {location} snapshot local attribution.")

    check_speakers(record["initial"], "initial")
    for turn in record["turns"]:
        for side in ("before", "after"):
            check_speakers(turn[side], f"{side} line {turn['line']}")


def compare(record, *, max_checks=None):
    """Compare each member with the ordered pool after every recorded move.

    Each distributed sign shows one pooled proof. For each leaf, providers
    lists all direct holders of the signed claim in pool order. The subset
    origin_providers has the selected document passage or local commitment
    turn, even if a member's own proof prefers another source. Shared documents
    reach every member. Only a newly available direct claim sets new to True.
    These lists describe current grants and omit inferred agreement and
    alternative proof trees. A nonnegative max_checks also searches for
    inclusion-minimal additions from pooled direct grants at each sign's
    first distribution. The subset budget applies separately to each member.

    >>> from casaubon.timeline import compare, trace
    >>> lines = ["B + god(word)", "A + born(child,mary,human)",
    ...          "B + sameperson(child,word)", "A uses Nestorius"]
    >>> _, record = trace(lines, "A&B", "theotokos(mary)")
    >>> detail = compare(record)[-1]["distributed"]["theotokos(mary)"]
    >>> grant = next(g for g in detail["grants"] if g["claim"] == "god(word)")
    >>> grant["providers"], grant["origin_providers"], grant["new"]
    (['A', 'B'], ['A'], False)

    The recorded perspective preserves pool order even when JSON keys are sorted.

    >>> import json
    >>> from casaubon.timeline import compare, trace
    >>> lines = ["A + born(child,mary,human)", "B + sameperson(child,word)", "use Nestorius"]
    >>> _, record = trace(lines, "B&A", "theotokos(mary)")
    >>> restored = json.loads(json.dumps(record, sort_keys=True))
    >>> compare(restored) == compare(record)
    True
    """
    if max_checks is not None and (type(max_checks) is not int or max_checks < 0):
        raise ValueError("max_checks must be a nonnegative integer.")
    pool, people = _perspective(record)
    _check_snapshot_speakers(record, pool, people)
    query = record["question"]
    first = {}
    rows = []
    for turn in record["turns"]:
        before, state = turn["before"], turn["after"]
        contexts = {name: _view_context(state, name, pool) for name in people}
        members = {name: dialogue.close(*context) for name, context in contexts.items()}
        verdicts = {name: dialogue.status(known, query).upper() for name, known in members.items()}
        verdicts[pool] = state["verdict"]
        distributed = {}
        for sign in (query, dialogue.flip(query)):
            proof = state["proofs"][sign]
            if proof is None or any(sign in known for known in members.values()):
                continue
            tree = dialogue.close(state["documents"], state["local"])[sign]
            leaves = dict(_leaves(tree))
            grants = []
            for claim, origin in leaves.items():
                new = not _direct(claim, before["documents"], before["local"])
                providers = [name for name, context in contexts.items() if _direct(claim, *context)]
                origin_providers = [name for name in providers
                                    if _direct(claim, *contexts[name], origin=origin)]
                grants.append(dict(claim=claim, origin=origin, new=new, providers=providers,
                                   origin_providers=origin_providers))
            first_distribution = sign not in first
            distributed[sign] = dict(
                first_line=first.setdefault(sign, turn["line"]),
                gained=before["proofs"][sign] is None, proof=proof.copy(), grants=grants,
                additions={name: _additions(context, sign, leaves)
                           for name, context in contexts.items()})
            if max_checks is not None and first_distribution:
                distributed[sign]["alternatives"] = _alternatives(state, contexts, sign, max_checks)
        rows.append(dict(line=turn["line"], text=turn["text"], depth=state["depth"],
                         verdicts=verdicts, distributed=distributed))
    return rows


def _render_comparison(report):
    lines = [f'{report["source"]}  compare {report["perspective"]} ? {report["question"]}']
    for row in report["turns"]:
        lines.append(f'{row["line"]:>3}  {row["text"]}  (depth {row["depth"]})')
        lines.append("     " + "  ".join(f"{k} {v}" for k, v in row["verdicts"].items()))
        for sign, detail in row["distributed"].items():
            change = "gained" if detail["gained"] else "retained"
            lines.append(f'     pool {change} {sign}  (first distributed at {detail["first_line"]})')
            lines.extend("       " + step for step in detail["proof"])
            for grant in detail["grants"]:
                label = "new grant" if grant["new"] else "grant"
                lines.append(f'       {label} {grant["claim"]} from {_display(grant["providers"])}')
            for name, claims in detail["additions"].items():
                lines.append(f"       {name} would need  {_display(claims)}")
            for name, result in detail.get("alternatives", {}).items():
                status = "TRUNCATED" if result["truncated"] else "complete"
                lines.append(f"       {name} hypothetical additions "
                             f"({result['checked']} subsets checked, limit {result['max_checks']}, {status})")
                lines.extend("         " + _display(group) for group in result["sets"])
    return "\n".join(lines)


def evidence_history(record, *, speaker=None, kind=None, side=None, first_only=False):
    """List changes for each member and the ordered pool of a trace, in line order."""
    pool, people = _perspective(record)
    views = list(dict.fromkeys([*people, pool]))
    if speaker is not None:
        if speaker not in views:
            raise ValueError(f"Expected one of {', '.join(views)}.")
        views = [speaker]
    if kind not in (None, "direct", "deduction"):
        raise ValueError("Expected direct or deduction.")
    if side not in (None, "query", "opposite"):
        raise ValueError("Expected query or opposite.")
    if type(first_only) is not bool:
        raise ValueError("first_only must be a Boolean.")
    _check_snapshot_speakers(record, pool, people)
    query = record["question"]
    signs = (query, dialogue.flip(query))
    events = []
    previous = {}
    first = {}
    for turn in record["turns"]:
        state = turn["after"]
        restoring = state["depth"] < turn["before"]["depth"]
        for name in views:
            context = _view_context(state, name, pool)
            prior_context, old = previous.get(name, (None, {}))
            if context == prior_context:
                continue
            new = _grounds(*context, signs)
            previous[name] = context, new
            supported = {key[0] for key in new}
            verdict = dialogue.status(supported, query).upper()
            for key in dict.fromkeys([*old, *new]):
                if old.get(key) == new.get(key):
                    continue
                sign, category, _ = key
                role = "query" if sign == query else "opposite"
                if (kind and kind != category) or (side and side != role):
                    continue
                if key not in new:
                    change = "retracted"
                elif restoring:
                    change = "restored"
                elif key in old:
                    change = "replaced"
                else:
                    change = "gained"
                line = turn["line"]
                is_first = first.setdefault((name, sign, category), line) == line
                if first_only and not is_first:
                    continue
                events.append(dict(line=line, text=turn["text"], depth=state["depth"],
                                   speaker=name, sign=sign, side=role, kind=category,
                                   change=change, first=is_first, verdict=verdict,
                                   previous_proof=old[key].copy() if key in old and key in new else None,
                                   proof=(new if key in new else old)[key].copy()))
    return events


def _render_evidence(report):
    lines = [f'{report["source"]}  evidence for {report["perspective"]} ? {report["question"]}']
    for row in report["events"]:
        first = "first " if row["first"] else ""
        lines.append(f'{row["line"]:>3}  {row["text"]}  (depth {row["depth"]})')
        lines.append(f'     {row["speaker"]}  {row["verdict"]}  {row["change"]}  '
                     f'{first}{row["kind"]}  {row["side"]} {row["sign"]}')
        if row["previous_proof"]:
            lines.append("       before")
            lines.extend("         " + step for step in row["previous_proof"])
            lines.append("       after")
        lines.extend("         " + step for step in row["proof"])
    if not report["events"]:
        lines.append("No matching evidence changes.")
    return "\n".join(lines)


def _context(state):
    yield "shared", state["shared"]
    for name, speaker in state["speakers"].items():
        for field, value in speaker.items():
            yield f"{name} {field}", value
    yield "effective documents", state["documents"]
    yield "effective local", state["local"]


def _display(value):
    if isinstance(value, dict):
        return ", ".join(f"{k} = {v}" for k, v in value.items()) or "none"
    return ", ".join(value) or "none"


def render(record):
    """Show context deltas and the full branches affected by each move."""
    initial = record["initial"]
    lines = [f'{record["source"]}  watch {record["perspective"]} ? {record["question"]}',
             f'Initially {initial["verdict"]} with no grants, readings or commitments, '
             f'depth {initial["depth"]}.']
    for turn in record["turns"]:
        old, new = turn["before"], turn["after"]
        lines.extend(["", f'{turn["line"]:>3}  {turn["text"]}',
                      f'     reply  {turn["reply"][0]}',
                      f'     watch  {old["verdict"]} → {new["verdict"]}  '
                      f'depth {old["depth"]} → {new["depth"]}'])
        prior = dict(_context(old))
        for key, value in _context(new):
            if prior[key] != value:
                lines.append(f"     {key}  {_display(prior[key])} → {_display(value)}")
        for sign, change in turn["evidence_changes"].items():
            lines.append(f"     {change} proof of {sign}")
            for side in ("before", "after"):
                proof = turn[side]["proofs"][sign]
                if proof:
                    lines.append(f"       {side}")
                    lines.extend("         " + step for step in proof)
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.timeline", description=__doc__)
    parser.add_argument("case", metavar="CASE", help="case number or slug")
    parser.add_argument("who", metavar="WHO", help="speaker or ordered pool, e.g. 'Q&A'")
    parser.add_argument("question", metavar="QUESTION", help="typed formula, e.g. '!concord'")
    parser.add_argument("--json", action="store_true", help="include complete snapshots and replies")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--evidence", action="store_true", help="show grounds by member and pool")
    mode.add_argument("--compare", action="store_true", help="compare verdicts and explain pool-only proofs")
    parser.add_argument("--max-checks", type=int, metavar="N",
                        help="with --compare, search up to N subsets per member at each sign's first distribution")
    parser.add_argument("--speaker", help="filter evidence to one member or the ordered pool")
    parser.add_argument("--kind", choices=("direct", "deduction"), help="filter evidence by last step")
    parser.add_argument("--side", choices=("query", "opposite"), help="filter evidence by sign")
    parser.add_argument("--first", action="store_true", help="first evidence per speaker, sign and kind")
    args = parser.parse_args(argv)
    if args.max_checks is not None and not args.compare:
        parser.error("--max-checks requires --compare.")
    if not args.evidence and (args.speaker is not None or args.kind or args.side or args.first):
        parser.error("Evidence filters require --evidence.")
    try:
        case = get_case(args.case)
        lines = case.path.read_text(encoding="utf-8").splitlines()
        _, record = trace(lines, args.who, args.question, case.name + "/dialogue.txt")
        if args.compare:
            rows = compare(record, max_checks=args.max_checks)
            record = {key: record[key] for key in ("source", "perspective", "question")}
            record["turns"] = rows
        elif args.evidence:
            events = evidence_history(record, speaker=args.speaker, kind=args.kind,
                                      side=args.side, first_only=args.first)
            record = {key: record[key] for key in ("source", "perspective", "question")}
            record["events"] = events
    except (ValueError, OSError) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True))
    elif args.compare:
        print(_render_comparison(record))
    else:
        print(_render_evidence(record) if args.evidence else render(record))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
