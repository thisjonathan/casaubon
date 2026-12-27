"""Export or inspect the historical catalog's UTF-8 TEI P5 profile."""

import argparse
from dataclasses import fields
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET


_TEI = "http://www.tei-c.org/ns/1.0"
_NS = {"": _TEI}
_XML = "{http://www.w3.org/XML/1998/namespace}"
_ID = _XML + "id"
_FORBIDDEN_XML = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]")


def _registry_text(value, key, field):
    """ElementTree can serialize characters forbidden by XML 1.0."""
    invalid = _FORBIDDEN_XML.search(value)
    if invalid:
        raise ValueError(f"TEI — document {key} {field} contains U+{ord(invalid[0]):04X} "
                         "forbidden by XML 1.0")
    return value


def _header(root):
    desc = ET.SubElement(ET.SubElement(root, "teiHeader"), "fileDesc")
    titles = ET.SubElement(desc, "titleStmt")
    ET.SubElement(titles, "title").text = "Casaubon historical catalog"
    responsibility = ET.SubElement(titles, "respStmt")
    ET.SubElement(responsibility, "resp").text = "Glosses, readings and grant mappings"
    ET.SubElement(responsibility, "name", {"xml:id": "local.editor"}).text = "Casaubon editors"
    publication = ET.SubElement(desc, "publicationStmt")
    ET.SubElement(publication, "p").text = "Local offline export."
    source = ET.SubElement(desc, "sourceDesc")
    ET.SubElement(source, "p").text = (
        "Short transcriptions from sources/catalog.json with individual edition citations. "
        "Document links identify local case mappings."
    )


def _passage(body, passage, document):
    entry = ET.SubElement(body, "div", {"type": "passage", "xml:id": passage.id})
    if document is not None:
        entry.set("corresp", "#doc." + passage.document)
    paragraph = ET.SubElement(entry, "p")
    citation = ET.SubElement(paragraph, "cit")
    ET.SubElement(citation, "quote", {"xml:lang": passage.language}).text = passage.excerpt
    source = ET.SubElement(citation, "bibl")
    ET.SubElement(source, "title").text = passage.work
    ET.SubElement(source, "edition").text = passage.edition
    ET.SubElement(source, "citedRange").text = passage.locator
    ET.SubElement(source, "ptr", target=passage.url)

    for kind, text in (("gloss", passage.gloss), ("reading", passage.reading)):
        ET.SubElement(paragraph, "note", type=kind, resp="#local.editor").text = text
    seen_grants = set()
    for grant in passage.grants:
        if grant in seen_grants:
            raise ValueError(f"TEI — passage {passage.id!r} has repeated grant {grant!r}")
        if document is None:
            raise ValueError(f"TEI — passage {passage.id!r} is unlinked but has grant {grant!r}")
        if grant not in document.claims:
            raise ValueError(f"TEI — passage {passage.id!r} — {grant!r} is not a direct grant "
                             f"of {passage.document}")
        seen_grants.add(grant)
        note = ET.SubElement(paragraph, "note", type="grant", resp="#local.editor")
        ET.SubElement(note, "code").text = grant
        ET.SubElement(note, "seg", type="locator").text = _registry_text(
            document.claims[grant], passage.document, f"locator for {grant}")


