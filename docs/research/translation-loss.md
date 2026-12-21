# Can one bit preserve a disagreement?

[Investigations](README.md) · [Typed readings](../language.md) · [Executable tables](../../tests/test_research_translation_loss.py)

Does the Word suffer in divinity? Neither Leo nor Gregory affirms it
in the passages as read here. A reader who records only that much
can no longer tell that Gregory’s fragment supplies a denial where
Leo’s leaves the question open. What would it take to preserve
**every difference** of verdict between documents?

For the questions studied here, one bit suffices if we ask the same
question of each document, either alone or with the same hypothetical
assertion or denial added to each. The bit records whether the evidence
yields just one answer, affirmation alone or denial alone. It tells
us when the documents differ without telling us which side either
takes. That distinction matters as soon as we compare two readings
of a phrase or let the objection vary from one document to the next.

## What the reader records

In [Leo, Letter 28 to Flavian, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
the [catalog](../../sources/catalog.json#L146-L155) gives *Filius Dei
crucifixus dicitur ac sepultus*. Much turns on *dicitur*. If Leo
merely reports what is said, suffering in humanity and suffering
in divinity both remain OPEN. The [local reading](../../sources/04-ephesus/README.md) takes
*dicitur* to license attribution to the Son, identified with the Word.
The following contrast locates the crucifixion in humanity. Hence
the sole grant of `Leo28` is `crucified(word,human)`.
From crucifixion the rule `cross` infers suffering in humanity. How
far the contrast commits Leo on the divine side remains at issue.

For `Gregory101`, [Letter 101, contrast of flesh and divinity](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
the [catalog](../../sources/catalog.json#L175-L190) gives *παθητὸν σαρκί,
ἀπαθῆ θεότητι*. Where the gloss speaks of capacity, the
[case](../../sources/12-gregory/case.json) goes further, affirming the
human event and denying the divine one. The two readings thus agree
on suffering in humanity. On divine suffering, however, Leo’s fragment
leaves OPEN what Gregory’s denies. Taking Leo’s contrast to exclude
divine suffering would erase that difference.

A caution about whose explanation we are reading comes from [Gregory, Oration 30 §1, pp. 108–109](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L116-L160).
Gregory distinguishes kinds of predication in the paragraph, but the
explanation in terms of divine person and assumed nature at line 152
belongs to the edition’s footnote. The oration is a separate work
(reader key `oration-30`, Mason 1899, [Open Greek and Latin](https://github.com/OpenGreekAndLatin/First1KGreek/blob/07e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
It supplies no grant here. Only local records and XML were consulted.

## Which pairs disappear?

[Witnesses](witnesses.md) asks which texts distinguish readings.
[Silent pairs](silent-pairs.md) compares whole answer lists. For Leo
and Gregory we can locate the loss more precisely. Each cell records
one document’s verdict on one unsigned formula. Once the readings
are fixed, which **unequal answers become equal** when we apply the
same yes/no question to every verdict?

Casaubon records two bits of evidence, first whether the claim follows
and then whether its signed opposite follows. OPEN (`.`) is 00,
OPPOSED (`-`) 01, SUPPORTED (`+`) 10 and BOTH (`B`) 11. The zero
in the first place is common to Leo and Gregory on divine suffering.
Only Gregory has a one in the second place. A signed denial is itself
a derivable claim, distinct from a constructive proof that the
affirmation has no derivation. OPEN is relative to the fragment and
rules.

The seven phrases admit 16 reading positions. Since the two nature
phrases share three formulas, there are 13 distinct questions to put
to each of the 22 document keys. Each key stands alone with all its
grants, no readings and no local commitments. The explicit formulas
need no reading move. The table gives the full nonempty part of the
286 cells. Every key omitted from a row is OPEN on that question.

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

The last row shows what a record of affirmation alone conceals.
Gregory stands among the opponents and Leo among the unlisted keys,
yet both receive no. This code says yes on `+B`, so it loses exactly
the pairs of `.` with `-` and of `+` with `B`. Only the first kind
can occur in this table.

The same loss arises within a single document. In
[case 07](../../sources/07-wills/dialogue.txt) A and B deliberately
share `681` so that only the reading of “one will” varies. Before A
chooses, AMBIGUOUS diagnoses a missing reading. On A’s natural reading
the count of two excludes one (OPPOSED), whereas B’s question about
one personal will stays OPEN. These two cells are the minimum needed
to lose a distinction. Only when B adds `2014` does the personal
answer become SUPPORTED. What would affirmation alone conceal if a
speaker now denied something the document affirms?

## One hypothetical denial at a time

In each trial A denies the same claim Q in every document’s
separate session. Across all documents the 13 choices of Q give
286 one-move interventions, including redundant denials. Across the
3,718 resulting cells the only effect is to set the second bit of Q
to one. Even `!fusion`, a premise of `united`, yields no new affirmation
here. Each original cell is targeted once. Of the 247 open, 21 opposed
and 18 supported cells, 247 become opposed, 21 stay opposed and
**18 become clashes with affirmation unchanged**.

How often a reader misses a difference depends on which pairs belong
in the comparison. Within one table, Any takes all 40,755 unordered
pairs of cells. Fixed question takes the 3,003 pairs across documents
in the same row. Same phrase compares readings within a document,
11 pairs per key (242, counting both phrasings). Trial sums the counts
within the 13 tables. No premises are pooled.

The first two loss columns together give the cost of recording
affirmation alone. Strict yes accepts only SUPPORTED. For the minimum
loss, all seven nonconstant binary codes compete on the same pairs.
Reversing yes and no preserves every equality, so the last column
lists the winning yes sets with OPEN fixed at no.

| Evidence | Pairs | OPEN vs OPPOSED | SUPPORTED vs BOTH | Strict yes loss | Minimum loss | Best yes sets |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Shipped | Any | 5187 | 0 | 5187 | 378 | `+-, +-B` |
| Shipped | Fixed question | 391 | 0 | 391 | 0 | `+-, +-B` |
| Shipped | Same phrase | 14 | 0 | 14 | 7 | `-, -B` |
| Trial | Any | 118542 | 260 | 123366 | 9620 | `+-B` |
| Trial | Fixed question | 4692 | 0 | 5024 | 0 | `+-` |
| Trial | Same phrase | 562 | 0 | 589 | 84 | `-` |

## Why one bit sometimes works

Both Fixed question rows show zero minimum loss, but only one leaves
a choice of codes. In the shipped table each question has at most
one sign across all documents. Wherever verdicts differ, OPEN faces
either SUPPORTED or OPPOSED. A reader who asks whether *any* evidence
exists therefore does as well as one who asks whether **exactly one
sign** follows.

A common denial breaks the tie. On a row with affirmations, the
formerly open cells become OPPOSED and the supported cells become
BOTH. Evidence exists on both sides, so the first code loses 332
OPPOSED versus BOTH differences. Only on the OPPOSED side does
exactly one sign follow. Together the three observed contrasts force both
single signs to take the bit opposite OPEN, and BOTH to take the
bit opposite OPPOSED. This determines the code up to reversal.
It preserves differences within rows even though the bit alone
cannot recover polarity.

Reading across rows changes the problem. For the human and divine
readings of “God suffered”, respectively, Leo gives SUPPORTED and
OPEN, Nestorius OPEN and OPPOSED, Gregory SUPPORTED and OPPOSED.
Each of the three verdicts must now be distinguished from both
others. That takes three labels. Even on the human question alone,
leaving Leo untouched while denying human suffering at `Nestorius`
pits SUPPORTED against OPPOSED and defeats the winning code.

Leo’s case also shows why a clash can escape a reader who records
affirmation alone. In this shortest intervention A denies the human
event once. The questions on either side keep the divine respect
in view as a control.

```text
use Leo28
A ? suffered(word,human)
A ? suffered(word,divine)
A - suffered(word,human)
A ? suffered(word,human)
A ? suffered(word,divine)
```

The OPPOSED that A sees on the commitment line concerns the proposed
denial **before** it enters the record. Leo’s evidence for the human
event survives the move, so the answer to the human question passes
from SUPPORTED to BOTH while the divine answer stays OPEN. The clash
belongs to the trial.

Under the same denial, two natural wills in `681` stay SUPPORTED.
Paired with the human verdict in Leo’s trial, that answer accounts
for one of the 260 SUPPORTED versus BOTH differences under Any.
The pair disappears from Fixed question because it compares suffering
with a count of wills. A count raises a further difficulty of its
own. Asserting one number can settle a question about another.

## What changes when A asserts two personal wills?

The [local mapping](../../sources/07-wills/case.json) of the
[*Exposition* of Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, natural volitions and action) counts two natural wills.
Does their agreement also settle the personal count? The
[source note](../../sources/07-wills/README.md) locates the explicit
count of one personal will in [Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`). Reading that count back into `681` would make the fragments
agree on both personal questions before A spoke. On the readings
adopted here, only in Cairo’s case does A have a rival count to
challenge. This comparison rests on the local records alone. The
linked editions were unconsulted.

Unlike B in the original exchange, A never adds Cairo to the council.
The following **separate sessions** each begin with just the named
document, no readings and no local commitments. A asserts two personal
wills in each, and the explicit formulas keep the personal reading
fixed throughout.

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

The two occurrences of BOTH in the last column record different
conflicts. In `2014` the document supplies one personal will and A
supplies two. By [exact-count exclusion](../../casaubon/corpus.py#L94-L100)
each count rules out the other, and both arguments survive. On the
question of one, A supplies the denial by inference. On the question
of two, it is the document that supplies the grounds for denial.
In `681` only A supplies a personal count, so the same inference
leaves one OPPOSED and two SUPPORTED.

The commitment line reports the prior verdict on two before reporting
the two new clashes in `2014`. The last two queries give the answers
after the commitment. Across either row the documents now differ
in whether the evidence conflicts. Down the council’s column the
two answers differ in which sign follows.

### Does the same bit still work?

A common denial affected only its target. To see how far an assertion
reaches, we can count every sign newly derivable from each document
and A’s move relative to the document’s original closure. Of the 286
positive moves, 18 assert what already followed. The other 268 add
the asserted sign. The table counts a further consequence each time
it arises in a different trial.

| Move | New direct signs | Exact-count denials among the 13 questions | Exact-count denials outside them | Other rules |
| --- | ---: | ---: | ---: | ---: |
| Denial | 265 | 0 | 0 | 0 |
| Assertion | 268 | 166 | 197 | 0 |

All the further consequences come from exact-count exclusion. More
of these denials fall outside the comparison than within it. Asserting two personal wills, for instance, also excludes
three, a count absent from the question list. Within that list the
13 positive tables contain 2,808 OPEN, 408 OPPOSED, 471 SUPPORTED
and 31 BOTH cells.

The issue for the reader is whether these additional denials bring
two formerly distinguishable answers under the same bit. For each
of the 26 tables of assertions or denials and each of the 13 questions
there are 231 unordered document pairs. The losses below count how
often unequal verdicts among those 78,078 pairs receive the same bit.
Each heading gives the yes set, with OPEN always coded no.

| Yes set | `+` | `-` | `B` | `+-` | `+B` | `-B` | `+-B` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lost pairs | 9716 | 8169 | 16972 | 0 | 9585 | 8300 | 913 |

Only **exactly one sign** preserves every distinction up to reversal.
The code merges SUPPORTED with OPPOSED and OPEN with BOTH. Neither
pair occurs across documents on a fixed question within a single
trial. In the personal example the bit says yes twice for `681` and
no twice for `2014`. From those answers we can recover the disagreement
between the documents on each count. We cannot tell which count
`681` supports in the trial, or even detect from the two yeses that
its verdicts on the counts differ.

## Does one objection per document suffice?

In the comparison with Nestorius, Leo went unchallenged. Perhaps
the difference in the number of objections explains the failure of
the code. Here A makes exactly one hypothetical denial in each fresh
session, varying its target while keeping the question of human
suffering fixed. Each row gives the three moves and compares the
answer from the document alone with the answer to the final query.

| Document | Local denial | Query | Baseline | After denial |
| --- | --- | --- | --- | --- |
| `use Leo28` | `A - fusion` | `A ? suffered(word,human)` | SUPPORTED | SUPPORTED |
| `use 681` | `A - fusion` | `A ? suffered(word,human)` | OPEN | OPEN |
| `use Nestorius` | `A - suffered(word,human)` | `A ? suffered(word,human)` | OPEN | OPPOSED |
| `use Gregory101` | `A - suffered(word,human)` | `A ? suffered(word,human)` | SUPPORTED | BOTH |

In the first two sessions the objection has no bearing on the
question. Denying fusion leaves Leo’s inference by `cross` intact
and supplies neither sign of human
suffering in the [Exposition](../../sources/07-wills/case.json).
The other two sessions show what the denial of the event itself
does to the same two starting verdicts. [Nestorius's reply](../../sources/04-ephesus/case.json)
denies suffering in divinity. A alone supplies the denial of human
suffering there. In Gregory’s case A encounters a direct grant of the human
event.

All six pairs now differ on one question. A binary code that divides
the four answers two against two loses one pair on each side, while
a division of one against three loses all three pairs in the larger
group. Even the best code therefore loses **two of six**. Equal
numbers of objections do not suffice. These four sessions draw on
two different trials, leaving the totals within each common-denial
trial unchanged. The fourth answer, BOTH, brings us back to the
distance between Gregory’s words and the premise assigned to them.

### Does capacity alone give the fourth verdict?

The [catalog gloss of Letter 101](../../sources/catalog.json#L175-L190)
describes a capacity to suffer in the flesh. If we hesitate to
attribute an actual human passion to the Word on that basis, how
much of the fourfold contrast survives?

Only Gregory’s row changes under this hypothetical weakening of
the editorial mapping. A fresh local context retains `mind(word)`,
`requires(intellect)`, `theotokos(mary)` and `!suffered(word,divine)`
from the [registered grants](../../sources/12-gregory/case.json),
withholding only `suffered(word,human)`. Loading `Gregory101` itself
would restore the event grant. The trial adds no reading or predicate
for capacity.

| Gregory's premises | Baseline | After `A - suffered(word,human)` | Distinct final verdicts across four sessions |
| --- | --- | --- | ---: |
| Registered grants | SUPPORTED | BOTH | 4 |
| Human event withheld | OPEN | OPPOSED | 3 |

Neither `cross` nor `passion` can recover the event from the retained
grants. The human question therefore stays OPEN until A denies the
event, at which point Gregory’s answer coincides with Nestorius’s.
What looked like a fourth way to answer the same question depends
here on attributing the event to the Word. Whether the letter warrants
that step remains a textual question.

The reader who keeps one bit thus needs to know which comparison
it was meant to preserve. For the bit that records exactly
one sign, equal answers assure us of equal verdicts on a common
question within each trial. Once the objections vary, that assurance
fails. The choice of what to grant Gregory determines which
disagreement there is to lose.

## Reproduction and scope

```sh
python3.12 -B -m unittest tests.test_research_translation_loss
```

The [test](../../tests/test_research_translation_loss.py) compares
forward closure with backward search over the same grants and acyclic
rules. Each denial table uses `A - Q` after each `use`, holding Q
fixed across documents. The assertion tables use the corresponding
positive move. The finite Python calculation exhausts the indicated
pairs and codes without early stopping.

In the Leo transcript, removing the two divine queries preserves the
change in the human verdict. Removing the one commitment loses it.
For each personal count the comparison survives with just the `use`,
the assertion and the relevant final query in each session. Deleting
the assertion restores the baseline.

[Agda's transcript certificates](../../agda/Sessions.agda#L819-L908)
cover the original wills judgments. A separate disposable Agda check
covered the six judgments emitted for the Leo block, including the
pre-commitment and clash reports. A disposable `PersonalTrials` module
checked the 12 judgments emitted for the two personal-will transcripts
(five for `681`, seven for `2014`). Agda checks verdicts in the emitted
contexts. The enumeration of tables, pairs and codes rests on the
Python computation. Neither check settles the historical readings.
Other formulas and sequences of commitments lie outside this comparison.
