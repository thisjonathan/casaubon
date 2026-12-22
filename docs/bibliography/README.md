# Trace an edition citation to a signed grant

Run either command at the repository root with Python 3.10 or newer.
Both read local files and write UTF-8 to standard output.

```sh
python3.12 -B -m casaubon.bibliography
python3.12 -B -m casaubon.bibliography --json
```

The Markdown view lists edition citations first. Search for an excerpt
ID there, then find it in the registry index to see the linked document
and grants. URLs appear as code spans in CommonMark. No external edition
or document was consulted.

## Follow one denial

```sh
python3.12 -B -m casaubon catalog ομοουσιον
python3.12 -B -m casaubon catalog --document 325 --grant '!created(word)'
python3.12 -B -m casaubon source 325 'created(word)'
```

The first search finds `nicaea-son`. The second shows the transcriptions,
glosses and editorial readings for two [catalog records](../../sources/catalog.json).

| Excerpt | Edition key | Edition locator | Phrase |
| --- | --- | --- | --- |
| `nicaea-son` | `ed-ed1eca3fd10a7d73a81a` | [Profession, clause on the Son](https://www.fourthcentury.com/urkunde-24/) | οὐ ποιηθέντα |
| `nicaea-latin` | `ed-ab891b76661f975d61e5` | [Latin profession, clause on the Son](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm) | non factum |

The [document URL for 325](https://www.papalencyclicals.net/councils/ecum01.htm)
is separate from both edition URLs. Its [local mapping](../../sources/01-nicaea/case.json)
places the direct denial `!created(word)` at **Profession §1**. The third
command returns **OPPOSED** for `created(word)`.

The editorial reading takes making as creation. The Latin rendering
shares the Greek clause’s premise. Counting the translation as another
vote would duplicate that premise. A reader who distinguishes making
from creation may question the link. Removing an excerpt link alone
leaves the registered denial in place.

## Use the structured index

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

`build` returns the same structure as decoding `--json`. Pass validated
catalog passages and their registry. Duplicate excerpt IDs, missing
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
need no extra escaping. Use `--json` for exact strings.

The export reads both inputs into memory without truncation. It preserves
supplied labels without deriving authors, dates or publishers. Neither
format verifies a translation or fills in missing evidence. A gap says
nothing about a writer’s position. A signed denial differs from a
constructive proof that a derivation is impossible. The index performs
no inference. **OPEN** in a dialogue concerns the selected fragment.
[Agda](../../agda/README.md) checks verdicts in emitted contexts only.
