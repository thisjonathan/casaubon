<a id="collate-greek-and-latin-passages-offline"></a>

# When does a shared phrase mask opposite commitments?

Near the close of Arius’s letter to Eusebius of Nicomedia, a clause
about the Son ends with **οὐκ ἦν**, “he was not” in the local gloss.
The same ending occurs in the anathemas of Nicaea. Does the council
agree with Arius that the Son did not exist before he was begotten?
Even a perfect alignment of the two clauses would leave us to decide
**who endorses the words**. On the reading adopted here, Arius
affirms what the council quotes in order to condemn.

## From wording to a question

The collation pairs three words, `πρὶν`, `οὐκ` and `ἦν`. Between
“before” and “he was not” lies a difference that matters for the
comparison. In [Arius §4, opening clause](../../sources/catalog.json#L18),
begetting heads a list that includes creating, appointing and
establishing. Both occurrences of `ἢ` fall on the letter’s side.
The [second reported proposition at Nicaea](../../sources/catalog.json#L65)
mentions only begetting, and even there the forms differ, γεννηθῇ
in the letter and γεννηθῆναι in the creed.

By selecting the first alternative in the letter we can ask both
witnesses about the Son’s absence before generation. In the formula
`priorabsence(word)` the absence is already part of what we ask.
The [case notes](../../sources/01-nicaea/README.md) place us at the
close of the letter in Theodoret’s *Church History* I.4, where Arius
speaks for himself after reporting an opponent’s teaching. That is
why the [mapping](../../sources/01-nicaea/case.json) gives `Arius`
the **affirmative** premise `priorabsence(word)` despite the Greek οὐκ.

If we let the quoted speaker answer for the council, we would give
`325` the same premise. Recognizing a quotation removes that reason
for attributing assent, but a writer can quote without taking sides.
The decisive evidence for the editor’s reading is the
[catalog note](../../sources/catalog.json#L73) identifying the proposition
as the object of a condemnation omitted from the excerpt. The `!` in
`!priorabsence(word)` records that further act of rejection at
*Closing anathemas §2*. The [study of the two voices](../studies/01-nicaea.md#how-much-does-each-frame-supply)
examines what remains if we withhold either attribution.

The [case 01 dialogue](../../sources/01-nicaea/dialogue.txt) makes the
difference visible. Asked separately about prior absence, the reader
of the letter answers `SUPPORTED` and the defender of the creed answers
`OPPOSED`. Pooling their premises gives `BOTH`. Yet a comparison of
what the two documents establish independently finds just one common
conclusion, `begotten(word,father)`. They agree on who begets the Son
while dividing over his existence before that begetting.

In [the defender’s certificate](../../agda/Sessions.agda#L57-L66),
the proof of the signed denial supplies only half of `OPPOSED`.
A separate constructive proof rules out a derivation of the affirmation
from `325` alone. The [pooled certificate](../../agda/Sessions.agda#L78-L91)
shows why that qualification matters. The letter supplies precisely
the proof that the defender lacked. Forward closure and backward
certificate search use the same inputs. [Agda checks](../../agda/README.md#what-the-check-establishes)
the judgments in the emitted contexts, leaving the alignment and
attribution to be assessed on other grounds.

## What counts as a shared premise?

The two Greek excerpts share words but link to no common signed
premise. The [Greek profession](../../sources/catalog.json#L33) and its
[Latin rendering](../../sources/catalog.json#L49) reverse the pattern.
Although collation pairs no words across languages, both excerpts
link to `!created(word)` and `sameessence(word,father)`. The editor
takes making as creation and the substance clause as shared essence.
Both links lead back to **`325`, Profession §1**. Counting the rendering
as independent testimony would count the same document twice.

Even agreement among independent documents can escape a list of
direct links. In [the Latin accounts of procession](../../sources/13-procession/README.md),
John 15:26 (`John1526`) and the `Quicumque` share *a Patre* and
directly grant `proceeds(spirit,father)`. Augustine’s *De Trinitate*
V.14.15 (`Augustine5`) also supports procession from the Father, but
only because the [mapping](../../sources/13-procession/case.json)
takes Father and Son together as the origin. The rule `jointfather`
draws the conclusion. Adding Augustine leaves the direct group
unchanged because collation neither pools premises nor runs inference.

## Which occurrence of “in flesh” matches Gregory’s?

In [Cyril’s twelfth anathema](../../sources/catalog.json#L126-L139),
σαρκὶ qualifies suffering and then crucifixion. In the
[contrast of flesh and divinity in Gregory’s Letter 101](../../sources/catalog.json#L176-L189),
σαρκί occurs once. These are the only words the excerpts can match.
With Cyril on the left, the displayed match falls beside crucifixion
(word 9). With Gregory on the left, it falls beside suffering (word 6).
Both pairings achieve the same score. The preference for skipping the
left word when skips tie explains the switch.

The second display might suggest that Gregory too describes an event.
Yet the catalog gloss of his adjective is “capable of suffering.”
The [reading of the letter](../../sources/12-gregory/case.json) grants
`suffered(word,human)` to `Gregory101`, a stronger claim than capacity
alone would license. Restricting the reading to capacity would remove
the basis in this phrase for a direct agreement with `Cyril12`.
Reversing the display leaves that editorial decision intact.

## Reproduction

The examples run offline from the repository root. The [catalog](../../sources/catalog.json)
gives each transcription, local English gloss, editorial reading,
edition and locator. Its edition links identify [Urkunde 1, Theodoret
column](https://www.fourthcentury.com/urkunde-1/), [Urkunde 24, Greek
text after Dossetti](https://www.fourthcentury.com/urkunde-24/) and
[the Latin profession](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm).
No external edition was consulted.

The search finds the two Greek excerpts. Collation takes two or more
distinct, exact, case-sensitive passage IDs in reading order. The
`source` commands use document keys to ask the same question of each
fragment. The last two commands replay the dialogue and compare the
documents’ independent conclusions.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon.collation arius-before nicaea-before
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
python3.12 -B -m casaubon run 01
python3.12 -B dialogue.py --common Arius 325
```

### Reporting the words before accepting a document

This variation starts in a fresh [session](../dialogues/README.md)
with `python3.12 -B dialogue.py`. Neither invented speaker has documents,
commitments or phrase readings. The report (`~`) adds no premise, so
`OPEN` means that neither sign follows from the grants and rules then
in play. The question stays fixed as the readers adopt their sources.
Only the last question combines them.

```text
Reader ~ priorabsence(word)           # REPORTED
Reader ? priorabsence(word)           # OPEN
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)           # SUPPORTED
Defender ? priorabsence(word)         # OPPOSED
Reader&Defender ? priorabsence(word)  # BOTH
```

### Read the rows

The bilingual comparison displays whole excerpts without translation.
The three Latin excerpts yield a word alignment for each pair. Both
text and JSON go to stdout as UTF-8 even when Python inherits an ASCII
output encoding. Redirected output therefore needs a UTF-8 reader.

```sh
python3.12 -B -m casaubon.collation nicaea-son nicaea-latin
python3.12 -B -m casaubon.collation john-spirit quicumque-spirit augustine-principle --json
PYTHONIOENCODING=ascii python3.12 -B -m casaubon.collation arius-before nicaea-before --json
```

The Python function `collate` accepts an iterable of passage ID strings,
including a generator, and returns the same structure as `--json`.
A bare string, a byte sequence or a noniterable such as `None` raises
`ValueError`. Within a selection, checking stops at the first non-string,
unknown or repeated ID. Positions start at one. For example,
`collate(["nicaea-son", {"id": "nicaea-latin"}, "missing"])` reports
`item 2: passage ID must be a string`. Passing the record’s `id` value
instead exposes the unknown third ID.

```python
from casaubon.collation import collate

report = collate(["john-spirit", "quicumque-spirit"])
assert list(report["shared"]) == ["proceeds(spirit,father)"]
pair, = report["alignments"]
assert [a for a, b in pair["rows"] if a and b] == ["a", "Patre"]
for i, passage in enumerate(report["passages"]):
    assert "".join(row[i] or "" for row in pair["rows"]) == passage["excerpt"]
```

### Check whether the pairing is unique

```sh
python3.12 -B -m casaubon.collation --multiplicity cyril-cross gregory-passion
python3.12 -B -m casaubon.collation --multiplicity --json gregory-passion cyril-cross
```

```python
from casaubon.collation import collate

ids = ["cyril-cross", "gregory-passion"]
for order in (ids, ids[::-1]):
    pair, = collate(order, multiplicity=True)["alignments"]
    assert pair["multiple_optima"] is True
    assert pair["rows"] == collate(order)["alignments"][0]["rows"]
```

With this option each same-language pair reports `multiple` or `unique`.
In JSON and Python the extra field `multiple_optima` is true when two
longest matches differ in at least one pair of word positions. Changing
the order of gaps leaves the pairing unchanged. With no matching words
there is one empty sequence, so the field is false. The default reports
omit this information.

For a longest match of length *k*, any one solution uses *k* pairs in
increasing order. A pair can occur in a solution exactly when the best
matches strictly before and after it contribute *k* − 1 words together.
Finding more than *k* such pairs therefore establishes multiplicity.
The check uses the existing suffix table and two rows of prefix lengths,
taking at most one extra pass over the table without listing solutions.

### Report structure and limits

The three Latin passages above yield three alignments. Adding a fourth
Latin passage brings the total to six, but requires only one more word
scan if its text is new. Within each text or JSON report, collation
scans each distinct excerpt with a same-language partner once and reuses
its words and separators. A lone Greek passage adds no scan. The next
report starts fresh, even when it requests the same IDs.

For *k* passages in one language, the report still builds
*k* × (*k* − 1) / 2 alignment tables, one at a time. The cell limit
applies separately to each pair, including with `--multiplicity`.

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
  Unknown or repeated IDs, too few IDs and an oversized table all
  raise `ValueError` in Python and cause exit status 2 on the command line.
