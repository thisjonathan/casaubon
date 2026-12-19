"""Compare two fragments or show signed judgments across a document matrix."""
import argparse
from collections.abc import Sequence
import json
import sys

from . import dialogue
from .registry import DOCS


def _check_documents(keys):
    for key in keys:
        if not isinstance(key, str) or key not in DOCS:
            raise ValueError(f"Unknown document {key!r}. Run python3 -m casaubon list.")


def _speaker(side: str | dialogue.Speaker) -> dialogue.Speaker:
    voice = dialogue.Speaker(books=(side,)) if isinstance(side, str) else side
    _check_documents(voice.books)
    return voice


def _proofs(known):
    """Index one derivation per sign. Premises reference entries in the same index."""
    return {
        claim: {"origin": proof.origin, "premises": [p.claim for p in proof.premises]}
        for claim, proof in sorted(known.items())
    }


def compare(left: str | dialogue.Speaker, right: str | dialogue.Speaker,
            query: str | None = None) -> dict:
    """Return JSON-ready signed consequences for two keys or speaker contexts.

    A query must be an explicit formula. Each speaker supplies their own books
    and canonical local grants. No readings or commitments are changed.
    """
    voices = {"left": _speaker(left), "right": _speaker(right)}
    session = dialogue.Session(voices=voices)
    a = dialogue.close(*session.context(("left",)))
    b = dialogue.close(*session.context(("right",)))
    pooled = dialogue.close(*session.context(("left", "right")))
    contexts = {"left": a, "right": b, "pooled": pooled}

    answer = None
    if query is not None:
        p = dialogue.typed(query)
        answer = {"claim": p}
        for name, known in contexts.items():
            answer[name] = dialogue.status(known, p)

    return {
        "documents": {name: list(voice.books) for name, voice in voices.items()},
        **{name: _proofs(known) for name, known in contexts.items()},
        "common": sorted(a.keys() & b.keys()),
        "left_only": sorted(a.keys() - b.keys()),
        "right_only": sorted(b.keys() - a.keys()),
        "new": sorted(pooled.keys() - (a.keys() | b.keys())),
        "conflicts": [[p, dialogue.flip(p)] for p in sorted(dialogue.clashes(pooled))],
        "query": answer,
    }


def _support(index, claim):
    """Follow the chosen proof once per signed claim, in premise order."""
    steps = {}
    pending = [claim]
    while pending:
        p = pending.pop()
        if p not in steps:
            proof = index[p]
            steps[p] = {"claim": p, **proof}
            pending.extend(reversed(proof["premises"]))
    return {"status": dialogue.status(index, claim),
            "kind": "derived" if index[claim]["premises"] else "direct",
            "steps": list(steps.values())}


def proof_diff(left: str | dialogue.Speaker, right: str | dialogue.Speaker,
               query: str | None = None) -> dict:
    """Show shared signs granted directly on just one side, optionally for one sign."""
    result = compare(left, right, query)
    selected = result["query"]["claim"] if result["query"] else None
    a, b = result["left"], result["right"]
    rows = []
    for claim in result["common"]:
        if selected is not None and claim != selected:
            continue
        if bool(a[claim]["premises"]) != bool(b[claim]["premises"]):
            rows.append({"claim": claim, "left": _support(a, claim), "right": _support(b, claim)})
    return {"documents": result["documents"], "query": selected, "rows": rows}


def _proof_report(result):
    docs = result["documents"]
    yield f"Left = {', '.join(docs['left'])}    Right = {', '.join(docs['right'])}"
    if result["query"]:
        yield f"Query  {result['query']}"
    yield f"Direct versus derived ({len(result['rows'])})"
    for row in result["rows"]:
        yield row["claim"]
        for side in ("left", "right"):
            support = row[side]
            yield f"  {side}  {support['status'].upper()}  {support['kind']}"
            for step in support["steps"]:
                yield f"    {step['claim']}  ←  {step['origin']}"
                if step["premises"]:
                    yield "      from " + " and ".join(step["premises"])


