"""Export the historical catalog as UTF-8 TEI P5 XML."""

import argparse
from pathlib import Path
import sys
from xml.etree import ElementTree as ET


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
    for grant in passage.grants:
        note = ET.SubElement(paragraph, "note", type="grant", resp="#local.editor")
        ET.SubElement(note, "code").text = grant
        ET.SubElement(note, "seg", type="locator").text = document.claims[grant]


def render(passages):
    """Serialize validated catalog passages in input order to XML bytes."""
    from .registry import DOCS

    root = ET.Element("TEI", {"xmlns": "http://www.tei-c.org/ns/1.0", "xml:lang": "en"})
    _header(root)
    text = ET.SubElement(root, "text")
    body = ET.SubElement(text, "body")
    documents = {}
    for passage in passages:
        document = None
        if passage.document is not None:
            document = DOCS[passage.document]
            documents[passage.document] = document
        _passage(body, passage, document)

    if documents:
        back = ET.SubElement(text, "back")
        bibliography = ET.SubElement(ET.SubElement(back, "div", type="documents"), "listBibl")
        for key, doc in documents.items():
            record = ET.SubElement(bibliography, "bibl", {"xml:id": "doc." + key, "n": key})
            ET.SubElement(record, "title").text = doc.title
            ET.SubElement(record, "ptr", target=doc.url)
            ET.SubElement(record, "note", type="mapping").text = f"sources/{doc.case}/case.json"

    ET.indent(root)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, metavar="FILE",
                        help="create a new file (default: standard output)")
    args = parser.parse_args(argv)
    try:
        # Registry discovery also reads source files and may report input errors.
        from . import catalog

        data = render(catalog.load())
        if args.output is None:
            sys.stdout.buffer.write(data)
        else:
            with args.output.open("xb") as output:
                output.write(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
