"""Compare every reading of a signed phrase in separate document fragments."""
import argparse
from collections.abc import Iterable, Mapping, Sequence
from itertools import combinations
import json
import sys

from . import catalog, dialogue

_DEFAULT_CHECKS = 10_000


def _proof(tree, document, passages, fields):
    node = {"claim": tree.claim, "origin": tree.origin,
            "premises": [_proof(child, document, passages, fields) for child in tree.premises]}
    if passages is not None and not tree.premises and tree.claim in dialogue.DOCS[document].claims:
        node["passages"] = [
            {field: getattr(p, field) for field in fields}
            for p in catalog.search(passages, document=document, grant=tree.claim)
        ]
    return node


def reading_table(phrase: str, documents: Iterable[str], *, reading: str | None = None,
                  with_passages: bool = False, credits: bool = False) -> dict:
    """Return JSON-ready rows in registry order, with one cell per distinct key.

    A reading marks a choice without filtering the alternatives. Each document
    supplies its own grants, with no local commitments or shared premises.
    With passages, direct leaves list matching transcriptions in catalog order.
    reading_table("one hypostasis", "Tert25", credits=True) includes passages
    with their catalog work and edition. Unlinked grants keep an empty list.
    """
    phrase = " ".join(phrase.lower().split())
    unsigned = phrase.removeprefix("!").strip()
    if unsigned not in dialogue.PHRASES:
        raise ValueError(f"Unknown phrase {phrase!r}. See python3 dialogue.py --language.")
    key, _ = dialogue.PHRASES[unsigned]
    senses = dialogue.READINGS.get(key)
    if not senses:
        raise ValueError(f"No readings registered for {key!r}.")
    if reading is not None and reading not in senses:
        raise ValueError(f"Unknown reading {reading!r} for {key}. Choose from {', '.join(senses)}.")

    keys = list(dict.fromkeys([documents] if isinstance(documents, str) else documents))
    if not keys:
        raise ValueError("Give at least one document key.")
    for code in keys:
        if code not in dialogue.DOCS:
            raise ValueError(f"Unknown document {code!r}. See python3 -m casaubon list.")

    passages = catalog.load() if with_passages or credits else None
    fields = ("id", "language", "locator", "url", "excerpt", "gloss", "reading")
    if credits:
        fields += ("work", "edition")
    closures = {code: dialogue.close((code,)) for code in keys}
    rows = []
    for sense in senses:
        claim = dialogue.elaborate(phrase, {key: sense})
        cells = []
        for code, known in closures.items():
            cells.append({
                "document": code,
                "verdict": dialogue.status(known, claim),
                "proofs": [_proof(known[p], code, passages, fields)
                           for p in (claim, dialogue.flip(claim)) if p in known],
            })
        rows.append({"sense": sense, "claim": claim, "cells": cells})
    return {
        "phrase": phrase, "key": key, "documents": keys,
        "status": "ambiguous" if reading is None else "resolved",
        "reading": reading, "rows": rows,
    }


