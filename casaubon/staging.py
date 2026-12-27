"""Preview a separate JSON batch of catalog additions without writing files."""
import argparse
from collections import defaultdict
from dataclasses import fields
from decimal import Decimal
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit

from . import catalog
from .registry import DOCS, _https
from .terms import SortError, require_canonical


_FIELDS = frozenset(f.name for f in fields(catalog.Passage))


class _Object(tuple):
    """Preserve repeated JSON members and distinguish objects from arrays."""


def _parse_integer(token):
    try:
        return int(token)
    except ValueError:
        # JSON already checked the syntax. Keep over-limit integers numeric
        # so field validation can reject them without losing the batch.
        return Decimal(token)


def _reject_constant(token):
    raise ValueError(f"invalid JSON constant {token}")


def _duplicates(value, error, path=""):
    if isinstance(value, _Object):
        seen = set()
        for name, child in value:
            field = f"{path}.{name}" if path else name
            if name in seen:
                error(field, "duplicate JSON key")
            seen.add(name)
            _duplicates(child, error, field)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            _duplicates(child, error, f"{path}[{index}]")


def _url(value, error):
    if _https(value) and "\\" not in value:
        return

    # Explain specific failures before falling back to the catalog diagnostic.
    messages = []
    if any(c.isspace() or c == "\\" for c in value):
        messages.append("remove whitespace and backslashes")
    try:
        url = urlsplit(value)
    except ValueError as exc:
        messages.append(str(exc))
        # urlsplit can reject the address before returning the authority.
        # Recover only a port explicitly delimited by a bracketed host.
        url = None
        match = re.match(r"https://([^/?#]*)", value, re.IGNORECASE)
        authority = match.group(1).rpartition("@")[2] if match else ""
        port = re.fullmatch(r"\[[^\[\]]*\]:(.*)", authority)
        raw_port = port.group(1) if port else None
    else:
        host = url.hostname
        if url.scheme != "https" or not host:
            messages.append("expected an HTTPS edition URL with a host")
        # Keep IPv6 brackets and the port spelling that url.port discards.
        authority = url.netloc.rpartition("@")[2]
        raw_host, raw_port = re.match(r"(\[[^]]*\]|[^:]*)(?::(.*))?", authority).groups()
        if host:
            if "_" in host:
                messages.append("edition host contains forbidden character '_'")
            elif any(c in host for c in "<>^|"):
                messages.append("edition host contains a forbidden character")
            elif not _https("https://" + raw_host):
                messages.append("invalid edition hostname")
        if url.username is not None:
            messages.append("remove user information")
    if raw_port is not None and not re.fullmatch(r"[0-9]{1,5}", raw_port):
        messages.append("port must contain 1 to 5 ASCII digits")
    elif url is not None:
        try:
            if url.port == 0:
                messages.append("port must be positive")
        except ValueError as exc:
            messages.append(str(exc))
    for message in messages or ["expected a public HTTPS edition URL"]:
        error("url", message)


def _grants(values, documents, error):
    if not isinstance(values, list):
        error("grants", "expected a list of grants")
        return
    if values and None in documents:
        error("grants", "an unlinked excerpt cannot supply grants")
    seen = set()
    for index, claim in enumerate(values):
        field = f"grants[{index}]"
        if not isinstance(claim, str):
            error(field, "expected a signed formula string")
            continue
        typed = True
        try:
            require_canonical(claim)
        except SortError as exc:
            error(field, str(exc))
            # A spelling repair can still leave a duplicate or an inference.
            if exc.code == "noncanonical":
                claim = exc.expected
            else:
                typed = False
        if claim in seen:
            error(field, "repeated grant")
        seen.add(claim)
        if not typed:
            continue
        for key in documents:
            if key is not None and claim not in DOCS[key].claims:
                error(field, f"{claim} is not a direct grant of {key}")


def _record(number, row, existing, owners):
    errors = []
    result = dict(record=number, id=None, errors=errors)

    def error(field, message):
        errors.append(dict(field=field, message=message))

    _duplicates(row, error)
    if not isinstance(row, _Object):
        error("$", "expected a passage object")
        return result

    for name in sorted(_FIELDS.difference(name for name, _ in row)):
        error(name, "missing field")
    ids = [value for name, value in row if name == "id"]
    if len(ids) == 1 and isinstance(ids[0], str):
        result["id"] = ids[0]
    documents = {}
    for name, value in row:
        if name == "document":
            if value is None or isinstance(value, str) and value in DOCS:
                documents[value] = None
            else:
                error(name, f"unknown document {value!r}")
        elif name not in _FIELDS:
            error(name, "unexpected field")
        elif name != "grants":
            # Check independent constraints even when the text fails printability.
            if not isinstance(value, str) or not value.strip() or not value.isprintable():
                error(name, f"invalid {name}")
            if not isinstance(value, str):
                continue
            if name == "id":
                if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", value):
                    error(name, "invalid passage id")
                if value in existing:
                    error(name, f"{value!r} already in catalog")
                owners[value][number] = errors
            elif name == "language" and value not in ("grc", "la"):
                error(name, "expected grc or la")
            elif name == "excerpt" and not unicodedata.is_normalized("NFC", value):
                error(name, "expected NFC excerpt")
            elif name == "url":
                _url(value, error)
    for name, value in row:
        if name == "grants":
            _grants(value, documents, error)
    return result


def preview(path):
    """Return a JSON-ready report. File and batch errors raise OSError or ValueError."""
    try:
        rows = json.loads(Path(path).read_text(encoding="utf-8"),
                          object_pairs_hook=_Object, parse_int=_parse_integer,
                          parse_constant=_reject_constant)
        if not isinstance(rows, list) or not rows:
            raise ValueError("expected a nonempty passage list")
        existing = {p.id for p in catalog.load()}
        owners = defaultdict(dict)
        records = [_record(i, row, existing, owners) for i, row in enumerate(rows, 1)]
    except RecursionError as exc:
        raise ValueError("JSON nested too deeply") from exc

    for key, group in owners.items():
        if len(group) > 1:
            numbers = iter(group)
            first, second = next(numbers), next(numbers)
            for number, errors in group.items():
                other = second if number == first else first
                errors.append(dict(field="id", message=f"duplicate ID {key!r} with record {other}"))
    additions = [r["id"] for r in records if not r["errors"]]
    return dict(current=len(existing), projected=len(existing) + len(additions),
                additions=additions, records=records)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 JSON array of proposed passages")
    args = parser.parse_args(argv)
    try:
        report = preview(args.file)
    except (OSError, ValueError) as exc:
        print(json.dumps(dict(error=str(exc))))
        return 2
    print(json.dumps(report, indent=2))
    return int(any(row["errors"] for row in report["records"]))


if __name__ == "__main__":
    raise SystemExit(main())
