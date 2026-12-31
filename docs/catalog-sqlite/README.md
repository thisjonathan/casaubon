# Query a local catalog snapshot

Cyril and Leo both give us grounds for saying that the Word of God
suffered in the flesh. Can we cite both authors for saying so directly?

Use the live [catalog](../catalog/README.md) to search the current
checkout without regard to accents or to see the words around a match.
Save a SQLite snapshot to trace links both ways on a fixed copy, from
Cyril’s words to the claims the editor accepts as premises (*grants*)
and from Nicaea’s grants back to the words.

Choose a **new** filename in an existing writable directory with
same-directory hard link support. Run from the repository root with
Python 3.10+ and the standard `sqlite3` module. No server, network,
SQLite shell or installation is needed.

```sh
python3.12 -B -m casaubon.catalog_sqlite catalog.sqlite
```

In Python, use `from casaubon.catalog_sqlite import export` followed by
`export("catalog.sqlite")`. Run only one export per filename. The exporter
validates the [catalog](../../sources/catalog.json) and typed
[registry](../../casaubon/registry.py), enables foreign keys, checks
references and closes the database before creating the final name.
An existing file or symlink causes an error. Choose another name to refresh.

Paths for the command, `export` and `readonly` must end in a filename.
All three reject `catalog.sqlite/` and `catalog.sqlite/.` before creating
or opening a file. Pass the original string to check its spelling, since
a Python `Path` already discards those endings.

## Does Cyril need an inference to affirm suffering?

Compare παθόντα (having suffered) in [Cyril’s twelfth anathema](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
with Leo’s *crucifixus* (crucified). `PHRASE` searches only the
transcription for an exact, case-sensitive substring in the given
language. An empty substring selects every excerpt in that language.
The `source` commands question each document separately in the current
checkout. Use the same revision for export and comparison.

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

Each row begins with the passage ID, excerpt, local gloss, editorial
reading, excerpt locator and edition URL. Next come the document key,
signed grant and registry locator, then the rule name, conclusion and
reason. Each rule taking the grant as a premise gets a row, in passage,
link and rule order. This records a possible use without checking other
premises or choosing a derivation.

The search for παθόντα also finds crucifixion because grants belong to
the **whole excerpt**. The [Cyril12 reading](../../sources/04-ephesus/case.json)
takes “in flesh” with both participles, referring each event to Christ’s
humanity.

The first `cyril-cross` row gives `suffered(word,human)` directly. Its three
rule fields are SQL `NULL` because no rule takes that grant as a premise.
The second gives `crucified(word,human)`, which the rule `cross` can use
to infer suffering.

In `leo-cross`, the reading of *Filius Dei crucifixus dicitur* in
[Leo, Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
identifies the Son with the Word and supplies the human respect from
the following contrast. Only crucifixion is granted. Both commands
return `SUPPORTED`, but only `Leo28` needs `cross`.

Keeping only rows that feed a rule would make Cyril look like Leo.
If we take Gregory’s wider argument to affirm that Christ suffered,
the grant we would lose is [what Cyril and Gregory share directly](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations).

With `("grc", "πρὶν γεννηθῆναι")`, the sole grant of `nicaea-before`
also has three `NULL` rule fields. The [closing anathemas](https://www.fourthcentury.com/urkunde-24/)
condemn the proposition they quote, so the [325 mapping](../../sources/01-nicaea/case.json)
records a denial, `!priorabsence(word)`. The excerpt omits that framing.
With `("la", "Deus erat")`, the blanks begin earlier. At John 1:1,
`john-word-la` retains its local gloss but has no grant link, leaving
all six grant and rule fields `NULL`.

## Compare languages and find gaps

John gives us an excerpt without a linked grant. Reading in the other
direction at Nicaea reveals grants without linked excerpts, even where
we have the clause on the Son in both Greek and Latin.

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

`BILINGUAL` pairs every Greek excerpt with every Latin excerpt linked
to the same document and exact signed grant, in catalog order. The one
pair here joins [οὐ ποιηθέντα](https://www.fourthcentury.com/urkunde-24/)
in `nicaea-son` to [non factum](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
in `nicaea-latin`. The [325 mapping](../../sources/01-nicaea/case.json)
reads making as creation. Both wordings point to one denial at
Profession §1, so counting the Latin rendering as an independent premise
would count that denial twice. Asking whether the Word was created
yields `OPPOSED`. A signed denial supplies no constructive proof that
an affirmation is impossible.

`MISSING` lists the document’s direct grants with zero excerpt links in
registry order. It returns `begotten(word,father)` and `god(word)`, both
at Profession §1. The first result looks odd given the opening word of
the Greek excerpt, γεννηθέντα, “begotten”. But the editor linked that
excerpt only to the denial of creation and the claim of shared essence.
The gap measures explicit [coverage](../coverage/README.md). It implies
neither silence nor an `OPEN` judgment, which requires that neither
sign follow from the selected fragment under the given rules.

All three constants are [parameterized SQL strings](../../casaubon/catalog_sqlite.py).
The examples stream all matches in the finite snapshot without truncation.
Unknown document keys give no rows.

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

To keep unlinked excerpts such as `john-word-la`, start with `passages`
and use a left join to `links`. Excerpt and registry locators can differ.
For a repeated grant, `grants` keeps the first granting locator.

Use `ORDER BY position` for documents, grants, passages and rules. Positions
start at one and restart within each passage for links and within each rule
for premises. The snapshot stores edition links without consulting them.

`readonly` closes the connection at block exit. It uses SQLite read-only
mode for an immutable standalone file and enables `query_only`. Keep the
file unchanged and use trusted SQL. This is no sandbox for arbitrary SQL.
If SQLite cannot open the path directly, Python builds with SQLite image
support (3.11+) can instead transfer the entire database through memory.
The reader never writes that copy back. Foreign key enforcement is per
connection. Independent clients must enable `PRAGMA foreign_keys = ON`.

Compare ordered rows when reproducing a result, since SQLite versions
can produce different file bytes. The snapshot contains no dialogue
assumptions, closure or certificates. [Agda](../../agda/README.md) checks emitted
contexts separately. It does not validate a transcription or interpretation.
