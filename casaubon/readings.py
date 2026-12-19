"""Compare every reading of a signed phrase in separate document fragments."""
import argparse
from collections.abc import Iterable
import json
import sys

from . import dialogue


def _proof(tree):
    return {"claim": tree.claim, "origin": tree.origin,
            "premises": [_proof(child) for child in tree.premises]}


def reading_table(phrase: str, documents: Iterable[str], *, reading: str | None = None) -> dict:
    """Return JSON-ready rows in registry order, with one cell per distinct key.

    A reading marks a choice without filtering the alternatives. Each document
    supplies its own grants, with no local commitments or shared premises.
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

    closures = {code: dialogue.close((code,)) for code in keys}
    rows = []
    for sense in senses:
        claim = dialogue.elaborate(phrase, {key: sense})
        cells = []
        for code, known in closures.items():
            cells.append({
                "document": code,
                "verdict": dialogue.status(known, claim),
                "proofs": [_proof(known[p]) for p in (claim, dialogue.flip(claim)) if p in known],
            })
        rows.append({"sense": sense, "claim": claim, "cells": cells})
    return {
        "phrase": phrase, "key": key, "documents": keys,
        "status": "ambiguous" if reading is None else "resolved",
        "reading": reading, "rows": rows,
    }


def _lines(proof, indent="    "):
    yield f"{indent}{proof['claim']}  ←  {proof['origin']}"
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


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.readings", description=__doc__)
    parser.add_argument("phrase", help="quoted phrase, e.g. 'one will' or '!God suffered'")
    parser.add_argument("documents", metavar="DOCUMENT", nargs="+", help="case-sensitive key")
    parser.add_argument("--reading", metavar="SENSE", help="mark a sense without hiding the others")
    parser.add_argument("--json", action="store_true", help="print the structured table")
    args = parser.parse_args(argv)
    try:
        table = reading_table(args.phrase, args.documents, reading=args.reading)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(table, ensure_ascii=False, indent=2))
    else:
        print("\n".join(_report(table)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
