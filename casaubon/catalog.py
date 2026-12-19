"""Short transcriptions and editorial readings linked to the case registry."""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import asdict, dataclass, fields
from urllib.parse import urlsplit

from .registry import DOCS, SOURCES, _unique, get_case
from .terms import require_canonical


@dataclass(frozen=True)
class Passage:
    id: str
    language: str
    work: str
    edition: str
    url: str
    locator: str
    excerpt: str
    gloss: str
    reading: str
    document: str | None
    grants: tuple[str, ...]

    @property
    def case(self):
        return DOCS[self.document].case if self.document else None


def _passage(row):
    names = {f.name for f in fields(Passage)}
    if not isinstance(row, dict) or row.keys() != names:
        raise ValueError("expected exactly " + ", ".join(sorted(names)))
    for name in sorted(names - {"document", "grants"}):
        value = row[name]
        if not isinstance(value, str) or not value.strip() or not value.isprintable():
            raise ValueError(f"invalid {name}")
    if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", row["id"]):
        raise ValueError("invalid passage id")
    if row["language"] not in ("grc", "la"):
        raise ValueError("expected grc or la")
    if not unicodedata.is_normalized("NFC", row["excerpt"]):
        raise ValueError("expected NFC excerpt")
    url = urlsplit(row["url"])
    if (
        url.scheme != "https"
        or not url.hostname
        or url.username is not None
        or url.port == 0
        or any(c.isspace() or c == "\\" for c in row["url"])
    ):
        raise ValueError("expected a public HTTPS edition URL")
    key, grants = row["document"], row["grants"]
    if not isinstance(grants, list) or not all(isinstance(g, str) for g in grants):
        raise ValueError("expected a list of grants")
    if len(grants) != len(set(grants)):
        raise ValueError("repeated grant")
    if key is None:
        if grants:
            raise ValueError("an unlinked excerpt cannot supply grants")
    elif not isinstance(key, str) or key not in DOCS:
        raise ValueError(f"unknown document {key!r}")
    else:
        for claim in grants:
            require_canonical(claim)
            if claim not in DOCS[key].claims:
                raise ValueError(f"{claim} is not a direct grant of {key}")
    return Passage(**{**row, "grants": tuple(grants)})


def load(path=SOURCES / "catalog.json"):
    """Validate all links even if the caller will display only a subset."""
    try:
        rows = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique)
        if not isinstance(rows, list) or not rows:
            raise ValueError("expected a nonempty passage list")
        result = {}
        for index, row in enumerate(rows, 1):
            try:
                passage = _passage(row)
                if passage.id in result:
                    raise ValueError(f"duplicate passage {passage.id}")
                result[passage.id] = passage
            except ValueError as error:
                raise ValueError(f"entry {index} — {error}") from error
        return tuple(result.values())
    except ValueError as error:
        raise ValueError(f"{path} — {error}") from error


def fold(text):
    """Remove accents for lookup only. Case folding also unifies final sigma."""
    decomposed = unicodedata.normalize("NFD", text)
    return "".join(c for c in decomposed if not unicodedata.combining(c)).casefold()


def search(passages, query="", *, language=None, document=None, case=None, grant=None):
    folder = get_case(case).name if case is not None else None
    if document is not None and document not in DOCS:
        raise ValueError(f"unknown document {document!r}")
    if grant is not None:
        require_canonical(grant)
    needle = fold(query.strip())
    for p in passages:
        if language is not None and p.language != language:
            continue
        if document is not None and p.document != document:
            continue
        if folder is not None and p.case != folder:
            continue
        if grant is not None and grant not in p.grants:
            continue
        if not needle or any(
            needle in fold(s)
            for s in (p.id, p.work, p.edition, p.locator, p.excerpt, p.gloss, p.reading)
        ):
            yield p


def _word_spans(text):
    """Scan the original string so normalization cannot shift a reference."""
    start = None
    for i, char in enumerate(text):
        if char.isalpha():
            if start is None:
                start = i
        elif start is not None and not unicodedata.category(char).startswith("M"):
            yield start, i
            start = None
    if start is not None:
        yield start, len(text)


def concordance(passages, word=None):
    """Group excerpt occurrences by folded spelling, in passage and offset order."""
    needle = None
    if word is not None:
        word = word.strip()
        if list(_word_spans(word)) != [(0, len(word))]:
            raise ValueError("--word expects a single word without punctuation")
        needle = fold(word)

    groups = {}
    for passage in passages:
        for start, end in _word_spans(passage.excerpt):
            form = passage.excerpt[start:end]
            key = fold(form)
            if needle is None or key == needle:
                groups.setdefault(key, []).append(
                    {"id": passage.id, "start": start, "end": end, "form": form}
                )
    return [
        {"word": key, "count": len(groups[key]), "occurrences": groups[key]}
        for key in sorted(groups, key=lambda k: (-len(groups[k]), k))
    ]


def configure(parser):
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("query", nargs="?", help="accent-insensitive substring")
    mode.add_argument("--word", help="find a whole word in excerpts only")
    mode.add_argument("--frequencies", action="store_true", help="index excerpt words by frequency")
    parser.add_argument("--language", choices=("grc", "la"))
    parser.add_argument("--document", metavar="KEY")
    parser.add_argument("--case", help="case number or slug")
    parser.add_argument("--grant", help="exact direct signed formula")
    parser.add_argument("--json", action="store_true", help="emit structured results")


def format_passage(p):
    lines = [
        f"[{p.id} · {p.language}] {p.work} — {p.locator}",
        f"  {p.excerpt}",
        f"  Gloss · {p.gloss}",
        f"  Reading · {p.reading}",
        f"  {p.edition} · {p.url}",
    ]
    if p.document:
        lines.append(f"  [{p.document}] sources/{p.case}/case.json")
        for claim in p.grants:
            lines.append(f"    {claim}  ←  {DOCS[p.document].claims[claim]}")
    else:
        lines.append("  Catalog only · no document grants")
    return "\n".join(lines)


def show(args):
    matches = list(
        search(
            load(),
            args.query or "",
            language=args.language,
            document=args.document,
            case=args.case,
            grant=args.grant,
        )
    )
    if args.word is not None or args.frequencies:
        rows = concordance(matches, args.word)
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        elif not rows:
            print("No matching words.")
        else:
            for row in rows:
                print(f"{row['word']}  {row['count']}")
                for hit in row["occurrences"]:
                    print(f"  {hit['id']}[{hit['start']}:{hit['end']}] {hit['form']}")
        return
    if args.json:
        print(
            json.dumps(
                [dict(asdict(p), case=p.case) for p in matches], ensure_ascii=False, indent=2
            )
        )
        return
    if not matches:
        print("No matching excerpts.")
    for p in matches:
        print(format_passage(p), end="\n\n")
