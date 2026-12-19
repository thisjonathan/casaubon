# Greek and Latin concordance

From the repository root, look up a whole word or list words by frequency
in the [local transcriptions](../../sources/catalog.json).

```sh
python3 -m casaubon catalog --word ΠΡΟ
python3 -m casaubon catalog --word non --language la --case 01 --document 325 --grant '!created(word)' --json
python3 -m casaubon catalog --frequencies --language grc
python3 -m casaubon catalog --frequencies --case procession --json
```

The first query finds two occurrences in the same passage.

```text
προ  2
  arius-ages[7:10] πρὸ
  arius-ages[22:25] πρὸ
```

Look up `arius-ages` by its stable passage ID in the catalog, or run
`python3 -m casaubon catalog arius-ages` to read the excerpt with its
edition, locator and local commentary. Both references point into the
excerpt for Arius, Letter to Eusebius of Nicomedia, §3. In Python,
`excerpt[7:10]` recovers the first spelling. Positions count Unicode
code points from zero, including combining marks, and exclude the end.
Editing a transcription can move these positions.

## What gets counted

* Both modes scan only `excerpt`. The ordinary positional query remains
  a substring search across text and metadata, including English glosses.
  Choose one mode per invocation.
* A word starts with a Unicode letter and continues through letters and
  Unicode marks. Spaces, digits, hyphens, apostrophes and other punctuation
  separate words. Supply one word to `--word`, without punctuation.
  Surrounding whitespace is ignored.
* The lookup key uses the catalog's existing NFD decomposition, removal of
  characters with nonzero combining class and case folding. This groups
  final and medial sigma. Each occurrence keeps its exact spelling.
  There is no stemming or translation.
* Language, document, defining case and exact direct grant filters apply
  together before counting. Unlinked excerpts participate by default.
  A count records occurrences, including repetitions and quoted material.
  It cannot establish a speaker's assent or a deduction.

Both modes return the same JSON array format with `--json`. Each row has
the folded `word`, its `count` and an `occurrences` array of passage `id`,
`start`, `end` and original `form`. Rows sort by decreasing count, then by
folded word in Unicode code point order. References follow catalog order
and then increasing offset. A whole-word query returns at most one row.
An empty result prints `No matching words.` or the JSON array `[]`.
