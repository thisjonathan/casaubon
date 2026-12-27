"""List catalog edition citations and registry locators offline as Markdown or JSON."""

import argparse
from collections import defaultdict
from hashlib import sha256
from html import escape
import json
import re
import sys


def _edition_key(identity):
    encoded = json.dumps(identity, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return "ed-" + sha256(encoded).hexdigest()[:20]


def build(documents, passages):
    """Index validated catalog passages and their registry by exact citation and key."""
    groups = defaultdict(list)
    linked = defaultdict(list)
    witnesses = defaultdict(list)
    seen = set()
    for p in sorted(passages, key=lambda p: p.id):
        if p.id in seen:
            raise ValueError(f"duplicate excerpt ID {p.id}")
        seen.add(p.id)
        groups[p.work, p.language, p.edition, p.url].append(
            dict(id=p.id, locator=p.locator, document=p.document, grants=list(p.grants),
                 reading=p.reading)
        )
        if p.document is not None:
            if p.document not in documents:
                raise ValueError(f"{p.id} refers to missing document {p.document}")
            linked[p.document].append(p.id)
            for grant in p.grants:
                if grant not in documents[p.document].claims:
                    raise ValueError(f"{p.id} refers to missing grant {p.document} {grant}")
                witnesses[p.document, grant].append(p.id)

    editions = []
    keys = set()
    for identity, excerpts in sorted(groups.items()):
        key = _edition_key(identity)
        if key in keys:
            raise ValueError(f"edition key collision for {key}")
        keys.add(key)
        work, language, edition, url = identity
        editions.append(dict(key=key, work=work, language=language, edition=edition,
                             url=url, excerpts=excerpts))

    registry = []
    for key, doc in sorted(documents.items()):
        grants = [
            dict(locator=locator, grant=grant, excerpt_ids=witnesses[key, grant])
            for grant, locator in sorted(doc.claims.items(), key=lambda item: (item[1], item[0]))
        ]
        registry.append(dict(key=key, title=doc.title, url=doc.url,
                             mapping=f"sources/{doc.case}/case.json",
                             excerpt_ids=linked[key], grants=grants))
    return dict(schema="casaubon.bibliography.v1", catalog="sources/catalog.json",
                editions=editions, documents=registry)


def _visible(text):
    # Escape literal backslashes too, so they cannot mimic a control escape.
    return "".join(c if c.isprintable() and c != "\\" else ascii(c)[1:-1] for c in text)


def _inline(text):
    content = text.lstrip(" ")
    indent = "&#160;" * (len(text) - len(content))
    return indent + re.sub(r"([\\`*_{}\[\]|#!~])", r"\\\1", escape(_visible(content), quote=False))


def _locator(text):
    # Keep the first space breakable and insert references after inline escaping.
    return re.sub(r"(?<=\S) ( +)(?=\S)", lambda m: " " + "&#160;" * len(m[1]), _inline(text))


def _url(text):
    # Use a longer fence than any run in the URL. CommonMark removes paired padding.
    text = _visible(text)
    fence = "`" * (1 + max(map(len, re.findall(r"`+", text)), default=0))
    if text.endswith("`"):
        text = f" {text} "
    return fence + text + fence


def _ids(ids):
    return ", ".join(f"`{i}`" for i in ids)


def format_markdown(data):
    """Render a build result as a CommonMark bibliography with a document index."""
    lines = ["# Casaubon bibliography", "",
             f"Catalog · `{data['catalog']}` · URLs are unverified references.",
             "Edition labels are transcribed as supplied. Authorship, dates and publisher "
             "are not separately recorded.", "", "## Catalog editions"]
    for e in data["editions"]:
        lines.extend(["", f"### {_inline(e['work'])} · `{e['language']}`",
                      "", f"Edition · {_inline(e['edition'])} · `{e['key']}`",
                      "", f"Edition URL · {_url(e['url'])}", ""])
        for row in e["excerpts"]:
            link = "Catalog only"
            if row["document"] is not None:
                grants = _ids(row["grants"]) or "No direct grants linked"
                link = f"Document `{row['document']}` · {grants}"
            lines.extend([f"- `{row['id']}` · {_locator(row['locator'])}  ",
                          f"  {link}  ", f"  Local reading · {_inline(row['reading'])}"])

    lines.extend(["", "## Registry documents", "",
                  "Each signed grant is listed at its local mapping locator. "
                  "Missing links describe catalog coverage only."])
    for doc in data["documents"]:
        lines.extend(["", f"### `{doc['key']}` · {_inline(doc['title'])}", "",
                      f"Document URL · {_url(doc['url'])}", "",
                      f"`{doc['mapping']}` · {_ids(doc['excerpt_ids']) or 'No catalog excerpts'}", ""])
        for row in doc["grants"]:
            ids = _ids(row["excerpt_ids"]) or "No excerpt link"
            # Start the item with trusted text so a locator cannot open a nested list.
            lines.append(f"- Locator · {_locator(row['locator'])} · `{row['grant']}` · {ids}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="write versioned JSON instead of Markdown")
    args = parser.parse_args(argv)
    try:
        from . import catalog, registry
        data = build(registry.DOCS, catalog.load())
    except (OSError, ValueError) as error:
        parser.error(_visible(str(error)))
    output = json.dumps(data, ensure_ascii=False, indent=2) if args.json else format_markdown(data)
    sys.stdout.buffer.write((output + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
