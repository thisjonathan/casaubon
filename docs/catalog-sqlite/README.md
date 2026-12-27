# Query a local catalog snapshot

From the repository root, choose a **new** filename in an existing directory.
Use Python 3.10+ with the standard `sqlite3` module. No server, network,
SQLite shell or installation is needed.

```sh
python3.12 -B -m casaubon.catalog_sqlite catalog.sqlite
```

The Python equivalent is `from casaubon.catalog_sqlite import export` followed
by `export("catalog.sqlite")`. Run only one of these exports per filename.

The command, `export` and `readonly` all require a filename as the last
path component. For example, `catalog.sqlite/` and `catalog.sqlite/.`
are rejected before a file is created or opened. A Python `Path` already
discards these endings, so pass the original string to check its spelling.

The exporter validates the [catalog](../../sources/catalog.json) and typed
[registry](../../casaubon/registry.py), enables foreign keys, checks the
references and closes the database before creating the final name. This
requires a writable directory and same-directory hard link support.
An existing file or symlink causes an error. To refresh, choose another name.

## Does Cyril need an inference to affirm suffering?

A search for παθόντα in [Cyril’s twelfth anathema](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
also brings up crucifixion. The catalog links grants to the **whole excerpt**,
which includes both participles. The [Cyril12 reading](../../sources/04-ephesus/case.json)
takes flesh as the human respect in each clause. What would a reader miss
if the search showed only grants that feed a rule?

After export, bind the language and an exact, case-sensitive substring
to `PHRASE`. The query searches the transcription alone. For accent folding
and token windows use the [catalog](../catalog/README.md).

```sh
python3.12 -B - <<'PY'
from casaubon.catalog_sqlite import PHRASE, readonly

with readonly("catalog.sqlite") as db:
    for params in [("grc", "παθόντα"), ("la", "crucifixus")]:
        for row in db.execute(PHRASE, params):
            print(*row, sep="\n")
PY
python3.12 -B -m casaubon source Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon source Leo28 'suffered(word,human)'
```

Each row begins with the passage ID, excerpt, local gloss, editorial reading,
excerpt locator and edition URL. Next come the document key, signed grant
and registry locator, followed by the rule name, conclusion and reason.
The cursor streams all matches in the finite snapshot without truncation,
in passage, link and rule order. An empty substring selects every excerpt
in the chosen language.

The first `cyril-cross` row gives `suffered(word,human)` directly. Its three
rule fields are SQL `NULL` because no rule takes that grant as a premise.
The second gives `crucified(word,human)`, which the rule `cross` can use
to infer suffering. Keeping only the second row would preserve the answer
while obscuring [which grounds Cyril shares with Gregory](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations).

Each rule that takes the grant as a premise gets a row. This records a
possible use without checking the other premises or selecting a derivation.
The distinction matters for [Leo, Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum).
In `leo-cross`, the reading of *Filius Dei crucifixus dicitur* identifies
the Son with the Word and supplies the human respect from the following
contrast. Only crucifixion is granted. Both source commands return
`SUPPORTED`, but Leo28 reaches suffering through `cross` where Cyril12
already grants it.

With `("grc", "πρὶν γεννηθῆναι")`, the sole grant of `nicaea-before`
also has no rule use. The [closing anathemas](https://www.fourthcentury.com/urkunde-24/)
condemn the reported proposition, so the [325 mapping](../../sources/01-nicaea/case.json)
records `!priorabsence(word)`. The excerpt alone omits that framing.
By contrast, `("la", "Deus erat")` finds `john-word-la` at John 1:1
without any grant link. All six grant and rule fields are `NULL`.
The local gloss remains available even where there is no typed premise.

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

All three constants are [parameterized SQL strings](../../casaubon/catalog_sqlite.py).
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
