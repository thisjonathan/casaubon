"""Discover the checked-in examples relative to the repository, never the caller."""
from __future__ import annotations

import json
import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from ipaddress import IPv4Address, IPv6Address
from pathlib import Path
from types import MappingProxyType
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"
AGDA = ROOT / "agda"

# Check canonical spelling only. The corpus imports this module before the
# dialogue validator can check predicate domains and term sorts.
_NAME = r"[a-z][a-z0-9]*"
_LITERAL = re.compile(rf"!?{_NAME}(?:\({_NAME}(?:,{_NAME})*\))?")


@dataclass(frozen=True)
class Occurrence:
    """One use of a signed claim. Its role and its force are separate decisions."""
    literal: str
    locator: str
    role: str = "unspecified"
    grant: bool = True
    speaker: str | None = None
    grammar: str | None = None


@dataclass(frozen=True)
class Document:
    title: str
    url: str
    claims: dict[str, str]
    case: str
    _records: tuple[Occurrence, ...] = ()

    @property
    def occurrences(self):
        """In passage order. Legacy documents have one grant per literal."""
        return self._records or tuple(Occurrence(p, loc) for p, loc in self.claims.items())

    def grant_locations(self):
        """Each literal and passage pair once, even if two speakers use it there."""
        return dict.fromkeys((o.literal, o.locator) for o in self.occurrences if o.grant).keys()

    def passage_grants(self):
        result = {}
        for item in self.occurrences:
            row = result.setdefault(item.locator, set())
            if item.grant:
                row.add(item.literal)
        return {loc: frozenset(row) for loc, row in result.items()}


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


def _selectors(case):
    return case.number, str(int(case.number)), case.name, case.name[3:]


def _unique(rows, path=""):
    result = {}
    for key, value in rows:
        if key in result:
            location = f" in {path}" if path else ""
            raise ValueError(f"duplicate JSON key {key!r}{location}")
        result[key] = value
    return result


def _case_value(value, path="$"):
    # The decoder visits children first. Keep object pairs distinct from
    # arrays until we can check them with the full path from the root.
    if isinstance(value, tuple):
        record = _unique(value, path)
        for key, child in record.items():
            record[key] = _case_value(child, f"{path}[{key!r}]")
        return record
    if isinstance(value, list):
        return [_case_value(child, f"{path}[{i}]") for i, child in enumerate(value)]
    return value


def _require_text(value, location):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{location} must be a nonblank string")
    # JSON escapes can introduce lone surrogates even in a UTF-8 file.
    try:
        value.encode("utf-8")
    except UnicodeEncodeError as err:
        raise ValueError(f"{location} contains an unpaired surrogate, invalid in UTF-8") from err


def _source_host(host):
    if host.startswith("[") and host.endswith("]"):
        IPv6Address(host[1:-1])
        return True
    if len(host) > 253:
        return False
    labels = host.lower().split(".")
    # Browsers try IPv4 even for abbreviated, octal and hex spellings.
    if re.fullmatch(r"[0-9]+|0x[0-9a-f]*", labels[-1]):
        return str(IPv4Address(host)) == host
    for label in labels:
        if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label):
            return False
        if label.startswith("xn--"):
            # Limit A-labels to a small repertoire. The stdlib IDNA codec
            # alone can round-trip characters that browsers discard.
            decoded = label.encode("ascii").decode("idna")
            if decoded.startswith("-") or decoded.endswith("-"):
                return False
            if not re.fullmatch(r"[a-z0-9à-öø-ÿ-]+", decoded):
                return False
    return True


def _https(value):
    if any(c.isspace() or ord(c) < 32 or 127 <= ord(c) <= 159 for c in value):
        return False
    try:
        url = urlsplit(value)
        # Inspect the original authority before hostname lowercasing or IDNA.
        if url.scheme != "https":
            return False
        match = re.fullmatch(r"(\[[0-9A-Fa-f:.]+\]|[A-Za-z0-9.-]+)(?::([0-9]{1,5}))?", url.netloc)
        if not match:
            return False
        host, port = match.groups()
        return (port is None or 1 <= int(port) <= 65535) and _source_host(host)
    except ValueError:
        return False


def _occurrence(value, anchor, location, index):
    fields = {}
    if isinstance(value, dict):
        required = {"literal", "role", "grant"}
        if not required <= value.keys() or value.keys() - required - {"speaker", "grammar"}:
            raise ValueError(f"{location} needs literal, role and grant at index {index}")
        fields = {k: v for k, v in value.items() if k != "literal"}
        if fields["role"] not in ("asserted", "presupposed", "quoted", "conceded", "argued"):
            raise ValueError(f"{location} has invalid role at index {index}")
        if type(fields["grant"]) is not bool:
            raise ValueError(f"{location} needs a boolean grant at index {index}")
        for name in ("speaker", "grammar"):
            if name in fields:
                _require_text(fields[name], f"{location} {name} at index {index}")
        value = value["literal"]
    if not isinstance(value, str) or not _LITERAL.fullmatch(value):
        raise ValueError(f"{location} has invalid literal {value!r} at index {index}")
    return Occurrence(value, anchor, **fields)


