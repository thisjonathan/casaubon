"""Discover the checked-in examples relative to the repository, never the caller."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"
AGDA = ROOT / "agda"


@dataclass(frozen=True)
class Document:
    title: str
    url: str
    claims: dict[str, str]
    case: str


@dataclass(frozen=True)
class Case:
    folder: Path
    question: str
    books: tuple[str, ...]

    @property
    def path(self):
        return self.folder / "dialogue.txt"

    @property
    def name(self):
        return self.folder.name

    @property
    def number(self):
        return self.name.split("-", 1)[0]


def _unique(rows):
    result = {}
    for key, value in rows:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def _document(key, record, folder):
    if not re.fullmatch("[A-Za-z0-9]+", key) or key in {"seven", "none"}:
        raise ValueError(f"invalid document key {key!r}")
    if set(record) != {"title", "url", "passages"}:
        raise ValueError(f"{key} needs exactly title, url and passages")
    url = urlsplit(record["url"])
    if url.scheme != "https" or not url.hostname:
        raise ValueError(f"{key} needs an HTTPS source URL")
    claims = {}
    for anchor, statements in record["passages"].items():
        if not anchor.strip() or not isinstance(statements, list) or not statements:
            raise ValueError(f"invalid passage for {key}")
        for statement in statements:
            if not isinstance(statement, str) or statement in claims:
                raise ValueError(f"invalid or repeated literal {statement!r} for {key}")
            claims[statement] = anchor
    if not claims or not record["title"].strip():
        raise ValueError(f"empty source {key}")
    return Document(record["title"], record["url"], claims, folder.name)


def discover(directory=SOURCES):
    cases, books = {}, {}
    for folder in sorted(directory.iterdir()):
        if not folder.is_dir() or folder.name.startswith((".", "_")):
            continue
        path = folder / "case.json"
        try:
            if not re.fullmatch(r"[0-9]{2}-[a-z0-9]+(?:-[a-z0-9]+)*", folder.name):
                raise ValueError("case name must look like 01-nicaea")
            data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique)
            if set(data) != {"question", "documents"} or not data["question"].strip():
                raise ValueError("expected question and documents")
            case = Case(folder, data["question"], tuple(data["documents"]))
            if case.number in cases:
                raise ValueError(f"duplicate case number {case.number}")
            if not case.path.is_file():
                raise ValueError("missing dialogue.txt")
            cases[case.number] = case
            for code, record in data["documents"].items():
                if code in books:
                    raise ValueError(f"duplicate document {code} from {books[code].case}")
                books[code] = _document(code, record, folder)
        except (AttributeError, KeyError, TypeError, ValueError, OSError) as err:
            raise ValueError(f"{path} — {err}") from err
    if not cases:
        raise ValueError(f"No source cases in {directory}")
    return cases, books


CASES, DOCS = discover()


def get_case(key):
    for case in CASES.values():
        if key in (case.number, str(int(case.number)), case.name, case.name[3:]):
            return case
    raise ValueError(f"No such case {key!r}. Run python3 -m casaubon list.")
