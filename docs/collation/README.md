<a id="collate-greek-and-latin-passages-offline"></a>

# When does a shared phrase mask opposite commitments?

Near the close of his letter to Eusebius of Nicomedia, Arius ends a
clause about the Son with **οὐκ ἦν**, “he was not” in the local gloss.
The bishops at Nicaea use the same words. Could we cite both
passages for the claim that the Son did not exist before he was
begotten?

Where the creed mentions only begetting, Arius gives four
alternatives. To compare the clauses we need to decide whether
we can take begetting on its own in the letter. To attribute the
claim to either witness we need to know whose view each reports.

## From wording to a question

A [concordance](../concordance/README.md) locates occurrences of a word.
Collation puts two passages side by side and pairs as many words as
it can in their original order. In the report for the letter and
the creed, the three `Match` rows pair `πρὶν` (“before”) and the
closing `οὐκ` and `ἦν` (“he was not”).

Between those matches in [Arius §4, opening clause](../../sources/catalog.json#L18),
begetting heads a list that includes creating, appointing, and establishing.
Both occurrences of `ἢ` (“or”) fall on the letter’s side. In the
[second reported proposition at Nicaea](../../sources/catalog.json#L65),
the verb for begetting stands alone. Even that verb goes
unpaired because the letter has γεννηθῇ and the creed γεννηθῆναι.

The local glosses render both forms as “he was begotten”. If all
four terms in Arius’s list describe a single beginning, singling
out begetting risks losing the qualifications supplied by the other
three. The editor judges that we can take the first alternative on
its own and so put the same claim to both witnesses.
Casaubon calls the Son the Word and writes `priorabsence(word)`
for the claim that he did **not** exist before he was begotten.

Does Arius speak for himself here? According to the
[case notes](../../sources/01-nicaea/README.md), by the close of the
letter preserved in Theodoret’s *Church History* I.4 he has finished
reporting an opponent’s teaching and gives his own answer.
That is why the [mapping](../../sources/01-nicaea/case.json) credits `Arius` with the
**affirmation** `priorabsence(word)`.

At Nicaea the bishops quote the claim. If they quoted it with
approval, we would have a second affirmation. A bare report would
commit them neither way. The excerpt omits the words that give
the quotation its force. According to the
[catalog note](../../sources/catalog.json#L73), the bishops include
it in a **condemnation** in *Closing anathemas §2*. The editor
reads that act of exclusion as a denial.

In the premise `!priorabsence(word)` for Nicaea (`325`), the quoted
speaker’s οὐκ is already part of the claim that the Son did **not**
exist before he was begotten. The `!` records the bishops’ rejection
of that whole claim.
The [study of the two voices](../studies/01-nicaea.md#how-much-does-each-frame-supply)
examines what remains if we withhold either attribution.

A *grant* is a premise the editor takes directly from a passage.
Here each excerpt has one. Since the two grants have opposite
signs, the collation report prints `None` under `Shared signed grants`
even though three words match.

Could either side also establish the opposite of what we have just
attributed to it? In the [case 01 dialogue](../../sources/01-nicaea/dialogue.txt),
each of two imagined readers accepts all the premises assigned to
one document in this case. Asked about the Son’s prior absence,
the reader of Arius can establish only the affirmation (`SUPPORTED`),
and the defender of the creed only the denial (`OPPOSED`).

In [the defender’s certificate](../../agda/Sessions.agda#L57-L66),
`OPPOSED` requires both a proof of the denial and a constructive proof
that the affirmation cannot be derived from `325` alone.
When we pool the two readers’ premises, the answer changes to `BOTH`.
The [pooled certificate](../../agda/Sessions.agda#L78-L91) draws the
affirmation from Arius and the denial from the creed.

The dialogue works forward from the premises. The search for a
certificate works backward from the question using the same
premises and rules.
[Agda checks](../../agda/README.md#what-the-check-establishes)
the verdicts in the emitted contexts, leaving alignment and attribution
to the reader.

The pool contains both answers because each reader supplies one.
To find agreement we compare what the reader of the letter and the
defender of the creed can each establish independently. Their sole
common conclusion is that the Father begot the Son,
`begotten(word,father)`. Neither clause we aligned names the Father.
The dialogue’s opening answers trace that agreement to two wider
passages, the close of the letter and the creed’s profession of faith.

## What counts as a shared premise?

The [Greek profession](../../sources/catalog.json#L33) and its
[Latin rendering](../../sources/catalog.json#L49) share two grants,
although collation pairs no words across languages.
In both versions the editor takes making as creation
(`!created(word)` records its denial) and the substance clause
as shared essence (`sameessence(word,father)`).

Do we now have two witnesses to each claim? Both excerpts point
to **`325`, Profession §1**. Counting the translation
as independent testimony would count the same document twice.

Conversely, a list of shared grants can leave out a witness who
supports the conclusion by inference. In the
[Latin accounts of procession](../../sources/13-procession/README.md),
John 15:26 (`John1526`) and the `Quicumque` share *a Patre*, “from the Father”.
On the editor’s reading, each directly grants that the Spirit proceeds
from the Father, `proceeds(spirit,father)`.

For Augustine’s *De Trinitate* V.14.15 (`Augustine5`), the
[mapping](../../sources/13-procession/case.json) takes Father and Son
together as the origin of the Spirit. From that
premise the rule `jointfather` infers that the Spirit proceeds from
the Father. Collation neither pools premises nor applies rules, so
only John and the creed appear under that grant.

## Which occurrence of “in flesh” matches Gregory’s?

Even within one language a shared phrase can leave us unsure which
claims to compare. In [Cyril’s twelfth anathema](../../sources/catalog.json#L126-L139),
σαρκὶ qualifies suffering and then crucifixion. In the
[contrast of flesh and divinity in Gregory’s Letter 101](../../sources/catalog.json#L176-L189),
σαρκί occurs once, after the adjective παθητὸν. Since no other word
matches, either occurrence in Cyril gives the best possible score.

With Cyril on the left, the display reaches his first σαρκὶ while
Gregory’s opening adjective still stands on the right. Whichever
word we skip, we can still match one word. The display breaks the
tie by skipping the word on the left, so Gregory’s σαρκί lines up
with Cyril’s second occurrence, beside crucifixion (word 9). With
Gregory on the left, his adjective drops out first, leaving a match
beside suffering (word 6).

The match beside suffering might suggest that Gregory too describes
an event. Yet the catalog glosses his adjective as “capable of suffering.”
The [reading of the letter](../../sources/12-gregory/case.json) credits
`Gregory101` with the stronger claim that Christ did suffer in the flesh,
`suffered(word,human)`. If we take Gregory to affirm only the capacity
to suffer, we lose this ground for direct agreement with `Cyril12`
whichever way the words line up.

## Reproduction

The examples run offline from the repository root. The [catalog](../../sources/catalog.json)
gives each transcription, local English gloss, editorial reading,
edition, and locator. Its edition links identify [Urkunde 1, Theodoret
column](https://www.fourthcentury.com/urkunde-1/), [Urkunde 24, Greek
text after Dossetti](https://www.fourthcentury.com/urkunde-24/), and
[the Latin profession](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm).
No external edition was consulted.

To check the apparent agreement, the first two commands locate the
two Greek excerpts and show which words match. Collation takes at
least two distinct, exact, case-sensitive passage IDs in reading order.

To check the readers’ commitments, the `source` commands switch from
passage IDs to document keys (`Arius` and `325`). They ask about the
Son’s prior absence in each wider fragment separately. The dialogue
replay shows what happens when we pool the premises (`BOTH`).
The final command, `--common`, lists only conclusions that follow
from each document separately, here just `begotten(word,father)`.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon.collation arius-before nicaea-before
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
python3.12 -B -m casaubon run 01
python3.12 -B dialogue.py --common Arius 325
```

### Reporting the words before accepting a document

Does repeating the claim commit the reader to it? Start a fresh
[session](../dialogues/README.md) with `python3.12 -B dialogue.py`.
Neither invented speaker has documents, commitments, or phrase readings.
Reporting (`~`) adds no premise, so the first question returns `OPEN`.
Neither sign follows from the available premises and rules. The two
`uses` moves give each reader a document. Only the last question
pools the documents.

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

The first report shows where the Greek and Latin professions share
grants. It displays both excerpts in full without translating or
aligning them. The second command compares the three Latin excerpts
in pairs, giving three alignments. The third prints the Greek
words even when Python inherits an ASCII output encoding.
Both text and JSON use UTF-8 on stdout, so redirected output needs
a UTF-8 reader.

```sh
python3.12 -B -m casaubon.collation nicaea-son nicaea-latin
python3.12 -B -m casaubon.collation john-spirit quicumque-spirit augustine-principle --json
PYTHONIOENCODING=ascii python3.12 -B -m casaubon.collation arius-before nicaea-before --json
```

The Python function `collate` accepts an iterable of passage ID strings,
including a generator, and returns the same structure as `--json`.
A bare string, a byte sequence, or a noniterable such as `None` raises
`ValueError`. Within a selection, checking stops at the first non-string,
unknown, or repeated ID. Positions start at one. For example,
`collate(["nicaea-son", {"id": "nicaea-latin"}, "missing"])` reports
`item 2: passage ID must be a string`. Passing the record’s `id` value
instead exposes the unknown third ID.

For John and the Latin creed, the rows with two entries give us
*a Patre*. Reading down either column of the full report restores
the corresponding excerpt, separators and all.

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

Reversing Cyril and Gregory reveals a tie. The `--multiplicity`
option detects it in either order, labelling each same-language
pairing `multiple` or `unique`.
In JSON and Python it adds `multiple_optima`, true when two longest
matches differ in at least one pair of word positions. Reordering gaps
doesn’t count. With no matching words the empty sequence is unique,
so the field is false. Default reports omit it.

```sh
python3.12 -B -m casaubon.collation --multiplicity cyril-cross gregory-passion
python3.12 -B -m casaubon.collation --multiplicity --json gregory-passion cyril-cross
```

The Python example checks that both orders reveal the tie and that
asking about it leaves the displayed rows for each order unchanged.

```python
from casaubon.collation import collate

ids = ["cyril-cross", "gregory-passion"]
for order in (ids, ids[::-1]):
    pair, = collate(order, multiplicity=True)["alignments"]
    assert pair["multiple_optima"] is True
    assert pair["rows"] == collate(order)["alignments"][0]["rows"]
```

How can we detect a tie without listing all the longest matches?
A longest match of length *k* uses *k* pairs of word positions in
increasing order on both sides. For any pair of matching words,
we can join the best match strictly before the pair to the best
match strictly after it by including the pair itself. The result
has length *k* exactly when the two shorter matches contribute
*k* − 1 words together.

If more than *k* pairs qualify, no single longest match can contain
them all. Conversely, two different longest matches must use more
than *k* pairs between them, since the positions fix the order.
The check uses the existing table of suffix lengths for the words
after each pair and two rows of prefix lengths for the words before
it. It takes at most one extra pass over the table.

### Report structure and limits

A fourth Latin passage pairs with each of the three above, bringing
the number of alignments from three to six. It adds only one word
scan if its text is new. Each text or JSON report scans each distinct
excerpt with a same-language partner once, reusing its words and
separators. A lone Greek passage adds no scan. The next report
starts fresh, even when it requests the same IDs.

For *k* passages in one language, the report builds
*k* × (*k* − 1) / 2 alignment tables, one at a time. The cell limit
applies separately to each pair, including with `--multiplicity`.

* `passages` retains the selected entries, case folders, and direct grant
  locators. `shared` groups exact signed formulas linked by at least two
  selected IDs, ordered by formula, then by document in selection order.
  Each document has its own locator and IDs. Unlinked excerpts can still
  participate in word comparisons.
* `alignments` contains each same-language pair once in selection order.
  Each row has a left and a right entry. Two strings mark matched words.
  A null marks a gap. Unmatched words and runs of separators appear on
  their own side. The text display hides whitespace-only rows. Punctuation
  never scores, even when identical on both sides.
* Word matching ignores case, accents, and final sigma while preserving
  original spellings. There is no stemming or semantic comparison.
  To display one longest common subsequence, collation pairs equal
  current words first and breaks ties between skips by skipping left.
* For passages of m and n words, the table needs
  (m + 1) × (n + 1) cells.
  Above 100,000 cells for any pair the entire report fails explicitly.
  Unknown or repeated IDs, too few IDs, and an oversized table all
  raise `ValueError` in Python and cause exit status 2 on the command line.