def _document(key, record, folder):
    if not re.fullmatch("[A-Za-z0-9]+", key) or key in {"seven", "none"}:
        raise ValueError(f"invalid document key {key!r}")
    if not isinstance(record, dict) or set(record) != {"title", "url", "passages"}:
        raise ValueError(f"{key} needs exactly title, url and passages")
    _require_text(record["title"], f"{key} title")
    _require_text(record["url"], f"{key} url")
    if not _https(record["url"]):
        raise ValueError(f"{key} field 'url' needs an HTTPS source URL")
    passages = record["passages"]
    if not isinstance(passages, dict) or not passages:
        raise ValueError(f"{key} needs a nonempty passages object")
    claims = {}
    occurrences = {}
    annotated = False
    for anchor, statements in passages.items():
        location = f"{key} passage {anchor!r}"
        _require_text(anchor, location)
        if not isinstance(statements, list) or not statements:
            raise ValueError(f"invalid {location}, expected a nonempty list")
        for index, statement in enumerate(statements):
            item = _occurrence(statement, anchor, location, index)
            if item in occurrences:
                raise ValueError(f"{location} repeats literal {item.literal!r} at index {index}")
            occurrences[item] = None
            annotated |= isinstance(statement, dict) or item.literal in claims
            if item.grant:
                # A single-proof reader uses the first granting locator.
                claims.setdefault(item.literal, anchor)
    return Document(record["title"], record["url"], claims, folder.name,
                    tuple(occurrences) if annotated else ())


def discover(directory=SOURCES):
    cases, books = {}, {}
    selectors = {}
    for folder in sorted(directory.iterdir()):
        if folder.name.startswith((".", "_")) or not folder.is_dir():
            continue
        path = folder / "case.json"
        try:
            if not re.fullmatch(r"[0-9]{2}-[a-z0-9]+(?:-[a-z0-9]+)*", folder.name):
                raise ValueError("case name must look like 01-nicaea")
            pairs = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=tuple)
            data = _case_value(pairs)
            if not isinstance(data, dict) or set(data) != {"question", "documents"}:
                raise ValueError("expected an object with exactly question and documents")
            _require_text(data["question"], "question")
            if not isinstance(data["documents"], dict):
                raise ValueError("expected a documents object")
            case = Case(folder, data["question"], tuple(data["documents"]))
            if case.number in cases:
                raise ValueError(f"duplicate case number {case.number} from {cases[case.number].name}")
            for alias in _selectors(case):
                if alias == "all":
                    raise ValueError("reserved case selector 'all'")
                owner = selectors.setdefault(alias, case.name)
                if owner != case.name:
                    raise ValueError(f"duplicate case selector {alias!r} from {owner}")
            if not case.path.is_file():
                raise ValueError("missing dialogue.txt")
            cases[case.number] = case
            for code, record in data["documents"].items():
                if code in books:
                    raise ValueError(f"duplicate document {code} from {books[code].case}")
                document = _document(code, record, folder)
                # The bibliography escapes these in memory, but the Markdown
                # index requires printable source URLs without backslashes.
                if "\\" in document.url:
                    raise ValueError(f"{code} field 'url' must not contain backslashes")
                if not document.url.isprintable():
                    raise ValueError(f"{code} field 'url' must be printable")
                books[code] = document
        except (ValueError, OSError, RecursionError) as err:
            raise ValueError(f"{path} — {err}") from err
    if not cases:
        raise ValueError(f"No source cases in {directory}")
    return cases, books


CASES, DOCS = discover()


@dataclass(frozen=True, slots=True)
class DocumentReference:
    """One selector occurrence in a transcript. Shared selections have no speaker."""
    case: str
    line: int
    speaker: str | None
    selector: str


def document_references(
    cases: Iterable[Case] | None = None,
) -> Mapping[str, tuple[DocumentReference, ...]]:
    """Index explicit selections against DOCS in case, line and token order."""
    # Discovery must finish before the dialogue engine imports the registry.
    from .dialogue import documents, run

    refs: dict[str, list[DocumentReference]] = {key: [] for key in DOCS}
    for case in CASES.values() if cases is None else cases:
        label = f"{case.name}/dialogue.txt"
        try:
            lines = case.path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError as err:
            raise ValueError(f"{label} — {err}") from err
        run(lines, label, quiet=True)
        # Replay validates whole moves. Its session state loses repeated
        # selections and the spelling of aliases, so revisit the same lines.
        for number, line in enumerate(lines, 1):
            command = line.partition("#")[0].strip()
            words = command.split()
            if command.startswith("use "):
                speaker, selectors = None, words[1:]
            elif words[1:2] == ["uses"]:
                speaker, selectors = words[0], words[2:]
            else:
                continue
            for selector in selectors:
                ref = DocumentReference(case.name, number, speaker, selector)
                for key in documents(selector):
                    refs[key].append(ref)
    return MappingProxyType({key: tuple(rows) for key, rows in refs.items()})


def get_case(key: str, *, cases: Mapping[str, Case] | None = None) -> Case:
    """Resolve a selector in the loaded collection or a supplied mapping."""
    owner = None
    for case in (CASES if cases is None else cases).values():
        if key not in _selectors(case):
            continue
        if cases is None:
            return case
        if owner is not None and owner is not case:
            raise ValueError(f"Ambiguous case selector {key!r}: {owner.name} and {case.name}")
        owner = case
    if owner is None:
        hint = " Run python3 -m casaubon list." if cases is None else ""
        raise ValueError(f"No such case {key!r}.{hint}")
    return owner
