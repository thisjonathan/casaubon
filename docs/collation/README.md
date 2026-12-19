# Collate Greek and Latin passages offline

From the repository root, find passage IDs in the [catalog](../../sources/catalog.json).
Give two or more distinct IDs in reading order. Matching IDs is exact and
case sensitive. Unknown or repeated IDs stop the report.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon.collation arius-before nicaea-before
python3.12 -B -m casaubon.collation nicaea-son nicaea-latin
python3.12 -B -m casaubon.collation john-spirit quicumque-spirit augustine-principle --json
```

The collation CLI writes both text and JSON to stdout as UTF-8, even when
Python inherits an ASCII output encoding. Read redirected output as UTF-8.

```sh
PYTHONIOENCODING=ascii python3.12 -B -m casaubon.collation arius-before nicaea-before --json
```

Each passage gives its transcription, local English gloss, editorial reading,
edition and locator. The URLs identify editions. This report reads only
checked-in records. No external edition was consulted for these examples.

## From wording to a question

In [Arius §4, opening clause](https://www.fourthcentury.com/urkunde-1/)
and [325, closing anathemas, second reported proposition](https://www.fourthcentury.com/urkunde-24/),
the alignment pairs `πρὶν`, `οὐκ` and `ἦν`. Both occurrences of `ἢ` stay
on the Arius side. Reading the short Nicene quotation as an assertion
would give the two passages the same sign. The [case 01 mapping](../../sources/01-nicaea/case.json)
uses the surrounding condemnation omitted from the excerpt. Compare the
two answers to the same typed question.

```sh
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

Expect SUPPORTED from the close of the letter in Church History I.4 and
OPPOSED from Closing anathemas §2. The two links share no signed grant.
A leading `!` records a denial. Constructively excluding a derivation is a
separate obligation. OPEN concerns only the selected fragment and rules.

The [Greek profession](https://www.fourthcentury.com/urkunde-24/) and
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
on the Son both link to `!created(word)` and `sameessence(word,father)`
under **325, Profession §1**. The local mapping takes making as creation.
Each formula belongs to one document here. Counting the rendering as
independent support would double-count it. Different languages appear as
whole excerpts only. There is no word pairing or translation across them.

## Read the rows

The Python API returns the same structure as `--json`.

```python
from casaubon.collation import collate

report = collate(["john-spirit", "quicumque-spirit"])
assert list(report["shared"]) == ["proceeds(spirit,father)"]
pair, = report["alignments"]
assert [a for a, b in pair["rows"] if a and b] == ["a", "Patre"]
for i, passage in enumerate(report["passages"]):
    assert "".join(row[i] or "" for row in pair["rows"]) == passage["excerpt"]
```

* `passages` retains the selected entries, case folders and direct grant
  locators. `shared` groups exact signed formulas linked by at least two
  selected IDs, ordered by formula, then by document in selection order.
  Each document has its own locator and IDs. Unlinked excerpts can still
  participate in word comparisons.
* `alignments` contains each same-language pair once in selection order.
  Each row holds left and right strings. Two strings mark matched words.
  A null marks a gap. Unmatched words and runs of separators appear on
  their own side. The text display hides whitespace-only rows. Punctuation
  never scores, even when identical on both sides.
* Words follow the [concordance](../concordance/README.md). Matching ignores
  case, accents and final sigma while preserving each original spelling.
  One longest common subsequence is shown. Equal current words pair first.
  On a tie between skips, the left word goes first. Reversing the selection
  can change which repetition matches. No stemming or semantic equivalence
  is assumed.
* For lengths m and n in words the table needs (m + 1) × (n + 1) cells.
  Above 100,000 cells for any pair the entire report fails explicitly.
  Selection errors and this limit raise `ValueError` in Python and exit
  with status 2 on the command line.

In [case 13](../../sources/13-procession/README.md), John1526 and Quicumque
link directly to procession from the Father. Augustine5 supplies a joint
origin from which a rule derives that relation. Adding Augustine's passage
leaves the direct group unchanged. Collation neither pools premises nor
runs inference. The [Agda checks](../../agda/README.md) cover judgments
in emitted contexts and leave these alignments and readings unchecked.