def reading_cost(phrase: str, documents: Iterable[str] | None = None, *,
                 max_checks: int = _DEFAULT_CHECKS, all_minima: bool = False) -> dict:
    """Find a smallest subset preserving every available verdict distinction.

    reading_cost("one nature", ["553", "681"]) needs both documents.
    Omit documents for the full registry. The budget counts subsets, including
    the empty set. On truncation the full vectors and their ties remain exact.
    With all_minima=True, collect every success at the first winning size in
    minima. If truncated, this list can be incomplete even with a known minimum.
    """
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    table = reading_table(phrase, dialogue.DOCS if documents is None else documents)
    keys = table["documents"]
    rows = []
    groups = {}
    for row in table["rows"]:
        vector = [cell["verdict"] for cell in row["cells"]]
        rows.append({"sense": row["sense"], "claim": row["claim"], "vector": vector})
        groups.setdefault(tuple(vector), []).append(row["sense"])

    report = {
        "phrase": table["phrase"], "key": table["key"], "documents": keys, "rows": rows,
        "indistinguishable": [group for group in groups.values() if len(group) > 1],
        "max_checks": max_checks, "checked": 0, "truncated": False, "minimum": None,
        "lower_bound": 0, "upper_bound": len(keys),
    }
    if all_minima:
        report["minima"] = []
    for size in range(len(keys) + 1):
        report["lower_bound"] = size
        for indices in combinations(range(len(keys)), size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            report["checked"] += 1
            # Projection can merge full vectors but can never split a tie.
            if len({tuple(v[i] for i in indices) for v in groups}) == len(groups):
                subset = [keys[i] for i in indices]
                if report["minimum"] is None:
                    report["minimum"] = subset
                    report["upper_bound"] = size
                if not all_minima:
                    return report
                report["minima"].append(subset)
        if report["minimum"] is not None:
            return report
    raise AssertionError("The full set must preserve every distinction.")


def _environment(side, choices):
    if not isinstance(choices, Mapping):
        raise ValueError(f"Give a mapping of reading axes to senses for {side}.")
    readings = dict(choices)
    for axis, sense in readings.items():
        if axis not in dialogue.READINGS:
            raise ValueError(f"Unknown reading axis {axis!r} on {side}.")
        senses = dialogue.READINGS[axis]
        if not isinstance(sense, str) or sense not in senses:
            raise ValueError(f"Unknown reading {sense!r} for {axis} on {side}. "
                             f"Choose from {', '.join(senses)}.")
    return readings


def reading_delta(questions: Sequence[str], document: str, left: Mapping[str, str],
                  right: Mapping[str, str]) -> list[dict]:
    """Compare two reading environments over one fixed document closure.

    Keep changed occurrences in input order, with original text and 1-based
    positions. An ambiguous side has neither a claim nor a verdict.
    """
    if not isinstance(questions, Sequence) or isinstance(questions, (str, bytes)):
        raise ValueError("Give an ordered sequence of questions.")
    if not isinstance(document, str) or document not in dialogue.DOCS:
        raise ValueError(f"Unknown document {document!r}. See python3 -m casaubon list.")
    left = _environment("left", left)
    right = _environment("right", right)
    known = dialogue.close((document,))

    def answer(question, readings):
        try:
            claim = dialogue.elaborate(question, readings)
        except dialogue.Ambiguous:
            return {"claim": None, "verdict": None, "ambiguous": True}
        return {"claim": claim, "verdict": dialogue.status(known, claim), "ambiguous": False}

    rows = []
    for position, question in enumerate(questions, 1):
        if not isinstance(question, str):
            raise ValueError(f"Question {position} must be text.")
        before, after = answer(question, left), answer(question, right)
        if before != after:
            rows.append({"position": position, "question": question, "left": before, "right": after})
    return rows


def _lines(proof, indent="    "):
    yield f"{indent}{proof['claim']}  ←  {proof['origin']}"
    if proof.get("passages") == []:
        yield f"{indent}  No linked transcription for this grant"
    for p in proof.get("passages", ()):
        yield f"{indent}  [{p['id']} · {p['language']}] {p['locator']}"
        if "work" in p:
            yield f"{indent}    Work · {p['work']}"
            yield f"{indent}    Edition · {p['edition']}"
        yield f"{indent}    {p['excerpt']}"
        yield f"{indent}    Gloss · {p['gloss']}"
        yield f"{indent}    Editorial reading · {p['reading']}"
        yield f"{indent}    {p['url']}"
    for child in proof["premises"]:
        yield from _lines(child, indent + "  ")


def _report(table):
    yield f"{table['status'].upper()}  {table['phrase']}"
    width = max(map(len, table["documents"]))
    for row in table["rows"]:
        mark = " (selected)" if row["sense"] == table["reading"] else ""
        yield f"\nread {table['key']} {row['sense']}{mark}  →  {row['claim']}"
        for cell in row["cells"]:
            yield f"  {cell['document']:<{width}}  {cell['verdict'].upper()}"
            for proof in cell["proofs"]:
                yield from _lines(proof)


def _cost_report(result):
    yield f"Reading cost  {result['phrase']}"
    for row in result["rows"]:
        yield f"  {row['sense']}  →  {row['claim']}"
        yield "    " + "  ".join(f"{key} {status.upper()}"
                                for key, status in zip(result["documents"], row["vector"]))
    for group in result["indistinguishable"]:
        yield "Tied verdicts  " + ", ".join(group)
    yield f"Subsets checked  {result['checked']} of {result['max_checks']} allowed"
    if result["minimum"] is None:
        yield (f"TRUNCATED  Minimum unknown, size bounds "
               f"[{result['lower_bound']}, {result['upper_bound']}]")
        return
    if "minima" in result:
        yield f"Minimum size  {result['lower_bound']}"
        if result["truncated"]:
            yield "TRUNCATED  Enumeration incomplete"
    for subset in result.get("minima", [result["minimum"]]):
        yield "Minimum  " + (", ".join(subset) or "(empty set)")


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="python3 -m casaubon.readings", description=__doc__,
        epilog="Example: %(prog)s 'one hypostasis' Tert25 --credits")
    parser.add_argument("phrase", help="quoted phrase, e.g. 'one will' or '!God suffered'")
    parser.add_argument("documents", metavar="DOCUMENT", nargs="*",
                        help="case-sensitive keys (omit with --cost for all documents)")
    parser.add_argument("--reading", metavar="SENSE", help="mark a sense without hiding the others")
    parser.add_argument("--with-passages", action="store_true",
                        help="show catalog excerpts and editorial readings for direct grants")
    # Keep the former unambiguous abbreviation when adding --cost.
    parser.add_argument("--credits", "--c", action="store_true",
                        help="include passages with work and edition for linked direct grants")
    parser.add_argument("--cost", action="store_true",
                        help="find the fewest documents preserving all verdict distinctions")
    parser.add_argument("--all-minima", action="store_true",
                        help="with --cost, list every smallest set within the check budget")
    parser.add_argument("--max-checks", type=int, metavar="N",
                        help=f"limit --cost to N subset checks (default {_DEFAULT_CHECKS})")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_intermixed_args(argv)
    if args.cost and (args.reading is not None or args.with_passages or args.credits):
        parser.error("--cost cannot be combined with --reading, --with-passages or --credits")
    if not args.cost and args.max_checks is not None:
        parser.error("--max-checks requires --cost")
    if not args.cost and args.all_minima:
        parser.error("--all-minima requires --cost")
    try:
        if args.cost:
            limit = _DEFAULT_CHECKS if args.max_checks is None else args.max_checks
            result = reading_cost(args.phrase, args.documents or None, max_checks=limit,
                                  all_minima=args.all_minima)
        else:
            result = reading_table(args.phrase, args.documents, reading=args.reading,
                                   with_passages=args.with_passages, credits=args.credits)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("\n".join(_cost_report(result) if args.cost else _report(result)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
