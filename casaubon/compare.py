"""Compare two document fragments and show what pooling their grants adds."""
import argparse
import json
import sys

from . import dialogue
from .registry import DOCS


def _speaker(side: str | dialogue.Speaker) -> dialogue.Speaker:
    voice = dialogue.Speaker(books=(side,)) if isinstance(side, str) else side
    for key in voice.books:
        if key not in DOCS:
            raise ValueError(f"Unknown document {key!r}. Run python3 -m casaubon list.")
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
    parser.add_argument("left", metavar="LEFT", help="left document key")
    parser.add_argument("right", metavar="RIGHT", help="right document key")
    parser.add_argument("query", metavar="QUERY", nargs="?", help="signed formula, e.g. '!created(word)'")
    parser.add_argument("--json", action="store_true", help="print the structured comparison")
    args = parser.parse_args(argv)
    try:
        result = compare(args.left, args.right, args.query)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        print("\n".join(_report(result)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
