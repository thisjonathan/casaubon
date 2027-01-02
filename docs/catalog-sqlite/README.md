# Query a local catalog snapshot

Cyril asks his readers to confess that the Word of God suffered in
the flesh and was crucified in the flesh. In his letter to Flavian,
Leo speaks of the crucifixion of the Son of God. If we identify the
Son with the Word and take crucifixion to entail suffering, we can
cite both passages for the claim that the Word suffered. Can we cite
both for saying so directly?

The live [catalog](../catalog/README.md) lets us search the current
checkout without regard to accents and read the words around a match.
To answer our question, we can look for suffering among the premises
the editor attributes to each document (its *grants*) and compare
those premises with what follows from them.

To revisit the evidence after the catalog or rules change, we can
save a SQLite snapshot. It preserves the excerpts, their links to
grants, and the rules together. We’ll follow those links from Cyril’s
and Leo’s words to the grants to see where the inference enters.
At Nicaea we’ll work backwards to find out why one grant has links
to two wordings of the same clause while another has no link to either.

To save the snapshot, choose a **new** filename in an existing writable
directory with same-directory hard link support. Run the command from
the repository root with Python 3.10+ and the standard `sqlite3` module.
No server, network, SQLite shell, or installation is needed.

```sh
python3.12 -B -m casaubon.catalog_sqlite catalog.sqlite
```

In Python, use `from casaubon.catalog_sqlite import export` followed by
`export("catalog.sqlite")`. Run only one export per filename. The exporter
validates the [catalog](../../sources/catalog.json) and typed
[registry](../../casaubon/registry.py), enables foreign keys, checks
references, and closes the database before creating the final name.
An existing file or symlink causes an error. Choose another name to refresh.

The export command, the Python function `export`, and the reader
`readonly` all require a path that ends in a filename.
All three reject `catalog.sqlite/` and `catalog.sqlite/.` before creating
or opening a file. Pass the original string to check its spelling, since
a Python `Path` already discards those endings.

## Does Cyril need an inference to affirm suffering?

