# Greek and Latin concordance

John 15:26 and the [creed attributed to Constantinople I](../../sources/catalog.json#L79-L94)
both speak of the Spirit proceeding from the Father. Why does a
search for the Greek verb find only John?

The answer depends on how much of the verb we ask the concordance to match. A
search for the whole word `εκπορευεται` finds one occurrence. The reference
`john-spirit-grc[41:52]` locates it in the [Greek excerpt from
John](../../sources/catalog.json#L354-L365), where it appears as *ἐκπορεύεται*
(“proceeds”). The search ignores accents but keeps word endings, so it misses
the participle *ἐκπορευόμενον* in the creed.

A search for the shorter string `εκπορευ` returns both catalog
entries. Since this search also covers glosses and editorial readings,
we need to look at the Greek in each entry to see where the letters
occur. Here they begin both forms of the verb.

With the two excerpts before us, we can ask how much of the wording
they share. Collation pairs matching words in order. It lines up
*τοῦ πατρὸς* (“of the Father”) but leaves the two forms of the verb
unpaired. Insisting on the same ending would hide a parallel here.
In Gregory of Nazianzus even the same verb with the same ending
can lead us far from John.

## Why does Gregory use the verb twice?

The local First1KGreek collection yields three matches for
`εκπορευεται`. In the first, [Oration 28, §28](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L3097-L3100),
Gregory asks from whose womb ice comes forth.
The other two matches occur a few words apart in a single passage
about the Spirit. Does Gregory quote John twice?

In the [local Westcott and Hort text of John](../../sources/_texts/john-wh.txt#L681),
“from the Father” occurs twice, first in the promise to send the
Spirit and then in the clause describing how the Spirit proceeds
(*εκπορευεται*). In [Oration 31, §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744),
Gregory quotes only the second clause, naming the Holy Spirit where
John speaks of the Spirit of truth. A footnote in Mason’s edition
identifies the verse as John 15:26.

Gregory repeats the verb to draw a conclusion of his own.
Since the Spirit proceeds “from there” (from the Father), Gregory
says, the Spirit is no creature.

The concordance counts both occurrences in Mason’s reading text.
It skips his apparatus, the notes on variant readings where we learn
that the witness he labels *f* omits the second verb.

Does Gregory’s conclusion settle whether the Spirit proceeds **from
the Father alone**? The [procession study](../studies/13-procession.md#what-does-gregory-take-from-john-1526)
examines that inference.

We can ask the same question of John and the creed separately.
What matters now is which words the editors took as grounds for
a premise. The Greek John excerpt supplies no premise. Case 13 credits
[John1526](../../sources/13-procession/case.json#L4-L12) with
`proceeds(spirit,father)` on the strength of the Nova Vulgata’s Latin
*qui a Patre procedit*. The [381 mapping](../../sources/03-constantinople/case.json#L15-L18)
draws the same claim from the Greek participle our first search missed.

The creed names the Son alongside the Father in the next clause,
about worship. To read “from the Father” as “from the Father alone”
would add `soleorigin(spirit,father)`. For each fragment
separately that question is **OPEN** because neither the claim nor
its denial follows under the present rules.

## What gets counted

These searches run offline from the repository root.

```sh
python3.12 -B -m casaubon catalog --word εκπορευεται
python3.12 -B -m casaubon catalog εκπορευ
python3.12 -B -m casaubon.library --edition wh --search εκπορευεται
python3.12 -B -m casaubon.patristics --concordance εκπορευεται --limit 3 --width 60
```

* **Catalog.** `--word` and `--frequencies` count only the `excerpt` fields
  of the [Greek and Latin transcriptions](../../sources/catalog.json).
  A positional query like `εκπορευ` looks for a substring in excerpts,
  IDs, works, editions, locators, English glosses, and editorial readings.
  A gloss alone can yield a match. Each search uses one mode.
* **John.** The `wh` search looks for the string in every verse of the
  [Greek Gospel file](../../sources/_texts/README.md) from Robinson’s
  Westcott and Hort text. It skips the Clementine Latin. The accented
  catalog excerpt comes via Bible Hub.
* **First1KGreek.** The concordance searches overlapping substrings in
  the numbered reading sections of all 13 local editions, including
  quotations but omitting headings, notes, and marked deletions.
  Here the three matches fit the limit, with up to 60 code points
  per window. A further hit would trigger a truncation notice.

The [edition guide](../../sources/_texts/first1k/README.md)
identifies the two orations in Arthur James Mason’s 1899 edition,
preserved locally by [Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Ignoring accents for lookup leaves the XML unchanged.

These commands ask about the Father alone in each registered
fragment. Searching the Gospel files or the orations adds no premises.

```sh
python3.12 -B -m casaubon source John1526 'soleorigin(spirit,father)'
python3.12 -B -m casaubon source 381 'soleorigin(spirit,father)'
```

### Word boundaries and references

A word begins with a Unicode letter and continues through letters and
Unicode marks. Spaces, digits, hyphens, apostrophes, and other punctuation
separate words. `--word` accepts one word without punctuation and ignores
surrounding whitespace. The default lookup key uses NFD decomposition,
removes characters with nonzero combining class and folds case, grouping
final and medial sigma. Each occurrence retains its spelling. There is
no stemming or translation.

```sh
python3 -m casaubon catalog --word ΠΡΟ
python3 -m casaubon catalog arius-ages
python3 -m casaubon catalog --word non --language la --case 01 --document 325 --grant '!created(word)' --json
python3 -m casaubon catalog --frequencies --language grc
python3 -m casaubon catalog --frequencies --case procession --json
```

The two matches for `ΠΡΟ` come from a single passage.

```text
προ  2
  arius-ages[7:10] πρὸ
  arius-ages[22:25] πρὸ
```

The stable passage ID `arius-ages` retrieves the excerpt from Arius,
*Letter to Eusebius of Nicomedia*, §3, with its edition, locator, and
commentary. In Python, `excerpt[7:10]` recovers the first spelling.
Offsets count Unicode code points from zero, including combining marks,
and exclude the end. Edits to a transcription can shift them.

The catalog filters by language, document, defining case, and exact
direct signed grant before counting. All selected filters must match.
Unlinked excerpts count by default, so the Greek John excerpt drops
out when we restrict the search to case `procession`.

With `--json`, both word and frequency searches return an array of rows.
Each has the folded `word`, its `count`, and an `occurrences` array of
passage `id`, `start`, `end`, and original `form`. Rows sort by decreasing
count, then by folded word in Unicode code point order. References
follow catalog order and then increasing offset. A default whole-word
query returns at most one row. With `--expand-iota`, a written iota
can also match a subscript and distinct keys keep separate rows.
An empty result prints `No matching words.` or the JSON array `[]`.
