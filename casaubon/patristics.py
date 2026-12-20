"""Read the local First1KGreek editions by their own numbered divisions."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from xml.etree import ElementTree as ET

from .matching import fold

ROOT = Path(__file__).resolve().parents[1] / "sources" / "_texts" / "first1k"
TEI = "{http://www.tei-c.org/ns/1.0}"


def editions():
    return json.loads((ROOT / "editions.json").read_text(encoding="utf-8"))["editions"]


def _words(element):
    # A note can interrupt a sentence. Its tail belongs to the parent.
    yield element.text or ""
    for child in element:
        if child.tag not in (TEI + "note", TEI + "del"):
            yield from _words(child)
        yield child.tail or ""


def _sections(node, numbers=()):
    for child in node.findall(TEI + "div"):
        yield from _sections(child, (*numbers, child.attrib["n"]))
    paragraphs = node.findall(TEI + "p")
    if paragraphs:
        text = "\n".join(" ".join("".join(_words(p)).split()) for p in paragraphs)
        yield ".".join(numbers), text


def read_edition(key):
    """Return the title, edition URN and ordered local references with reading text."""
    entry = editions().get(key)
    if entry is None:
        raise ValueError(f"Unknown edition {key!r}.")
    raw = (ROOT / entry["file"]).read_bytes()
    if sha256(raw).hexdigest() != entry["sha256"]:
        raise ValueError(f"Unexpected bytes for {key}. Check the pinned edition.")
    root = ET.fromstring(raw)
    title = root.findtext(f".//{TEI}titleStmt/{TEI}title")
    body = root.find(f"{TEI}text/{TEI}body/{TEI}div")
    sections = {}
    for ref, text in _sections(body):
        if not ref or ref in sections or not text.strip():
            raise ValueError(f"Invalid section {key} {ref}.")
        sections[ref] = text
    return title, body.attrib["n"], sections


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="With no arguments list the editions. See sources/_texts/first1k/README.md.",
    )
    parser.add_argument("edition", nargs="?")
    parser.add_argument("reference", nargs="?", help="Exact section, e.g. 8 or 1.1")
    parser.add_argument("--search", help="Find a substring, ignoring case and accents")
    args = parser.parse_args(argv)
    needle = fold(args.search.strip()) if args.search is not None else None
    if needle == "" or (needle and not args.edition):
        parser.error("Search requires an edition and a nonempty term.")
    try:
        if not args.edition:
            for key in editions():
                title, _, sections = read_edition(key)
                print(f"{key:14} {title} ({len(sections)} sections)")
            return
        title, urn, sections = read_edition(args.edition)
        if args.reference:
            if args.reference not in sections:
                parser.error(f"No section {args.reference} in {args.edition}.")
            sections = {args.reference: sections[args.reference]}
        print(title, urn, sep="\n")
        found = False
        for ref, text in sections.items():
            if needle is None or needle in fold(text):
                print(f"\n[{ref}] {text}")
                found = True
        if not found:
            print("No matching sections.")
    except (OSError, ValueError, ET.ParseError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
