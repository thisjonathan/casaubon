# Query a local catalog snapshot

From the repository root, choose a **new** filename in an existing directory.
Use Python 3.10+ with the standard `sqlite3` module. No server, network,
SQLite shell or installation is needed.

```sh
python3.12 -B -m casaubon.catalog_sqlite catalog.sqlite
```

The Python equivalent is `from casaubon.catalog_sqlite import export` followed
by `export("catalog.sqlite")`. Run only one of these exports per filename.
The exporter validates the [catalog](../../sources/catalog.json) and typed
[registry](../../casaubon/registry.py), enables foreign keys, checks the
references and closes the database before creating the final name. This
requires a writable directory and same-directory hard link support.
An existing file or symlink causes an error. To refresh, choose another name.

## From a Latin phrase to a question

Run this after export. Bind values with `?` and a tuple, keeping the query
text fixed. The lookup is an exact, case-sensitive substring of the original
excerpt. For accent folding and token windows use the [catalog](../catalog/README.md).

```sh
python3.12 -B - <<'PY'
from casaubon.catalog_sqlite import readonly

with readonly("catalog.sqlite") as db:
    for row in db.execute("""
        SELECT p.id, p.excerpt, p.gloss, p.reading, p.locator, p.url,
               g.document, g.literal, g.locator, r.rule, r.conclusion, r.reason
        FROM passages p JOIN links l ON p.id = l.passage
        JOIN grants g ON g.document = l.document AND g.literal = l.literal
        JOIN premises m ON m.literal = g.literal
        JOIN rules r ON r.rule = m.rule
        WHERE p.language = ? AND instr(p.excerpt, ?) > 0
        ORDER BY p.position, l.position, r.position
    """, ("la", "crucifixus")):
        print(*row, sep="\n")
PY
python3.12 -B -m casaubon source Leo28 'suffered(word,human)'
```

Look for `leo-cross`, [Leo, Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum).
The transcription includes *Filius Dei crucifixus dicitur*. The local
reading identifies the Son with the Word and supplies the human respect
from the following contrast. The [Leo28 mapping](../../sources/04-ephesus/case.json)
grants `crucified(word,human)`. The join finds a possible rule use.
The source command checks the premises and returns `SUPPORTED` through
`cross`. Treating suffering as a direct grant here would hide that step.
Compare `Cyril12`, which grants suffering directly in the same case.

## Compare languages and find gaps

```sh
python3.12 -B - <<'PY'
from casaubon.catalog_sqlite import BILINGUAL, MISSING, readonly

with readonly("catalog.sqlite") as db:
    for greek, latin, locator in db.execute(BILINGUAL, ("325", "!created(word)")):
        print(locator, greek, latin, sep="\n")
    for grant, locator in db.execute(MISSING, ("325",)):
        print(grant, locator)
PY
python3.12 -B -m casaubon source 325 'created(word)'
```

* `BILINGUAL` pairs every Greek excerpt with every Latin excerpt linked to
  the same document and exact signed grant, in catalog order. Here one pair
  contains [οὐ ποιηθέντα](https://www.fourthcentury.com/urkunde-24/) and
  [non factum](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
  in the clause on the Son (`nicaea-son` and `nicaea-latin`). The
  [325 mapping](../../sources/01-nicaea/case.json) reads making as creation.
  The Latin rendering shares one denial at Profession §1 with the Greek.
  Counting two independent premises would double-count this mapping.
  Asking about creation yields `OPPOSED`. A signed denial supplies no
  constructive proof that an affirmation is impossible.
* `MISSING` finds direct grants with zero excerpt links for the given key,
  in registry order. Expect `begotten(word,father)` and `god(word)`, both
  at Profession §1. Even though the Greek excerpt begins with γεννηθέντα,
  the catalog links only two other grants there. A gap measures explicit
  [coverage](../coverage/README.md). It establishes neither silence nor an
  `OPEN` judgment. OPEN concerns a particular fragment and rule set.

Both constants are [parameterized SQL strings](../../casaubon/catalog_sqlite.py).
Unknown keys give no rows. The examples stream all matches in the finite
snapshot without truncation. The source commands read the current checkout,
so use the same revision for export and comparison.

## Inspect the relations

| Table | Meaning |
| --- | --- |
| `documents` | Text key `document`, title, registry URL and defining `case_folder` |
| `locators` | Registry passage keyed by document and locator |
| `grants` | One direct signed literal per document with its registry locator |
| `passages` | Catalog ID, language, work, edition, URL, excerpt locator, transcription (`excerpt`), local gloss, reading and nullable document |
| `links` | Passage ID and exact document–literal pair, constrained to the passage's own document |
| `literals` | Signed strings used by grants or rules, including rule-only literals |
| `rules`, `premises` | [Ground rules](../../casaubon/corpus.py) with reason, conclusion and ordered input literals |

Use `ORDER BY position` for documents, grants, passages and rules. Positions
start at one and restart within each passage for links and within each rule
for premises. Keep passages such as `john-word-la` with a left join to
links. Excerpt locators and registry locators can differ. The snapshot
preserves edition links as data and never consults them.

`readonly` closes the connection at block exit. It uses SQLite read-only
mode for an immutable standalone file and enables `query_only`. Keep the
file unchanged and use trusted SQL. This is no sandbox for arbitrary SQL.
If SQLite cannot open the path directly, Python builds with SQLite image
support (3.11+) can instead transfer the entire database through memory.
The reader never writes that copy back. Foreign key enforcement is per
connection. Independent clients must enable `PRAGMA foreign_keys = ON`.

Reproducibility here means ordered rows. SQLite versions can produce
different file bytes. The snapshot contains no dialogue assumptions,
closure or certificates. [Agda](../../agda/README.md) checks emitted
contexts separately. It does not validate a transcription or interpretation.
