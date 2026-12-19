"""Read the bundled Greek and Latin witnesses of John without a network."""

import argparse
import json
import re
from pathlib import Path

from .catalog import fold

ROOT = Path(__file__).resolve().parents[1] / "sources" / "_texts"
BOOKS = {
    "wh": ("john-wh.txt", "Greek · Westcott and Hort 1881 (Robinson)"),
    "clementine": ("john-clementine.txt", "Latin · Clementine Vulgate (latVUC)"),
}
# Local reading aids only. Catalog citations and formal grants remain separate.
JOHN_REFS = {
    "john-word-grc": "1:1", "john-word-la": "1:1",
    "john-flesh-grc": "1:14", "john-flesh-la": "1:14",
    "john-spirit-grc": "15:26", "john-spirit": "15:26",
}
REFERENCE = re.compile(r"([1-9][0-9]?)(?::([1-9][0-9]?))?")


def read_book(edition):
    path = ROOT / BOOKS[edition][0]
    result = {}
    previous = (0, 0)
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        ref, _, text = line.partition(" ")
        match = REFERENCE.fullmatch(ref)
        if not match or not match[2]:
            raise ValueError(f"{path.name}, line {number}: expected chapter:verse")
        position = (int(match[1]), int(match[2]))
        if position <= previous or (not text and (edition, ref) != ("wh", "5:4")):
            raise ValueError(f"{path.name}, line {number}: unexpected record {ref}")
        result[ref] = text
        previous = position
    return result


def lookup(reference=None, *, edition=None, search=None):
    if reference is not None and not REFERENCE.fullmatch(reference):
        raise ValueError("Use a chapter or chapter:verse, for example 15 or 15:26.")
    if edition is not None and edition not in BOOKS:
        raise ValueError("Unknown edition")
    needle = fold(search.strip()) if search is not None else None
    if needle == "":
        raise ValueError("Enter a search term.")
    rows = []
    found_reference = False
    for key, (_, label) in BOOKS.items():
        if edition and key != edition:
            continue
        for ref, text in read_book(key).items():
            if reference and reference not in (ref, ref.split(":")[0]):
                continue
            found_reference = True
            if needle is None or needle in fold(text):
                rows.append({"edition": key, "label": label, "reference": ref, "text": text})
    if not found_reference:
        raise ValueError(f"John {reference} does not occur in the selected edition(s).")
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog=(
            "References are local to each edition. Numbering varies, especially in chapters 6 and 11. "
            "The Latin volume is the Clementine Vulgate. See sources/_texts/README.md."
        ),
    )
    parser.add_argument("reference", nargs="?", help="Chapter or chapter:verse")
    parser.add_argument("--edition", choices=BOOKS)
    parser.add_argument("--search", help="Find a case- and accent-insensitive substring")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if not args.reference and args.search is None:
        parser.error("Supply a chapter, a verse or --search.")
    try:
        rows = lookup(args.reference, edition=args.edition, search=args.search)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    if not rows:
        print("No matching verses.")
    previous = None
    for row in rows:
        if previous != row["edition"]:
            if previous:
                print()
            print(row["label"])
            previous = row["edition"]
        print(row["reference"], row["text"] or "[empty verse marker in this edition]")


if __name__ == "__main__":
    main()
