# Can one bit preserve a disagreement?

[Investigations](README.md) · [Typed readings](../language.md) · [Executable tables](../../tests/test_research_translation_loss.py)

Does the Word suffer in divinity? A reader looking only for affirmation
gets the same answer from Leo and Gregory. Yet only one of the two
fragments supplies a denial. Could a different yes/no question preserve
**every difference** between documents? And would it still work if a
speaker denied a claim or asserted a rival count?

## What the reader records

In [Leo, Letter 28 to Flavian, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
the [catalog](../../sources/catalog.json#L146-L155) gives *Filius Dei
crucifixus dicitur ac sepultus*. The [local reading](../../sources/04-ephesus/README.md)
takes *dicitur* to license attribution to the Son, identified with the
Word. The following contrast locates crucifixion in humanity. The sole
grant of `Leo28` is `crucified(word,human)`. The rule `cross` gives human
suffering. Divine suffering stays OPEN. Taking *dicitur* as report alone
would leave both questions OPEN.

For `Gregory101`, [Letter 101, contrast of flesh and divinity](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
the [catalog](../../sources/catalog.json#L175-L190) gives *παθητὸν σαρκί,
ἀπαθῆ θεότητι*. Its gloss speaks of capacity. The [case](../../sources/12-gregory/case.json)
goes further, affirming the human event and denying the divine one.
A stronger reading of Leo's contrast would add that same denial to Leo
and erase the very difference under study.

There is a useful warning in [Gregory, Oration 30 §1, pp. 108–109](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L116-L160).
The distinction between kinds of predication belongs to the paragraph.
The explicit explanation in terms of divine person and assumed nature
at line 152 belongs to the edition's footnote. This is a separate work
(reader key `oration-30`, Mason 1899, [Open Greek and Latin](https://github.com/OpenGreekAndLatin/First1KGreek/blob/07e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
It supplies no grant here. Only local records and XML were consulted.

## Which pairs disappear?

[Witnesses](witnesses.md) asks which texts distinguish readings.
[Silent pairs](silent-pairs.md) compares whole answer lists. Here the
unit is a cell, one document and one unsigned formula. The question is
which **unequal answers become equal** under a single coding of verdicts.

In order of evidence for the claim and for its signed opposite, OPEN
(`.`) is 00, OPPOSED (`-`) 01, SUPPORTED (`+`) 10 and BOTH (`B`) 11.
OPEN is relative to the fragment and rules. A signed denial is itself
a derivable claim. A constructive proof that an affirmation has no
derivation is a separate matter.

The seven phrases give 16 positions. The two nature phrases share three
formulas, leaving 13 distinct questions. Each of the 22 keys starts alone
with all its grants, no readings and no commitments. Explicit formulas
need no reading move. Here is the full nonempty part of the 286 cells.
Every unlisted key in a row is OPEN.

| Question | SUPPORTED | OPPOSED |
| --- | --- | --- |
| `count(essences,one)` | 362, Tert25, 382, 553 | — |
| `count(hypostases,one)` | — | 362, 382, 553 |
| `count(essences,three)` | — | 362, Tert25, 382, 553 |
| `count(hypostases,three)` | 362, 382, 553 | — |
| `count(naturalwills,one)` | — | 681, 2014 |
| `count(personalwills,one)` | 2014 | — |
| `count(naturalwills,two)` | 681, 2014 | — |
| `count(personalwills,two)` | — | 2014 |
| `united` | 451, 553, 2014 | — |
| `fusion` | — | 451, Vincent14, 553, 2014 |
| `count(natures,one)` | — | 451, 553, 681 |
| `suffered(word,human)` | 431, Cyril12, Leo28, 553, Gregory101 | — |
| `suffered(word,divine)` | — | 431, Nestorius, 451, Gregory101 |

Affirmation alone says yes on `+B`. The exact lost pairs are every
`.` with every `-`, and every `+` with every `B`. For example, in
[case 07](../../sources/07-wills/dialogue.txt) the shared `681` lets
A and B compare natural and personal readings of “one will” on identical
evidence. Before A chooses, AMBIGUOUS diagnoses a missing reading.
Two natural wills exclude one on that axis (OPPOSED). The personal
count stays OPEN. These two cells already suffice, the minimum for a
collision. B's addition of `2014` makes the personal answer SUPPORTED.

## One hypothetical denial at a time

For each of the 13 questions Q a fresh trial repeats the entire table
with `A - Q` after each `use`, holding Q fixed across documents.
The 286 one-move interventions include redundant denials. The computation
checks all 3,718 resulting cells. Only Q changes, and only by setting
its second bit. Even `!fusion`, a premise of `united`, adds no new
affirmation here. Of the original 247 open, 21 opposed and 18 supported
cells, each is targeted once. Thus 247 become opposed, 21 stay opposed
and **18 become clashes with affirmation unchanged**.

Each line counts unordered pairs within a table, summed over all 13
tables for Trial. Any compares all 40,755 pairs, Fixed question compares
3,003 pairs across documents, and Same phrase compares 11 pairs of
readings per key (242, counting both phrasings). No premises are pooled.
The first two loss columns together give the cost of affirmation alone.
Strict yes accepts only SUPPORTED. The last columns minimize lost
differences over all seven nonconstant binary codes up to reversal,
listing the symbols that receive yes with OPEN fixed at no.

| Evidence | Pairs | OPEN vs OPPOSED | SUPPORTED vs BOTH | Strict yes loss | Minimum loss | Best yes sets |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Shipped | Any | 5187 | 0 | 5187 | 378 | `+-, +-B` |
| Shipped | Fixed question | 391 | 0 | 391 | 0 | `+-, +-B` |
| Shipped | Same phrase | 14 | 0 | 14 | 7 | `-, -B` |
| Trial | Any | 118542 | 260 | 123366 | 9620 | `+-B` |
| Trial | Fixed question | 4692 | 0 | 5024 | 0 | `+-` |
| Trial | Same phrase | 562 | 0 | 589 | 84 | `-` |

## Why one bit sometimes works

**Does exactly one sign follow?** This preserves every fixed-question
distinction, even in the trials. Each shipped row has at most one sign
across all documents. So its only possible differences are OPEN against
either single sign. Denying a supported row replaces that contrast with
OPPOSED against BOTH. These three observed contrasts force the code
up to reversal. Asking whether *any* evidence exists loses the 332
OPPOSED versus BOTH differences. Preserving equality within rows still
does not recover polarity from a bit alone.

The restriction matters. Within “God suffered” alone, Leo gives
SUPPORTED and OPEN, Nestorius OPEN and OPPOSED, Gregory SUPPORTED and
OPPOSED. These three comparisons force three different labels. Even
across documents on the human question, leaving Leo untouched while
denying human suffering at `Nestorius` pits SUPPORTED against OPPOSED
and defeats the winning code.

Here is the shortest intervention in Leo's case, with both respects
queried on either side as a control.

```text
use Leo28
A ? suffered(word,human)
A ? suffered(word,divine)
A - suffered(word,human)
A ? suffered(word,human)
A ? suffered(word,divine)
```

The human answer goes from SUPPORTED to BOTH. The divine answer stays
OPEN. Under the same denial, two natural wills in `681` stay SUPPORTED.
That pair with Leo accounts for one of the 260 SUPPORTED versus BOTH
differences in the unrestricted comparison. Removing the two divine
queries preserves the change. Removing the one commitment loses it.
The move first displays OPPOSED for the
proposed denial **before** recording it. The clash belongs to the trial.

## What changes when A asserts two personal wills?

The [local mapping](../../sources/07-wills/case.json) of the
[*Exposition* of Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, natural volitions and action) counts two natural wills.
Does the agreement of those wills also settle the personal count?
The [source note](../../sources/07-wills/README.md) locates the explicit
count of one personal will in [Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`). Reading that count back into `681` would make the two fragments
agree on both personal questions even before the trial. The comparison
uses the local records only. The linked editions were unconsulted.

Here A tries the same hypothetical claim in two **separate sessions**.
Each starts with just the named document, no readings and no local
commitments. The explicit formulas keep the personal reading fixed.

```text
use 681
A ? count(personalwills,one)
A ? count(personalwills,two)
A + count(personalwills,two)
A ? count(personalwills,one)
A ? count(personalwills,two)
```

```text
use 2014
A ? count(personalwills,one)
A ? count(personalwills,two)
A + count(personalwills,two)
A ? count(personalwills,one)
A ? count(personalwills,two)
```

| Personal wills | `681` before | `2014` before | `681` after | `2014` after |
| --- | --- | --- | --- | --- |
| One | OPEN | SUPPORTED | OPPOSED | BOTH |
| Two | OPEN | OPPOSED | SUPPORTED | BOTH |

In `681` A supplies two and [exact-count exclusion](../../casaubon/corpus.py#L94-L100)
rules out one. In `2014` the document already supplies one and thereby
rules out two. Both arguments survive A's move. The commitment line
reports the prior verdict on two, then the two new clashes in `2014`.
The last two queries give the post-commitment answers. Either comparison
survives with just the `use`, the assertion and the relevant final query.
Deleting the assertion restores the baseline.

### Does the same bit still work?

The denial trials changed only the targeted question. Across the 286
positive moves, 18 affirmations already followed. The other 268 add
the asserted sign. Counting new signs against each document's original
closure gives the following totals, counting a consequence again in
each trial where it arises.

| Move | New direct signs | Exact-count denials among the 13 questions | Exact-count denials outside them | Other rules |
| --- | ---: | ---: | ---: | ---: |
| Denial | 265 | 0 | 0 | 0 |
| Assertion | 268 | 166 | 197 | 0 |

For example, asserting two personal wills also excludes three, a count absent
from the question list. The 13 positive tables contain 2,808 OPEN,
408 OPPOSED, 471 SUPPORTED and 31 BOTH cells.

For each of the 26 tables and each of the 13 questions, the test
compares all 231 unordered document pairs. Among these 78,078 pairs,
how often do unequal verdicts receive the same bit? Each heading lists
the verdicts coded yes, with OPEN always coded no.

| Yes set | `+` | `-` | `B` | `+-` | `+B` | `-B` | `+-B` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lost pairs | 9716 | 8169 | 16972 | 0 | 9585 | 8300 | 913 |

Only **exactly one sign** preserves every distinction up to reversal.
Within a fixed question and trial, SUPPORTED never faces OPPOSED,
and OPEN never faces BOTH. Those are precisely the two pairs the bit
merges. In the example it says yes twice for `681` and no twice for
`2014`. It separates the documents on each question while giving no
clue which count `681` supports in the trial. Comparing the two questions
to each other would lose that difference.

## Does one objection per document suffice?

The comparison with Nestorius left Leo unchallenged. What if A makes
exactly one hypothetical denial in each session, but varies its target?
Each row below gives three moves in a fresh session. The baseline is
the answer from the document alone. The final column records the
explicit query after A's move.

| Document | Local denial | Query | Baseline | After denial |
| --- | --- | --- | --- | --- |
| `use Leo28` | `A - fusion` | `A ? suffered(word,human)` | SUPPORTED | SUPPORTED |
| `use 681` | `A - fusion` | `A ? suffered(word,human)` | OPEN | OPEN |
| `use Nestorius` | `A - suffered(word,human)` | `A ? suffered(word,human)` | OPEN | OPPOSED |
| `use Gregory101` | `A - suffered(word,human)` | `A ? suffered(word,human)` | SUPPORTED | BOTH |

Denying fusion leaves Leo's inference by `cross` intact and supplies
neither sign of human suffering in the [Exposition](../../sources/07-wills/case.json).
[Nestorius's reply](../../sources/04-ephesus/case.json) denies suffering
in divinity. A alone supplies the human denial there. In Gregory's case
the same move clashes with the direct grant of the human event.

All six pairs now differ on one question. A binary code that splits
the four answers two against two loses one pair on each side. A split
of one against three loses all three pairs within the larger group.
Thus even the best code loses **two of six**. These four sessions
compare rows drawn from two different trials. They leave the totals
for comparisons within each common-denial trial unchanged.

### Does capacity alone give the fourth verdict?

The [catalog gloss of Letter 101](../../sources/catalog.json#L175-L190)
describes a capacity to suffer in the flesh. What happens if we stop
short of attributing an actual human passion to the Word?

This hypothetical weakening of the editorial mapping changes only
Gregory's row. The test copies the [registered grants](../../sources/12-gregory/case.json)
into a fresh local context, withholding only `suffered(word,human)`.
It retains `mind(word)`, `requires(intellect)`, `theotokos(mary)` and
`!suffered(word,divine)`. It adds no reading or predicate for capacity.
Loading `Gregory101` itself would restore the event grant.

| Gregory's premises | Baseline | After `A - suffered(word,human)` | Distinct final verdicts across four sessions |
| --- | --- | --- | ---: |
| Registered grants | SUPPORTED | BOTH | 4 |
| Human event withheld | OPEN | OPPOSED | 3 |

Neither `cross` nor `passion` recovers the event from the retained
grants. The fragment therefore leaves the human question OPEN until
A supplies the hypothetical denial. Gregory's answer then coincides
with Nestorius's. The fourth verdict depends on the event attribution
in this comparison. Whether the letter warrants it remains a textual
question.

## Reproduction and scope

```sh
python3.12 -B -m unittest tests.test_research_translation_loss
```

The [test](../../tests/test_research_translation_loss.py) checks forward
closure against backward search over the same grants and acyclic rules.
It exhausts the indicated pairs and codes without early stopping.
[Agda's transcript certificates](../../agda/Sessions.agda#L819-L908)
cover the original wills judgments. A separate disposable Agda check
covered the six judgments emitted for the Leo block, including the
pre-commitment and clash reports. A disposable `PersonalTrials` module
checked the 12 judgments emitted for the two personal-will transcripts
(five for `681`, seven for `2014`). Agda checks verdicts in the emitted
contexts. The enumeration of tables, pairs and codes is a finite Python
computation. Neither check settles the historical readings. Other
formulas and sequences of commitments lie outside this comparison.
