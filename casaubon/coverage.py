"""Audit catalog links to direct signed grants in registry order."""

import argparse
import json
import sys
from collections import defaultdict


def _summary(rows):
    sizes = [row["count"] for row in rows]
    zero = sizes.count(0)
    one = sizes.count(1)
    return {
        "grants": len(sizes),
        "covered": len(sizes) - zero,
        "zero": zero,
        "one": one,
        "multiple": len(sizes) - zero - one,
    }


def audit(documents, passages):
    """Join validated catalog entries to registry grants without taking closure."""
    links = defaultdict(list)
    catalog_only = []
    for passage in passages:
        ref = dict(id=passage.id, language=passage.language,
                   work=passage.work, locator=passage.locator)
        if passage.document is None:
            catalog_only.append(ref)
        for grant in passage.grants:
            links[passage.document, grant].append(ref)

    inventory = []
    for key, doc in documents.items():
        rows = []
        for grant, locator in doc.claims.items():
            excerpts = links[key, grant]
            rows.append(dict(locator=locator, grant=grant, count=len(excerpts), excerpts=excerpts))
        inventory.append(dict(key=key, title=doc.title, case=doc.case,
                              totals=_summary(rows), grants=rows))

    totals = _summary(row for doc in inventory for row in doc["grants"])
    totals.update(documents=len(inventory), excerpts=len(passages), catalog_only=len(catalog_only))
    return dict(totals=totals, documents=inventory, catalog_only=catalog_only)


def _fraction(totals):
    return ("{covered}/{grants} direct grants covered · {zero} without excerpts, "
            "{one} with one, {multiple} with multiple").format(**totals)


def format_text(report):
    totals = report["totals"]
    lines = ["Overall · " + _fraction(totals),
             "{documents} documents · {excerpts} catalog excerpts".format(**totals)]
    for doc in report["documents"]:
        lines.extend(["", f"[{doc['key']}] {doc['title']} · {doc['case']}",
                      "  " + _fraction(doc["totals"])])
        for row in doc["grants"]:
            refs = ", ".join(f"{p['id']} ({p['language']})" for p in row["excerpts"])
            lines.append(f"  {row['locator']} · {row['grant']} · {row['count']}  {refs}".rstrip())

    lines.extend(["", "Catalog only · {catalog_only}/{excerpts} excerpts".format(**totals)])
    for p in report["catalog_only"]:
        lines.append(f"  {p['id']} ({p['language']}) · {p['work']} · {p['locator']}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit the inventory as JSON")
    args = parser.parse_args(argv)
    try:
        from . import catalog, registry
        report = audit(registry.DOCS, catalog.load())
    except (OSError, ValueError) as error:
        parser.error(str(error))
    output = json.dumps(report, ensure_ascii=False, indent=2) if args.json else format_text(report)
    sys.stdout.buffer.write((output + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