def matrix(documents: Sequence[str], claims: Sequence[str]) -> dict:
    """Keep selector order and repetitions. Close each key once and pool grants separately."""
    for name, values in (("documents", documents), ("claims", claims)):
        if not isinstance(values, Sequence) or isinstance(values, str) or not values:
            raise ValueError(f"Give a nonempty sequence of {name}.")
    keys = list(documents)
    _check_documents(keys)
    queries = [dialogue.typed(claim) for claim in claims]
    unique = tuple(dict.fromkeys(keys))
    individual = {key: dialogue.close((key,)) for key in unique}
    pooled = dialogue.close(unique)
    rows = [
        {"claim": p, "statuses": [dialogue.status(individual[key], p) for key in keys],
         "pooled": dialogue.status(pooled, p)}
        for p in queries
    ]
    return {"documents": keys, "rows": rows}


def _matrix_report(result):
    docs = result["documents"]
    claim_width = max(len("Claim"), max(len(row["claim"]) for row in result["rows"]))
    widths = [max(len(key), len("SUPPORTED")) for key in docs]

    def line(claim, cells, pooled):
        columns = [cell.ljust(width) for cell, width in zip(cells, widths)]
        return "  ".join([claim.ljust(claim_width), *columns, pooled])

    yield line("Claim", docs, "POOLED")
    for row in result["rows"]:
        yield line(row["claim"], map(str.upper, row["statuses"]), row["pooled"].upper())


def _report(result):
    docs = result["documents"]
    yield f"Left = {', '.join(docs['left'])}    Right = {', '.join(docs['right'])}"
    if answer := result["query"]:
        yield f"Query  {answer['claim']}"
        for name in ("left", "right", "pooled"):
            yield f"  {name:<7} {answer[name].upper()}"

    for field, label, sides in (
        ("common", "Common", ("left", "right")),
        ("left_only", "Left only", ("left",)),
        ("right_only", "Right only", ("right",)),
        ("new", "New after pooling", ("pooled",)),
    ):
        yield f"\n{label} ({len(result[field])})"
        for claim in result[field]:
            yield f"  {claim}"
            for side in sides:
                proof = result[side][claim]
                yield f"    {side}  ←  {proof['origin']}"
                if proof["premises"]:
                    yield "      from " + " and ".join(proof["premises"])

    yield f"\nConflicts in pooled closure ({len(result['conflicts'])})"
    for pair in result["conflicts"]:
        for claim in pair:
            yield f"  {claim}  ←  {result['pooled'][claim]['origin']}"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.compare", description=__doc__)
    parser.add_argument("left", metavar="LEFT", nargs="?", help="left document key")
    parser.add_argument("right", metavar="RIGHT", nargs="?", help="right document key")
    parser.add_argument("query", metavar="QUERY", nargs="?", help="signed formula, e.g. '!created(word)'")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--matrix", metavar="DOC", nargs="+", action="extend",
                      help="compare these document keys separately and pooled")
    mode.add_argument("--proof-diff", action="store_true",
                      help="show direct versus derived support for shared signs, limited to QUERY if given")
    parser.add_argument("--claim", action="append", help="signed matrix row (repeatable)")
    parser.add_argument("--json", action="store_true", help="print the structured comparison")
    args = parser.parse_args(argv)
    try:
        if args.matrix:
            if args.left is not None or not args.claim:
                parser.error("--matrix requires --claim and no positional arguments")
            result = matrix(args.matrix, args.claim)
            report = _matrix_report
        else:
            if args.claim or args.right is None:
                parser.error("give LEFT RIGHT [QUERY] or --matrix DOC ... --claim CLAIM")
            operation = proof_diff if args.proof_diff else compare
            result = operation(args.left, args.right, args.query)
            report = _proof_report if args.proof_diff else _report
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        print("\n".join(report(result)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