We can find the two passages by searching for παθόντα (having suffered)
in [Cyril’s twelfth anathema](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
and *crucifixus* (crucified) in Leo. The first query, `PHRASE`, shows
which grants the editor linked to each excerpt and which rules can
use those grants. The two `source` commands ask the same question of
each document separately. Does it support `suffered(word,human)`,
the claim that the Word suffered in his humanity, and on what grounds?

`PHRASE` searches only the transcription in the snapshot for an exact,
case-sensitive substring in the given language. An empty substring
selects every excerpt in that language. The `source` commands read the
current checkout, so use the same revision for export and comparison.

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

Why does παθόντα turn up two rows for `cyril-cross`? The word picks
out the **whole excerpt**, and the editor links it to two grants.
The [Cyril12 reading](../../sources/04-ephesus/case.json) takes “in flesh”
with both participles, referring both the suffering and the crucifixion
to Christ’s humanity.

In the first row, `suffered(word,human)` comes immediately after
`Cyril12`, in the grant field. No rule takes this grant as a premise,
so the three rule fields are SQL `NULL`. Python prints `None` for
each of them. In the second row the grant is `crucified(word,human)`.
Here `suffered(word,human)` comes after the rule name `cross`, in the
conclusion field.

Leo’s one row, `leo-cross`, matches Cyril’s second row in both grant
and rule. In reading *Filius Dei crucifixus dicitur* in
[Leo, Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
the editor identifies the Son with the Word and draws on the following
contrast to understand the crucifixion as an event in Christ’s humanity.
The only direct grant for `Leo28` is `crucified(word,human)`.

Both excerpts give us grounds to apply `cross`. Do we need it in
both cases? `PHRASE` lists each rule that takes a linked grant as a
premise, one row per rule, in passage, link, and rule order. It shows
possible uses without checking other premises or choosing a derivation.

The two `source` commands return `SUPPORTED` on different grounds.
For `Cyril12` the answer cites the twelfth anathema directly.
Only `Leo28` needs `cross`.

Keeping only rows that feed a rule would make Cyril look like Leo.
The loss matters when we compare Cyril with Gregory of Nazianzus.
The excerpt from Gregory’s Letter 101 speaks of Christ’s capacity
to suffer. If we take his wider argument to affirm that Christ did
suffer, the grant we would lose is [what Cyril and Gregory share directly](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations).

How can we tell a grant that no rule uses from an excerpt with no
linked grant at all? In the next two `PHRASE` searches, the difference
lies in the position of the first `None`.

With `("grc", "πρὶν γεννηθῆναι")`, the sole grant of `nicaea-before`
has three `NULL` rule fields, just like Cyril’s first grant. The
excerpt quotes the claim that the Son did not exist before he was
begotten but omits the bishops’ condemnation of that claim in the
[closing anathemas](https://www.fourthcentury.com/urkunde-24/).
The [325 mapping](../../sources/01-nicaea/case.json) records their
denial with the sign `!` in `!priorabsence(word)`.

With `("la", "Deus erat")`, the first `None` appears much earlier,
in place of the document key. At John 1:1, `john-word-la` retains its
local gloss but has no grant link, leaving all six grant and rule
fields `NULL`.

## Compare languages and find gaps

John gives us an excerpt without a linked grant. Can a grant likewise
lack a linked excerpt? At Nicaea we have the clause on the Son in both
Greek and Latin. For the council’s denial that the Word was created,
`!created(word)`, we can use `BILINGUAL` to find the two wordings
linked to that grant. Then `MISSING` shows which grants of the same
council have no links in either language.

Both queries use the council’s document key, `325`. With the same
key, `source` asks whether the document supports the claim that the
Word was created.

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
would count that denial twice.

The `source` command returns `OPPOSED` for `created(word)` because
only the denial follows from the selected fragment under the rules.
A signed denial supplies no constructive proof that the affirmation
is impossible.

`MISSING` lists the document’s direct grants with zero excerpt links in
registry order. It returns `begotten(word,father)` and `god(word)`, both
at Profession §1. Yet the Greek excerpt we just found opens with
γεννηθέντα, “begotten”. Why did the first grant appear in this list?

The editor linked that excerpt only to the denial of creation and
the claim of shared essence. The gap measures explicit [coverage](../coverage/README.md).
It implies neither silence nor an `OPEN` judgment. A question is
`OPEN` when neither sign follows from the selected fragment under
the given rules. Here the editor already lists `begotten(word,father)`
among the council’s premises.

All three queries, `PHRASE`, `BILINGUAL`, and `MISSING`, are
[parameterized SQL strings](../../casaubon/catalog_sqlite.py).
The examples stream all matches in the finite snapshot without truncation.
Unknown document keys give no rows.

## Inspect the relations

How does the snapshot keep the Nicene wording and the grant even
when the link is missing? It stores the excerpt in `passages` and
the premise in `grants`. A separate table, `links`, records which
grants the editor associated with each excerpt.

| Table | Meaning |
| --- | --- |
| `documents` | Text key `document`, title, registry URL and defining `case_folder` |
| `locators` | Registry passage keyed by document and locator |
| `grants` | One direct signed literal per document with its registry locator |
| `passages` | Catalog ID, language, work, edition, URL, excerpt locator, transcription (`excerpt`), local gloss, reading and nullable document |
| `links` | Passage ID and exact document–literal pair, constrained to the passage's own document |
| `literals` | Signed strings used by grants or rules, including rule-only literals |
| `rules`, `premises` | [Ground rules](../../casaubon/corpus.py) with reason, conclusion and ordered input literals |

If we looked only in `links`, we would miss both the Nicene grant
about begetting and the Latin excerpt at John 1:1. To keep unlinked
excerpts such as `john-word-la`, start with `passages` and use a left
join to `links`. To find unlinked grants, `MISSING` starts with `grants`
and selects those with no matching row in `links`.

Excerpt and registry locators can differ. For a repeated grant,
`grants` keeps the first granting locator. The snapshot stores
edition links without consulting them.

To reproduce a result, compare ordered rows. SQLite versions can
produce different file bytes. Use `ORDER BY position` for documents,
grants, passages, and rules. Positions start at one and restart within
each passage for links and within each rule for premises.

The examples open the snapshot with `readonly`, which uses SQLite
read-only mode for an immutable standalone file, enables `query_only`,
and closes the connection at block exit. Keep the file unchanged and
use trusted SQL. These safeguards provide no sandbox for arbitrary SQL.
If SQLite cannot open the path directly, Python builds with SQLite image
support (3.11+) can instead transfer the entire database through memory.
The reader never writes that copy back. Foreign key enforcement is per
connection. Independent clients must enable `PRAGMA foreign_keys = ON`.

The snapshot contains no dialogue assumptions, closure, or certificates.
[Agda](../../agda/README.md) checks emitted contexts separately. It does
not validate a transcription or interpretation.