def render(passages):
    """Serialize a nonempty iterable of validated passages in input order.

    Reject duplicate passage IDs, unknown documents and repeated grants.
    Each grant must be a direct grant of the passage's linked document.
    """
    from .registry import DOCS

    root = ET.Element("TEI", {"xmlns": _TEI, "xml:lang": "en"})
    _header(root)
    text = ET.SubElement(root, "text")
    body = ET.SubElement(text, "body")
    documents = {}
    passage_ids = set()
    for passage in passages:
        if passage.id in passage_ids:
            raise ValueError(f"TEI — duplicate xml:id {passage.id!r}")
        passage_ids.add(passage.id)
        document = None
        if passage.document is not None:
            document = DOCS.get(passage.document)
            if document is None:
                raise ValueError(f"TEI — passage {passage.id!r} links to unknown document "
                                 f"{passage.document!r}")
            documents[passage.document] = document
        _passage(body, passage, document)

    if not passage_ids:
        raise ValueError("TEI — expected a nonempty text/body")

    if documents:
        back = ET.SubElement(text, "back")
        bibliography = ET.SubElement(ET.SubElement(back, "div", type="documents"), "listBibl")
        for key, doc in documents.items():
            record = ET.SubElement(bibliography, "bibl", {"xml:id": "doc." + key, "n": key})
            ET.SubElement(record, "title").text = _registry_text(doc.title, key, "title")
            ET.SubElement(record, "ptr", target=_registry_text(doc.url, key, "url"))
            ET.SubElement(record, "note", type="mapping").text = f"sources/{doc.case}/case.json"

    ET.indent(root)
    data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    # XML parsers normalize literal CR and CRLF to LF. Escape after markup quoting.
    return data.replace(b"\r", b"&#13;") + b"\n"


class _ProfileBuilder(ET.TreeBuilder):
    # Reject constructs that the default parser would discard or expand.
    def doctype(self, name, pubid, system):
        raise ValueError("TEI XML — unsupported DOCTYPE")

    def comment(self, text):
        raise ValueError("TEI XML — unsupported comment")

    def pi(self, target, text):
        raise ValueError("TEI XML — unsupported processing instruction")


def _record(entry):
    from .catalog import _passage

    def required(path):
        node = entry.find(path, _NS)
        if node is None:
            raise ValueError(f"missing {path}")
        return node

    link = entry.get("corresp")
    if link is not None and not link.startswith("#doc."):
        raise ValueError("expected corresp='#doc.KEY'")
    quote = required("p/cit/quote")
    return _passage({
        "id": entry.get(_ID),
        "language": quote.get(_XML + "lang"),
        "excerpt": quote.text,
        "work": required("p/cit/bibl/title").text,
        "edition": required("p/cit/bibl/edition").text,
        "locator": required("p/cit/bibl/citedRange").text,
        "url": required("p/cit/bibl/ptr").get("target"),
        "gloss": required("p/note[@type='gloss']").text,
        "reading": required("p/note[@type='reading']").text,
        "document": link.removeprefix("#doc.") if link is not None else None,
        "grants": [note.findtext("code", namespaces=_NS)
                   for note in entry.findall("p/note[@type='grant']", _NS)],
    })


def _compare(node, expected, path):
    """Check the complete structure and registry data against a fresh export."""
    if node.tag != expected.tag:
        raise ValueError(f"{path} — unexpected element {node.tag!r}")
    if node.attrib != expected.attrib:
        raise ValueError(f"{path} — expected attributes {expected.attrib!r}")
    if len(node) != len(expected):
        raise ValueError(f"{path} — expected {len(expected)} children, found {len(node)}")
    if len(node):
        if (node.text or "").strip(" \t\r\n"):
            raise ValueError(f"{path} — unexpected mixed content")
    elif node.text != expected.text:
        raise ValueError(f"{path} — expected {expected.text!r}")
    if (node.tail or "").strip(" \t\r\n"):
        raise ValueError(f"{path} — unexpected trailing text")
    for i, (child, ref) in enumerate(zip(node, expected), 1):
        name = ref.tag.removeprefix("{" + _TEI + "}")
        _compare(child, ref, f"{path}/{name}[{ref.get(_ID, i)}]")


