"""Export a new SQLite snapshot and query it offline. See docs/catalog-sqlite."""

import argparse
from contextlib import closing, contextmanager
import os
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory


_SCHEMA = """
CREATE TABLE documents (
    document TEXT PRIMARY KEY NOT NULL, position INTEGER NOT NULL UNIQUE,
    title TEXT NOT NULL, url TEXT NOT NULL, case_folder TEXT NOT NULL
);
CREATE TABLE locators (
    document TEXT NOT NULL REFERENCES documents, locator TEXT NOT NULL,
    PRIMARY KEY (document, locator)
);
CREATE TABLE literals (literal TEXT PRIMARY KEY NOT NULL);
CREATE TABLE grants (
    document TEXT NOT NULL, literal TEXT NOT NULL REFERENCES literals,
    locator TEXT NOT NULL, position INTEGER NOT NULL UNIQUE,
    PRIMARY KEY (document, literal),
    FOREIGN KEY (document, locator) REFERENCES locators
);
CREATE TABLE passages (
    id TEXT PRIMARY KEY NOT NULL, position INTEGER NOT NULL UNIQUE,
    language TEXT NOT NULL CHECK (language IN ('grc', 'la')),
    work TEXT NOT NULL, edition TEXT NOT NULL, url TEXT NOT NULL,
    locator TEXT NOT NULL, excerpt TEXT NOT NULL, gloss TEXT NOT NULL,
    reading TEXT NOT NULL, document TEXT REFERENCES documents,
    UNIQUE (id, document)
);
CREATE TABLE links (
    passage TEXT NOT NULL, document TEXT NOT NULL, literal TEXT NOT NULL,
    position INTEGER NOT NULL, PRIMARY KEY (passage, literal),
    UNIQUE (passage, position),
    FOREIGN KEY (passage, document) REFERENCES passages (id, document),
    FOREIGN KEY (document, literal) REFERENCES grants
);
CREATE TABLE rules (
    rule TEXT PRIMARY KEY NOT NULL, position INTEGER NOT NULL UNIQUE,
    conclusion TEXT NOT NULL REFERENCES literals, reason TEXT NOT NULL
);
CREATE TABLE premises (
    rule TEXT NOT NULL REFERENCES rules, position INTEGER NOT NULL,
    literal TEXT NOT NULL REFERENCES literals,
    PRIMARY KEY (rule, position), UNIQUE (rule, literal)
);
"""

# Bind language and a literal substring. Rule uses are optional for each grant.
PHRASE = """
SELECT p.id, p.excerpt, p.gloss, p.reading, p.locator, p.url,
       g.document, g.literal, g.locator, r.rule, r.conclusion, r.reason
FROM passages p
LEFT JOIN links l ON l.passage = p.id
LEFT JOIN grants g ON g.document = l.document AND g.literal = l.literal
LEFT JOIN premises m ON m.literal = g.literal
LEFT JOIN rules r ON r.rule = m.rule
WHERE p.language = ? AND instr(p.excerpt, ?) > 0
ORDER BY p.position, l.position, r.position
"""

# Bind a document key and an exact signed literal. Each pair shares one grant.
BILINGUAL = """
SELECT greek.excerpt, latin.excerpt, g.locator
FROM grants g
JOIN links a USING (document, literal)
JOIN links b USING (document, literal)
JOIN passages greek ON greek.id = a.passage AND greek.language = 'grc'
JOIN passages latin ON latin.id = b.passage AND latin.language = 'la'
WHERE g.document = ? AND g.literal = ?
ORDER BY greek.position, latin.position
"""

# Bind a document key. A grant can lack a link even if its locator has excerpts.
MISSING = """
SELECT g.literal, g.locator FROM grants g
WHERE g.document = ? AND NOT EXISTS (
    SELECT 1 FROM links l WHERE l.document = g.document AND l.literal = g.literal
)
ORDER BY g.position
"""


