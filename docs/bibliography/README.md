<a id="trace-an-edition-citation-to-a-signed-grant"></a>

# Which edition does a citation actually identify?

At John 15:26 the local Latin text reads *Spiritum veritatis, qui a
Patre procedit*. Every letter and even the comma agree with the
catalog excerpt. Yet the catalog cites the **Nova Vulgata**, while
the local volume is the **Clementine Vulgate**. A reader checking
the quotation could confirm every word and still cite the wrong edition.

The Greek presents the converse difficulty. For the same ancient work,
the *Gospel according to John*, the catalog and the local Greek volume
both name the printed edition of Westcott and Hort (1881). Yet the
two digital texts differ in how they present the verb of procession.
The catalog gives *ἐκπορεύεται* in the row it attributes to Bible Hub.
The local file has *εκπορευεται*. It derives from Maurice A. Robinson’s digital text,
maintained by Ulrik Sandborg-Petersen. The [local transcription history](../../sources/_texts/README.md)
explains how the importer converted Latin keyboard characters to Greek
and joined wrapped lines without supplying accents.

| Catalog excerpt | Edition as cited | Bibliography key | Local text at John 15:26 |
| --- | --- | --- | --- |
| [`john-spirit-grc`](../../sources/catalog.json#L354-L366) | [Westcott and Hort 1881 row, via Bible Hub](https://biblehub.com/texts/john/15-26.htm) | `ed-111757e56c58ad80e734` | [Robinson, Westcott and Hort](../../sources/_texts/john-wh.txt#L681) |
| [`john-spirit`](../../sources/catalog.json#L206-L220) | [Vatican · Nova Vulgata, Latin translation](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html) | `ed-5753427d58ba2aa213c8` | [Clementine Vulgate, eBible.org latVUC](../../sources/_texts/john-clementine.txt#L681) |

Ignoring accents lets us find the Greek clause in the local text.
Even an exact match in Latin cannot identify the edition.
**A bibliography key identifies the catalog’s citation.** It groups
the work, language, edition label and URL exactly as supplied. The
year 1881 survives inside a label. The index has no separate fields
for author, date or publisher, and the key tells us nothing about
the history of a local file.

## Which clause supplies the premise?

Only the Latin row leads to [document `John1526`](../../sources/13-procession/case.json#L4-L12).
The editor takes *qui a Patre procedit* to name the Father as a source
of procession and records `proceeds(spirit,father)` directly. The
earlier verb of sending supplies no second premise. The Greek excerpt
has a reading in the catalog but no registered document. Neither local
volume adds a premise.

On an exclusive reading, the Father would be the *sole* source.
The selected fragment leaves `soleorigin(spirit,father)` **OPEN**,
since neither that claim nor its denial follows. The
[study of procession](../studies/13-procession.md) asks what further
evidence would settle the Son’s role. A second citation can also
leave the evidence for a claim unchanged, as it does at Nicaea.

## Follow one denial

Does the Latin *non factum* give us an independent reason to deny
that the Word was created? The [catalog](../../sources/catalog.json)
gives the Greek profession and its Latin rendering separate citations.

| Excerpt | Edition key | Edition locator | Phrase |
| --- | --- | --- | --- |
| `nicaea-son` | `ed-ed1eca3fd10a7d73a81a` | [Profession, clause on the Son](https://www.fourthcentury.com/urkunde-24/) | οὐ ποιηθέντα |
| `nicaea-latin` | `ed-ab891b76661f975d61e5` | [Latin profession, clause on the Son](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm) | non factum |

Both excerpts lead to **Profession §1** in the [mapping of Nicaea](../../sources/01-nicaea/case.json#L4-L13).
Its [document URL for `325`](https://www.papalencyclicals.net/councils/ecum01.htm)
differs from both edition URLs. Reading making as creation, the editor
grants `!created(word)` once, so the answer to `created(word)` is
**OPPOSED**. Counting the translation as another vote would duplicate
the premise. A reader who distinguishes making from creation has
reason to reconsider the grant itself. Removing an excerpt link alone
leaves that denial in place.

The denial is a signed premise. A constructive proof that no derivation
of the affirmative claim exists requires a separate argument.
[Agda](../../agda/README.md) checks verdicts in emitted contexts only.

## Use the structured index

The following examples run offline from the repository root with
Python 3.10 or newer. The [bibliography](../../casaubon/bibliography.py)
reads the catalog and registry in full and writes UTF-8 to standard
output. Its Markdown view lists citations first, then indexes the same
excerpt IDs by document and grant. URLs appear as CommonMark code
spans. No external edition or document was consulted.

```sh
python3.12 -B -m casaubon.bibliography
python3.12 -B -m casaubon.bibliography --json
```

If validation fails, both commands exit with status 2 and leave standard
output empty. After the usage message, the error detail occupies one
printable line on standard error. For example, if a catalog grant contains
a line feed between `a` and `b`, the diagnostic shows `a\nb` alongside the
catalog path and entry number. A literal backslash followed by `n` gives
`a\\nb`. Escaping nonprintable characters and doubling backslashes keeps
the rest of the term visible even in a log that retains only the error line.

**John 15:26.** The index includes the editorial reading. The catalog
adds the transcription and gloss, while the local reader shows the
surrounding verse in each volume. The final query uses only the
registered fragment.

```sh
python3.12 -B -m casaubon catalog john-spirit
python3.12 -B -m casaubon.library 15:26
python3.12 -B -m casaubon source John1526 'soleorigin(spirit,father)'
```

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

`build` returns the same structure as decoding `--json`. Its inputs are
validated catalog passages and their registry. Duplicate excerpt IDs, missing
documents and stale grant links raise `ValueError`. With a subset, gaps
describe only the supplied inputs. Paths identify the repository layout.
`format_markdown` expects the result of `build`.

* Each item in `editions` groups an exact tuple of work, language,
  edition label and edition URL, sorted in that order. Its key is `ed-`
  plus the first 20 lowercase hex digits of SHA-256 over the UTF-8 JSON
  array of those four strings with `ensure_ascii=False` and
  `separators=(",", ":")`. A collision within one export raises an error.
  Changing the tuple changes the key. Adding a locator or reordering
  records leaves it stable. The Nova Vulgata records `john-word-la` and
  `john-spirit` share a URL but use distinct labels. These groups cannot
  establish how many historical editions existed.
* Each edition lists `excerpts` by ID, with catalog locator, editorial
  reading, document key and direct grants in catalog order. The reading
  for `cyril-birth` records limited access to the indexed passage.
  A null document means catalog only, as for `john-spirit-grc`. A key
  with an empty grant list links a document without selecting a grant.
* `documents` lists every registry key in lexical order with title,
  document URL, mapping path and sorted `excerpt_ids`. Each signed grant
  has its own registry locator and sorted `excerpt_ids`. Grants sort by
  locator then formula. Empty ID lists mark gaps at each level. For
  example, `681` has grants without catalog excerpts. Documents sharing
  a URL, such as `431` and `Cyril12`, retain separate keys.

## Limits

The index performs no inference and cannot verify a translation.
An empty list describes a gap in coverage. It tells us nothing about
a writer’s position. Both inputs are read into memory without truncation.

Markdown grant rows begin with a fixed label so locators such as
`+ Profession §1`, `- Profession §1` and `1. Introduction` stay literal
inside the row. Leading spaces use nonbreaking space references.
Within catalog and registry locators, browsers normally collapse a run
of ASCII spaces into one. To keep the spacing visible, Markdown leaves
the first space between words unchanged and writes each additional
space as `&#160;`. For example, `A B` stays `A B`, while a locator with
two spaces between the letters becomes `A &#160;B`. JSON preserves the
original strings.

In rendered Markdown, a single backslash introduces a nonprintable
character escape and each literal backslash appears twice. For example,
a tab before `- Section` displays as `\t- Section`. A literal backslash
and the letter t before the same suffix display as `\\t- Section`.
In a URL, a zero-width space (U+200B) displays as `\u200b` and the literal
sequence displays as `\\u200b`. In the Markdown source, ordinary text
doubles each displayed backslash again for CommonMark. URL code spans
need no extra escaping. `--json` preserves the exact strings.
