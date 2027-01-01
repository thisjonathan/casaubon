<a id="trace-an-edition-citation-to-a-signed-grant"></a>

# Which edition does a citation actually identify?

At John 15:26 the **Clementine Vulgate** in Casaubon reads *Spiritum
veritatis, qui a Patre procedit*. Even the comma agrees with the
catalog excerpt. Why would citing the Clementine here mislead a reader
trying to check the catalog’s Latin?

The catalog entry `john-spirit` tells us where to check those words.
It names the *Gospel according to John* as the **work** and the
**Nova Vulgata** as the **edition** it cites for the Latin. The locator
“15:26, relative clause” and the quoted words together identify the
**passage**. We can cite the Clementine for the wording we find there.
To verify the catalog’s transcription, we would still need to compare
it with the Nova Vulgata at that locator.

The table pairs each catalog excerpt with the local text of the
verse in the same language. In Latin we found matching words under
different edition names. Can we count on finding an exact match
when the edition names agree?

| Catalog excerpt | Edition as cited | Bibliography key | Local text at John 15:26 |
| --- | --- | --- | --- |
| [`john-spirit-grc`](../../sources/catalog.json#L354-L366) | [Westcott and Hort 1881 row, via Bible Hub](https://biblehub.com/texts/john/15-26.htm) | `ed-111757e56c58ad80e734` | [Robinson, Westcott and Hort](../../sources/_texts/john-wh.txt#L681) |
| [`john-spirit`](../../sources/catalog.json#L206-L220) | [Vatican · Nova Vulgata, Latin translation](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html) | `ed-5753427d58ba2aa213c8` | [Clementine Vulgate, eBible.org latVUC](../../sources/_texts/john-clementine.txt#L681) |

Both Greek records name Westcott and Hort (1881). The catalog gives
*ἐκπορεύεται* in the row it attributes to Bible Hub, while the local
text reads *εκπορευεται*. Ignoring accents lets us find the clause,
but the edition label alone cannot tell us how the digital copy was
made. For that we need the [local transcription history](../../sources/_texts/README.md).
It traces the file to Maurice A. Robinson’s digital text, maintained
by Ulrik Sandborg-Petersen. The importer converted Latin keyboard
characters to Greek and joined wrapped lines without adding accents.

**A bibliography key identifies the catalog’s citation.** The index
keeps the edition label as supplied, including the year 1881 in this
example. It has no separate fields for author, date, or publisher.

## Which clause supplies the premise?

The Latin locator “15:26, relative clause” leaves us a choice when
we turn to the Clementine for context. Two relative clauses contain
*a Patre*. In *quem ego mittam vobis a Patre* the speaker describes
sending the Spirit. The catalog quotes the second clause, *qui a
Patre procedit*, and glosses the excerpt as
“The Spirit of truth, who proceeds from the Father.”

Of the two catalog entries above, only `john-spirit` links to
[document `John1526`](../../sources/13-procession/case.json#L4-L12).
The fuller locator there reads “John 15:26, relative clause on the
Spirit of truth”. From *a Patre procedit* the editor takes one
starting premise, or *grant*, `proceeds(spirit,father)`.
The earlier verb supplies no second premise about procession.
The Greek entry has an editorial reading but no registered document,
and neither local volume adds a grant.

Reading “from the Father” as “from the Father alone” would make the
Father the *sole* source. The editor takes the clause to name a source
without excluding another. Under the registered rules neither
`soleorigin(spirit,father)` nor its denial follows from this fragment,
so the question remains **OPEN**. The [study of procession](../studies/13-procession.md)
asks what further evidence would settle the Son’s role.

## Follow one denial

At Nicaea the [catalog](../../sources/catalog.json) links both the Greek
profession and its Latin rendering to the council’s claims. Does
*non factum* give us a second reason to deny that the Word was created?

| Excerpt | Edition key | Edition locator | Phrase |
| --- | --- | --- | --- |
| `nicaea-son` | `ed-ed1eca3fd10a7d73a81a` | [Profession, clause on the Son](https://www.fourthcentury.com/urkunde-24/) | οὐ ποιηθέντα |
| `nicaea-latin` | `ed-ab891b76661f975d61e5` | [Latin profession, clause on the Son](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm) | non factum |

Both excerpts lead to **Profession §1** in the [mapping of Nicaea](../../sources/01-nicaea/case.json#L4-L13).
Its [document URL for `325`](https://www.papalencyclicals.net/councils/ecum01.htm)
differs from both edition URLs. The Latin translates the same clause,
so counting it twice would duplicate the premise. The editor identifies
the Son with the Word and reads “not made” as a denial of creation.
That one grant, `!created(word)`, makes the answer to `created(word)`
**OPPOSED**.

A reader who distinguishes making from creation has reason to reconsider
the grant itself. Removing an excerpt link alone leaves it in place.

The `!` marks a signed denial. A constructive proof that no derivation
of the affirmative exists requires a separate argument.
[Agda](../../agda/README.md) checks verdicts in emitted contexts only.

## Use the structured index

Run the examples offline from the repository root with Python 3.10 or
newer. The [bibliography](../../casaubon/bibliography.py) reads the full
catalog and registry and writes UTF-8 to standard output. Markdown lists
citations first, then indexes excerpt IDs by document and grant. URLs
appear as CommonMark code spans. No external edition or document was
consulted.

```sh
python3.12 -B -m casaubon.bibliography
python3.12 -B -m casaubon.bibliography --json
```

On validation failure both commands exit with status 2 and leave
standard output empty. After the usage message, one printable line on
standard error gives the details. For a catalog grant with a line feed
between `a` and `b`, it shows `a\nb` alongside the catalog path and
entry number. A literal backslash followed by `n` gives `a\\nb`.
These escapes keep the whole term visible even in a one-line log.

**John 15:26.** The first command finds both catalog entries and
shows the transcription and gloss for each. The second shows the
surrounding verse in each local volume. For the last command we
need the document key `John1526` listed under `john-spirit` in the
bibliography. The Greek entry says **Catalog only**, so it gives
us no document to query.

```sh
python3.12 -B -m casaubon catalog john-spirit
python3.12 -B -m casaubon.library 15:26
python3.12 -B -m casaubon source John1526 'soleorigin(spirit,father)'
```

The last command returns **OPEN** because we asked whether the Spirit
proceeds from the Father *alone*. The registered Latin fragment names
the Father as a source without settling that further question.

**Nicaea.** The Greek search finds `nicaea-son`. Filtering by the
denial brings its Latin counterpart into view. The last command
asks about the positive claim.

```sh
python3.12 -B -m casaubon catalog ομοουσιον
python3.12 -B -m casaubon catalog --document 325 --grant '!created(word)'
python3.12 -B -m casaubon source 325 'created(word)'
```

**Python.** The registry entry for the denial leads back to both IDs.

```python
from casaubon import bibliography, catalog, registry

data = bibliography.build(registry.DOCS, catalog.load())
assert data["schema"] == "casaubon.bibliography.v1"
doc = next(d for d in data["documents"] if d["key"] == "325")
row = next(g for g in doc["grants"] if g["grant"] == "!created(word)")
assert row["excerpt_ids"] == ["nicaea-latin", "nicaea-son"]
print(row["locator"], doc["mapping"])
print(bibliography.format_markdown(data))
```

`build` takes validated catalog passages and their registry and returns
the structure obtained by decoding `--json`. Duplicate excerpt IDs,
missing documents, and stale grant links raise `ValueError`. Paths
follow the repository layout. `format_markdown` takes the result of `build`.

* `editions` groups citations by work, language, edition label, and
  edition URL, matching exactly and sorting in that order. The Nova
  Vulgata records `john-word-la` and `john-spirit` share a URL but
  have different labels, so counting groups cannot tell us how many
  historical editions existed. The key is `ed-` plus the first 20
  lowercase hex digits of SHA-256 over the UTF-8 JSON array of those
  four strings with `ensure_ascii=False` and `separators=(",", ":")`.
  Changing those strings changes the key. Adding a locator or reordering
  records leaves it stable. A collision within one export raises an error.
* Each edition lists `excerpts` by ID, with catalog locator, editorial
  reading, document key, and direct grants in catalog order. The reading
  for `cyril-birth` records limited access to the indexed passage.
  A null document means catalog only, as for `john-spirit-grc`. A key
  with an empty grant list links a document without selecting a grant.
* `documents` lists every registry key in lexical order with title,
  document URL, mapping path, and sorted `excerpt_ids`. Each signed grant
  has its own registry locator and sorted `excerpt_ids`. Grants sort by
  locator then formula. Empty ID lists mark gaps at each level. For
  example, `681` has grants without catalog excerpts. Documents sharing
  a URL, such as `431` and `Cyril12`, retain separate keys.

## Limits

A gap describes only the supplied inputs, which may be a subset.
It tells us nothing about a writer’s position. The index reads both
inputs into memory without truncation, draws no inferences, and cannot
verify a translation.

Markdown starts grant rows with a fixed label so locators such as
`+ Profession §1`, `- Profession §1`, and `1. Introduction` stay literal.
Leading spaces use nonbreaking space references. Browsers normally
collapse runs of ASCII spaces in catalog and registry locators. To
preserve spacing between words, Markdown keeps the first space and
writes each additional one as `&#160;`. Thus `A B` stays `A B`, while
two spaces give `A &#160;B`.

In rendered Markdown, a single backslash introduces a nonprintable
character escape and each literal backslash appears twice. For example,
a tab before `- Section` displays as `\t- Section`. A literal backslash
and the letter t before the same suffix display as `\\t- Section`.
In a URL, a zero-width space (U+200B) displays as `\u200b` and the literal
sequence displays as `\\u200b`. In the Markdown source, ordinary text
doubles each displayed backslash again for CommonMark. URL code spans
need no extra escaping. `--json` preserves the exact strings.
