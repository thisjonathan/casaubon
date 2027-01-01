# Query a local catalog snapshot

Cyril asks his readers to confess that the Word of God suffered in
the flesh and was crucified in the flesh. Leo speaks of the crucifixion.
If crucifixion entails suffering, we can cite both passages in support
of the claim that the Word suffered. Can we cite both for saying so
directly?

The live [catalog](../catalog/README.md) lets us search the current
checkout without regard to accents, read the words around a match,
and compare what the editor takes as premises (*grants*) with what
follows from them. If we want to return to the same evidence after
the catalog or rules change, we can save a SQLite snapshot. It preserves
the excerpts, the links to grants, and the rules together.

We first follow those links from Cyril’s and Leo’s words to the grants
to see where the inference enters. At Nicaea we follow them back from
the grants to the words. Two wordings of the same clause lead back
to one grant, yet another grant from that clause has no link to either
wording.

Choose a **new** filename in an existing writable directory with
same-directory hard link support. Run from the repository root with
Python 3.10+ and the standard `sqlite3` module. No server, network,
SQLite shell, or installation is needed.

```sh
python3.12 -B -m casaubon.catalog_sqlite catalog.sqlite
```

In Python, use `from casaubon.catalog_sqlite import export` followed by
`export("catalog.sqlite")`. Run only one export per filename. The exporter
validates the [catalog](../../sources/catalog.json) and typed
[registry](../../casaubon/registry.py), enables foreign keys, checks
references, and closes the database before creating the final name.
An existing file or symlink causes an error. Choose another name to refresh.

Paths for the command, `export`, and `readonly` must end in a filename.
All three reject `catalog.sqlite/` and `catalog.sqlite/.` before creating
or opening a file. Pass the original string to check its spelling, since
a Python `Path` already discards those endings.

## Does Cyril need an inference to affirm suffering?

We search for παθόντα (having suffered) in [Cyril’s twelfth anathema](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
and for *crucifixus* (crucified) in Leo. Although we use different words
to find the passages, we put the same question to each document separately
with `source`. Does it support `suffered(word,human)`, the claim that the
Word suffered in his humanity?

`PHRASE` searches only the transcription in the snapshot for an exact,
case-sensitive substring in the given language. An empty substring
selects every excerpt in that language. The `source` commands below
read the current checkout. Use the same revision for export and comparison.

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

The Python loop prints one field per line. Each row starts with the
passage ID, excerpt, local gloss, editorial reading, excerpt locator,
and edition URL. The next three fields identify the document key,
signed grant, and registry locator. The last three give the rule name,
conclusion, and reason. The position of `suffered(word,human)` tells us
which role it plays in each row.

The first `cyril-cross` row gives `suffered(word,human)` immediately
after `Cyril12`, in the grant field. No rule takes this grant as a
premise, so the three rule fields are SQL `NULL`. Python prints
`None` for each of them.

The passage ID repeats because the search matches παθόντα but the
grants belong to the **whole excerpt**. The [Cyril12 reading](../../sources/04-ephesus/case.json)
takes “in flesh” with both participles, referring each event to Christ’s
humanity. The second row gives `crucified(word,human)` as the grant.
This time `suffered(word,human)` comes after `cross`, as the conclusion
of a rule.

Leo’s one row, `leo-cross`, matches Cyril’s second row in both grant
and rule. In reading *Filius Dei crucifixus dicitur* in
[Leo, Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
the editor identifies the Son with the Word and draws on the following
contrast to understand the crucifixion as an event in Christ’s humanity.
The only direct grant for `Leo28` is `crucified(word,human)`.

`PHRASE` gives a row for each rule taking a linked grant as a premise,
in passage, link, and rule order. It shows possible uses without checking
other premises or choosing a derivation. The two `source` commands show
how each document supports the claim. Both return `SUPPORTED`. For
`Cyril12` the answer cites the twelfth anathema directly. Only `Leo28`
needs `cross`.

Keeping only rows that feed a rule would make Cyril look like Leo.
If we take Gregory’s wider argument to affirm that Christ suffered,
the grant we would lose is [what Cyril and Gregory share directly](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations).

The position of the first `None` also helps us tell whether a passage
has a linked grant at all. With `("grc", "πρὶν γεννηθῆναι")`, the sole
grant of `nicaea-before` has three `NULL` rule fields, just like Cyril’s
first grant. Here the sign of the grant matters. The [closing anathemas](https://www.fourthcentury.com/urkunde-24/)
condemn the proposition they quote, so the [325 mapping](../../sources/01-nicaea/case.json)
records a denial, `!priorabsence(word)`. The excerpt omits that framing.

With `("la", "Deus erat")`, the first `None` appears in place of the document key.
At John 1:1, `john-word-la` retains its local gloss but has no grant
link, leaving all six grant and rule fields `NULL`.

## Compare languages and find gaps

John gives us an excerpt without a linked grant. Can a grant likewise
lack a linked excerpt? At Nicaea we have the clause on the Son in both
Greek and Latin. We can start with the denial that the Word was created,
find the two wordings linked to it, and then ask which grants of the
same council have no links in either language.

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

Use `ORDER BY position` for documents, grants, passages, and rules. Positions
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
assumptions, closure, or certificates. [Agda](../../agda/README.md) checks emitted
contexts separately. It does not validate a transcription or interpretation.
