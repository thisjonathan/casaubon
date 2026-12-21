# Greek and Latin concordance

**Would a search for the verb in John 15:26 find every passage about
procession?** The [Greek catalog excerpt](../../sources/catalog.json#L354-L365)
has *ἐκπορεύεται*. A whole-word search for `εκπορευεται` finds it once,
even without the accents. Yet the [creed attributed to Constantinople I](../../sources/catalog.json#L79-L94)
also speaks of procession from the Father. Its participle *ἐκπορευόμενον*
has a different ending. Searching for the shorter string `εκπορευ`
brings both excerpts into view.

The difference matters if we want to ask whether the Spirit proceeds
**from the Father alone**. The Greek John excerpt carries no formal
premises. Case 13 takes `proceeds(spirit,father)` for
[John1526](../../sources/13-procession/case.json#L4-L12) from the Latin
*qui a Patre procedit* in the Nova Vulgata. The [381 mapping](../../sources/03-constantinople/case.json#L15-L18)
grants that same relation on the strength of the Greek participle
that our search missed. The creed names the Son in the next clause,
about worship. To take the Father’s mention in the procession clause
as exhaustive would add `soleorigin(spirit,father)`.
That question remains **OPEN** for each fragment separately, since
neither the claim nor its denial follows under the present rules.

## Why does Gregory use the verb twice?

The [local Westcott and Hort text of John](../../sources/_texts/john-wh.txt#L681)
has the unaccented spelling *εκπορευεται*. Reading the whole verse
shows that the Father figures both in the promise of sending and in
the description of the Spirit’s procession. Gregory of Nazianzus
takes up the latter clause in [Oration 31, §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744).
He then repeats the verb as he argues from the Spirit’s origin against
classifying the Spirit as a creature.

The two matches thus belong to different stages of the argument.
Even the repetition depends on the witness. Mason’s apparatus records
that *f* omits the second verb, while the reading text retains it.
A search of the reading text alone misses that qualification.
The only other match in the local First1KGreek collection, in
[Oration 28, §28](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L3097-L3100),
concerns ice. Counting all three as testimony about the Spirit would
give a false impression of the evidence.

The [procession study](../studies/13-procession.md#what-does-gregory-take-from-john-1526)
tests whether Gregory’s conclusion would settle the question of
exclusivity. The [edition guide](../../sources/_texts/first1k/README.md)
identifies the two orations in Arthur James Mason’s 1899 edition,
preserved locally by [Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The search term drops the accents. The XML is unchanged.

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
  The positional query searches substrings in those excerpts and in
  IDs, works, editions, locators, English glosses and editorial readings.
  A match in a gloss can therefore return a passage without the word.
  Each invocation uses one mode.
* **John.** The `wh` search examines substrings in every verse of the
  [Greek Gospel file](../../sources/_texts/README.md) from Robinson’s
  Westcott and Hort text. The accented catalog excerpt comes via Bible
  Hub. The search leaves the Clementine Latin file aside.
* **First1KGreek.** The concordance searches overlapping substrings in
  the numbered reading sections of all 13 local editions, including
  quotations but omitting headings, notes and marked deletions.
  Here the three matches fit the limit, with up to 60 code points
  per window. A further hit would trigger a truncation notice.

The following commands ask the same question of each registered
document. Reading the Gospel files or the orations adds no premises.

```sh
python3.12 -B -m casaubon source John1526 'soleorigin(spirit,father)'
python3.12 -B -m casaubon source 381 'soleorigin(spirit,father)'
```

### Word boundaries and references

A word begins with a Unicode letter and continues through letters and
Unicode marks. Spaces, digits, hyphens, apostrophes and other punctuation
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

The first query finds two occurrences in one passage.

```text
προ  2
  arius-ages[7:10] πρὸ
  arius-ages[22:25] πρὸ
```

The stable passage ID `arius-ages` retrieves the excerpt from Arius,
*Letter to Eusebius of Nicomedia*, §3, with its edition, locator and
commentary. In Python, `excerpt[7:10]` recovers the first spelling.
Offsets count Unicode code points from zero, including combining marks,
and exclude the end. Edits to a transcription can shift them.

Language, document, defining case and exact direct signed grant filters
apply together before counting. Unlinked excerpts participate by default.
Filtering by case `procession` therefore drops the unlinked Greek John
excerpt even though it concerns the very question of that case.

With `--json`, both word and frequency searches return an array of rows.
Each has the folded `word`, its `count` and an `occurrences` array of
passage `id`, `start`, `end` and original `form`. Rows sort by decreasing
count, then by folded word in Unicode code point order. References
follow catalog order and then increasing offset. A default whole-word
query returns at most one row. With `--expand-iota`, a written iota
can also match a subscript and distinct keys keep separate rows.
An empty result prints `No matching words.` or the JSON array `[]`.