def _populate(db):
    from . import catalog, dialogue
    from .corpus import DOCS, RULES, RULE_ORDER

    dialogue.validate()
    passages = catalog.load()
    grants = [(key, literal, loc) for key, d in DOCS.items()
              for literal, loc in d.claims.items()]
    literals = set(RULE_ORDER).union(g for _, g, _ in grants)
    db.executescript(_SCHEMA)
    db.executemany("INSERT INTO literals VALUES (?)", ((g,) for g in sorted(literals)))
    db.executemany("INSERT INTO documents VALUES (?,?,?,?,?)", (
        (key, i, d.title, d.url, d.case) for i, (key, d) in enumerate(DOCS.items(), 1)
    ))
    db.executemany("INSERT INTO locators VALUES (?,?)",
                   dict.fromkeys((key, loc) for key, _, loc in grants))
    db.executemany("INSERT INTO grants VALUES (?,?,?,?)", (
        (*row, i) for i, row in enumerate(grants, 1)
    ))
    for i, p in enumerate(passages, 1):
        db.execute("INSERT INTO passages VALUES (?,?,?,?,?,?,?,?,?,?,?)", (
            p.id, i, p.language, p.work, p.edition, p.url, p.locator,
            p.excerpt, p.gloss, p.reading, p.document
        ))
        db.executemany("INSERT INTO links VALUES (?,?,?,?)", (
            (p.id, p.document, g, j) for j, g in enumerate(p.grants, 1)
        ))
    for i, (name, rule) in enumerate(RULES.items(), 1):
        db.execute("INSERT INTO rules VALUES (?,?,?,?)",
                   (name, i, rule.conclusion, rule.reason))
        db.executemany("INSERT INTO premises VALUES (?,?,?)", (
            (name, j, g) for j, g in enumerate(rule.premises, 1)
        ))


@contextmanager
def _database(path, *, reading):
    uri = path.absolute().as_uri() + ("?mode=ro&immutable=1" if reading else "?mode=rwc")
    try:
        connection = sqlite3.connect(uri, uri=True)
    except sqlite3.OperationalError as error:
        # Some sandboxes permit ordinary file I/O but prevent SQLite from
        # resolving parent directories. Python 3.11+ can transfer the same
        # standalone SQLite image without giving SQLite a filesystem path.
        if (not hasattr(sqlite3.Connection, "serialize")
                or error.sqlite_errorcode != sqlite3.SQLITE_CANTOPEN):
            raise
        if reading and not path.is_file():
            raise
        with closing(sqlite3.connect(":memory:")) as db:
            if reading:
                db.deserialize(path.read_bytes())
            yield db
            if not reading:
                with path.open("xb") as output:
                    output.write(db.serialize())
    else:
        with closing(connection) as db:
            yield db


def _snapshot_path(path):
    # Path would discard a trailing separator or final dot component.
    raw = os.fspath(path)
    if os.path.basename(raw) in ("", ".", ".."):
        raise ValueError("snapshot path must end in a filename")
    return Path(raw)


def export(path):
    """Publish a complete snapshot at a new path or raise FileExistsError."""
    target = _snapshot_path(path)
    # SQLite only opens a private database, never a caller's file or journal.
    # A same-filesystem hard link creates the final name exclusively in one step.
    with TemporaryDirectory(dir=target.parent) as folder:
        staged = Path(folder) / "catalog.sqlite"
        with _database(staged, reading=False) as db:
            db.execute("PRAGMA foreign_keys = ON")
            if db.execute("PRAGMA foreign_keys").fetchone() != (1,):
                raise sqlite3.IntegrityError("SQLite foreign keys unavailable")
            with db:
                _populate(db)
                if db.execute("PRAGMA foreign_key_check").fetchone():
                    raise sqlite3.IntegrityError("invalid snapshot references")
        os.link(staged, target)


@contextmanager
def readonly(path):
    """Open a static, standalone snapshot for trusted SELECTs and close on exit."""
    with _database(_snapshot_path(path), reading=True) as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("PRAGMA query_only = ON")
        yield db


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="new SQLite file in an existing directory")
    args = parser.parse_args(argv)
    try:
        export(args.path)
    except FileExistsError:
        parser.error(f"refusing to overwrite {args.path}")
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