def parse(data: bytes):
    """Recover a nonempty tuple of validated catalog passages from UTF-8 XML bytes."""
    try:
        xml = data.decode("utf-8").removeprefix("\ufeff")
    except UnicodeDecodeError as error:
        raise ValueError(f"TEI XML — invalid UTF-8 at byte {error.start}") from error
    # ElementTree would consume a second BOM after the declaration check.
    if xml.startswith("\ufeff"):
        raise ValueError("TEI XML — duplicate UTF-8 BOM")
    if "\0" in xml:
        raise ValueError("TEI XML — expected UTF-8 without NUL")
    if re.match(r"<\?xml\s", xml):
        declaration = xml.partition("?>")[0]
        if not re.match(r"""<\?xml\s+version\s*=\s*['"]1\.0['"]""", declaration):
            raise ValueError("TEI XML — expected XML 1.0 declaration")
        encoding = re.search(r"""encoding\s*=\s*['"]([^'"]+)['"]""", declaration)
        if encoding and encoding[1].lower() != "utf-8":
            raise ValueError("TEI XML — expected UTF-8 declaration")
    try:
        root = ET.fromstring(xml, parser=ET.XMLParser(target=_ProfileBuilder()))
    except ET.ParseError as error:
        raise ValueError(f"TEI XML — {error}") from error

    ids = set()
    for node in root.iter():
        key = node.get(_ID)
        if key is not None:
            if key in ids:
                raise ValueError(f"TEI — duplicate xml:id {key!r}")
            ids.add(key)
    body = root.find("text/body", _NS)
    if root.tag != f"{{{_TEI}}}TEI" or body is None or not len(body):
        raise ValueError("expected a TEI document with a nonempty text/body")
    rows = []
    for i, entry in enumerate(body, 1):
        try:
            rows.append(_record(entry))
        except ValueError as error:
            raise ValueError(f"body entry {i} ({entry.get(_ID)!r}) — {error}") from error
    _compare(root, ET.fromstring(render(rows)), "TEI")
    return tuple(rows)


def _compare_catalog(rows, catalog_rows):
    by_id = {row.id: row for row in catalog_rows}
    differences = []
    for row in rows:
        expected = by_id.get(row.id)
        if expected is None:
            differences.append(f"{row.id} — unknown catalog ID")
            continue
        changed = [f.name for f in fields(row)
                   if getattr(row, f.name) != getattr(expected, f.name)]
        if changed:
            differences.append(f"{row.id} — changed fields: {', '.join(changed)}")
    if differences:
        raise ValueError("\n".join(differences))


class _StoreOnce(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        if getattr(namespace, self.dest) is not None:
            parser.error(f"{option_string} may only be specified once")
        setattr(namespace, self.dest, values)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--output", action=_StoreOnce, type=Path, metavar="FILE",
                      help="create a new file (default: standard output)")
    mode.add_argument("--inspect", action=_StoreOnce, type=Path, metavar="FILE",
                      help="validate a local export and print its catalog passages")
    parser.add_argument("--compare-catalog", action="store_true",
                        help="with --inspect, require each passage to match the local catalog by ID")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--document", action=_StoreOnce, metavar="KEY",
                           help="export passages mapped to one registered document key")
    selection.add_argument("--unlinked", action="store_true",
                           help="export only passages without a document mapping")
    parser.add_argument("--language", action=_StoreOnce, choices=("grc", "la"),
                        help="restrict export by excerpt language")
    args = parser.parse_args(argv)
    if args.compare_catalog and args.inspect is None:
        parser.error("--compare-catalog requires --inspect FILE")
    if args.inspect is not None and (
        args.document is not None or args.unlinked or args.language is not None
    ):
        parser.error("--document, --unlinked and --language cannot be used with --inspect")
    try:
        # Registry discovery also reads source files and may report input errors.
        from . import catalog
        from .registry import DOCS

        if args.inspect is not None:
            try:
                rows = parse(args.inspect.read_bytes())
                if args.compare_catalog:
                    _compare_catalog(rows, catalog.load())
            except ValueError as error:
                raise ValueError(f"{args.inspect} — {error}") from error
            for row in rows:
                sys.stdout.buffer.write((catalog.format_passage(row) + "\n\n").encode("utf-8"))
            return
        if args.document is not None and args.document not in DOCS:
            raise ValueError(f"unknown document {args.document!r}")
        rows = tuple(catalog.search(catalog.load(), document=args.document,
                                    language=args.language, linked=False if args.unlinked else None))
        if not rows:
            raise ValueError("no matching passages for TEI export")
        data = render(rows)
        if args.output is None:
            sys.stdout.buffer.write(data)
        else:
            with args.output.open("xb") as output:
                output.write(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
