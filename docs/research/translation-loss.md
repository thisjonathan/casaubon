# Can one bit preserve a disagreement?

[Investigations](README.md) · [Typed readings](../language.md) · [Executable tables](../../tests/test_research_translation_loss.py)

Does the Word suffer in divinity? On the readings adopted here,
neither Leo nor Gregory affirms it. If we record only whether each
author affirms the claim, the two entries look alike. Yet Gregory’s
fragment denies what Leo’s leaves open. Can a single yes or no
preserve **every difference** of verdict between documents?

For the questions studied here, one bit per verdict suffices if
we put the same question to each document under the same conditions.
We ask whether exactly one sign follows, either affirmation alone
or denial alone. Matching bits then mean matching verdicts, whether
we compare the fragments alone or add the same hypothetical assertion
or denial to each. The bit cannot tell us which side a document
takes. We can lose a disagreement altogether if we compare rival
readings of a phrase or vary the objection from one document to
the next.

## What the reader records

In [Leo, Letter 28 to Flavian, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
the [catalog](../../sources/catalog.json#L146-L155) gives *Filius Dei
crucifixus dicitur ac sepultus*. Much turns on *dicitur*. If Leo
merely reports what is said, suffering in humanity and suffering
in divinity both remain OPEN. On the [local reading](../../sources/04-ephesus/README.md),
*dicitur* licenses attribution to the Son, whom we identify with
the Word. Since the following contrast locates the crucifixion in
humanity, `Leo28` grants just `crucified(word,human)`. From this
premise the rule `cross` yields suffering in humanity. How far
does the same contrast commit Leo on the divine side?

For `Gregory101`, [Letter 101, contrast of flesh and divinity](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
the [catalog](../../sources/catalog.json#L175-L190) gives *παθητὸν σαρκί,
ἀπαθῆ θεότητι*. The gloss speaks of capacity. In affirming the
human event and denying the divine one, the
[case](../../sources/12-gregory/case.json) goes further. On these
terms Gregory and Leo agree that the Word suffered in humanity,
but only Gregory’s fragment denies suffering in divinity. If we
read Leo’s contrast as excluding divine suffering, even that
difference disappears.

The distinction between a passage and its explanation matters
even within a single edition. In [Gregory, Oration 30 §1, pp. 108–109](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L116-L160),
Gregory distinguishes kinds of predication. The explanation in
terms of divine person and assumed nature at line 152 belongs to
the edition’s footnote. The oration is a separate work
(reader key `oration-30`, Mason 1899, [Open Greek and Latin](https://github.com/OpenGreekAndLatin/First1KGreek/blob/07e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
It supplies no grant here. Only local records and XML were consulted.

## Which pairs disappear?

[Witnesses](witnesses.md) asks which texts distinguish readings,
while [Silent pairs](silent-pairs.md) compares whole answer lists.
For Leo and Gregory we can locate the loss in a single entry
in each list. If each cell of a table gives one document’s
verdict on one unsigned formula, which **unequal answers become
equal** when we ask the same yes/no question of every cell?

Casaubon records two bits of evidence. The first tells us whether
the claim follows, the second whether its signed opposite follows.
That gives OPEN (`.`) 00, OPPOSED (`-`) 01, SUPPORTED (`+`) 10 and
BOTH (`B`) 11. On divine suffering Leo and Gregory share the first
zero. Only Gregory has a one in the second place, for a signed
denial requires a derivation of its own. Even a constructive proof
that the affirmation has no derivation is distinct from such a
denial. OPEN means that neither sign follows from the selected
fragment under the given rules.

The seven phrases admit 16 reading positions, but the two nature
phrases share three formulas. That leaves 13 distinct questions
for each of the 22 document keys. Each document stands alone with
all its grants, no readings and no local commitments. Since the
formulas are explicit, no reading move is needed. Of the 286 cells
the table lists all those in which either sign follows. Every key
omitted from a row is OPEN on that question.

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

In the last row Gregory appears among the opponents and Leo goes
unlisted. A reader who records only whether the claim follows
writes no for both. Since this code says yes on `+B` (SUPPORTED
or BOTH), it loses exactly two kinds of pair, `.` with `-` and
`+` with `B`. Only the first can occur here, since no document
yet supplies both signs.

Even a single document affords an example. In
[case 07](../../sources/07-wills/dialogue.txt) A and B deliberately
share `681` to hold the evidence fixed while they read “one will”
differently. Before A chooses a sense, AMBIGUOUS diagnoses the
missing reading. Once A counts natural wills, the council’s count
of two excludes one (OPPOSED), whereas B’s question about one
personal will stays OPEN. These two cells are all it takes to lose
a distinction. Only when B adds `2014` does the personal answer
become SUPPORTED. What would the same reader miss if a speaker
denied a claim the document supports?

## One hypothetical denial at a time

In each trial A denies the same claim Q in a separate session
with each document. The 13 choices of Q yield 286 one-move
interventions, including redundant denials. Among the 3,718
resulting cells the only change is to set the second bit of Q to
one wherever it was zero. Even `!fusion`, a premise of `united`,
yields no new affirmation here.

Across the trials each original cell is targeted once. We begin
with 247 open, 21 opposed and 18 supported cells. Under denial
all 247 open cells become opposed, while the 21 already opposed
stay so. The change in the supported cells escapes a reader who
records only affirmation. All **18 become clashes with affirmation
unchanged**.

How many differences disappear depends on which cells we compare.
Within a table, Any includes all 40,755 unordered pairs of cells.
Restricting the comparison to documents in the same row leaves
3,003 pairs under Fixed question. Same phrase instead compares
readings within a document, giving 11 pairs per key (242, counting
both phrasings). Shipped refers to the original table and Trial
sums the counts within the 13 denial tables. No premises are pooled.

Adding the first two loss columns gives the cost of recording
affirmation alone. Strict yes counts the losses if only SUPPORTED
receives a yes. To find the minimum we compare all seven nonconstant
binary codes up to reversal on the same pairs. Since interchanging
yes and no preserves every equality, the last column gives the
winning yes sets with OPEN fixed at no.

| Evidence | Pairs | OPEN vs OPPOSED | SUPPORTED vs BOTH | Strict yes loss | Minimum loss | Best yes sets |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Shipped | Any | 5187 | 0 | 5187 | 378 | `+-, +-B` |
| Shipped | Fixed question | 391 | 0 | 391 | 0 | `+-, +-B` |
| Shipped | Same phrase | 14 | 0 | 14 | 7 | `-, -B` |
| Trial | Any | 118542 | 260 | 123366 | 9620 | `+-B` |
| Trial | Fixed question | 4692 | 0 | 5024 | 0 | `+-` |
| Trial | Same phrase | 562 | 0 | 589 | 84 | `-` |

## Why one bit sometimes works

Why does the minimum fall to zero twice for Fixed question?
In the shipped table no question draws an affirmation from one
document and a denial from another. Wherever verdicts differ in a
row, OPEN faces either SUPPORTED or OPPOSED. Asking whether *any*
evidence exists therefore works as well as asking whether **exactly
one sign** follows.

A common denial breaks the tie. When A denies a claim that some
documents affirm, the formerly open cells in that row become
OPPOSED and the supported cells become BOTH. Asking whether there
is any evidence now gives yes throughout the row, losing 332
OPPOSED versus BOTH differences across the trials. Of those two
verdicts, only OPPOSED carries exactly one sign.

These three contrasts leave no further choice. To distinguish OPEN
from each single sign we must give SUPPORTED and OPPOSED the same
bit, opposite OPEN. To distinguish OPPOSED from BOTH we must then
give BOTH the bit we gave OPEN. Up to reversal this determines the
code. It preserves every difference within a row at the price of
forgetting polarity.

The price becomes apparent when we compare the human and divine
readings of “God suffered”. Leo gives SUPPORTED and OPEN, while
Nestorius gives OPEN and OPPOSED. Gregory completes the triangle
with SUPPORTED and OPPOSED. Since each verdict must be distinguished
from both others, we need three labels. Even if we keep to the
human question, leaving Leo unchallenged while denying human
suffering at `Nestorius` puts SUPPORTED opposite OPPOSED. The
winning code gives yes to both.

What does a reader who keeps only the affirmation miss in Leo’s
own case? In this shortest intervention A denies the human event
once, asking about suffering in divinity on either side of the
move as a control.

```text
use Leo28
A ? suffered(word,human)
A ? suffered(word,divine)
A - suffered(word,human)
A ? suffered(word,human)
A ? suffered(word,divine)
```

The commitment line can mislead. OPPOSED is the verdict on A’s
proposed denial **before** it enters the record. Since Leo’s
evidence for the human event survives the move, the human verdict
changes from SUPPORTED to BOTH while the divine answer stays OPEN.
The clash belongs to the trial. A record of affirmation alone
still says yes.

Under the same denial, the count of two natural wills in `681`
remains SUPPORTED. Paired with the new human verdict in Leo’s
session, it accounts for one of the 260 SUPPORTED versus BOTH
differences under Any. Fixed question excludes the pair because
we have compared suffering with a count of wills. But a count
poses a difficulty even when we keep the question fixed. Asserting
one number can settle a question about another.

## What changes when A asserts two personal wills?

The [local mapping](../../sources/07-wills/case.json) of the
[*Exposition* of Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, natural volitions and action) counts two natural wills.
Does the agreement of those wills settle the personal count?
The [source note](../../sources/07-wills/README.md) finds the
explicit count of one personal will in [Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`). Reading that count back into `681` would bring the
fragments into agreement on both personal questions before A
spoke. As we read them here, only Cairo gives A a rival count to
challenge. The comparison rests on local records alone. The linked
editions were unconsulted.

Where B added Cairo to the council in the original exchange, A
now considers the two documents in **separate sessions**. Each
begins with the named document alone, no readings and no local
commitments. A asserts two personal wills in both sessions,
with the explicit formulas keeping the personal reading fixed.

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

Why does Cairo yield BOTH twice? In `2014` the document supplies one
personal will and A supplies two. By [exact-count exclusion](../../casaubon/corpus.py#L94-L100)
each count rules out the other. So when we ask about one, the
affirmation comes from Cairo and the denial follows from A’s
assertion. When we ask about two, A affirms the count and Cairo
supplies the grounds for denying it. Both arguments survive.
In `681`, by contrast, A alone supplies a personal count, leaving
one OPPOSED and two SUPPORTED.

The commitment line first reports the prior verdict on two,
then in `2014` reports both new clashes. The last two queries
give the verdicts after A’s move. Across either row we can now
distinguish the documents simply by asking whether the evidence
conflicts. Down the council’s column that question gives the
same answer twice, although the sign reverses.

### Does the same bit still work?

A common denial affected only its target. How far does an
assertion reach? Comparing everything that follows after A’s
move with the document’s original closure lets us count new signs
even on questions we never asked. Of the 286 positive moves,
18 repeat an affirmation already derivable. The remaining 268
add the asserted sign directly. Each further consequence counts
once per trial in which it arises.

| Move | New direct signs | Exact-count denials among the 13 questions | Exact-count denials outside them | Other rules |
| --- | ---: | ---: | ---: | ---: |
| Denial | 265 | 0 | 0 | 0 |
| Assertion | 268 | 166 | 197 | 0 |

Exact-count exclusion accounts for every further consequence.
More of the resulting denials fall outside the comparison than
within it. Asserting two personal wills, for instance, also
excludes three, a count absent from the question list. Within
that list the 13 positive tables contain 2,808 OPEN, 408 OPPOSED,
471 SUPPORTED and 31 BOTH cells.

Could the assertions alone force the same choice of code? We again
keep A’s hypothetical commitment fixed across documents. Each
of the 13 assertion tables gives us 231 unordered document pairs
for each of 13 questions, or 39,039 comparisons in all. The last
row adds the losses from the denial tables, bringing the number of
comparisons to 78,078. Each entry counts unequal verdicts that receive
the same bit under the indicated yes set, with OPEN always coded no.

| Yes set | `+` | `-` | `B` | `+-` | `+B` | `-B` | `+-B` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Assertions alone | 4692 | 4185 | 8296 | 0 | 4893 | 3984 | 581 |
| Lost pairs | 9716 | 8169 | 16972 | 0 | 9585 | 8300 | 913 |

The combined totals alone cannot tell us whether the assertions
rule out every rival, since the denials already do so. What forces
the choice in the first row is the range of contrasts. OPEN faces
both OPPOSED (4,502 times) and SUPPORTED (3,794 times). The two
personal questions show how BOTH can also face either single
sign. Asking about two contributes one of the 391 SUPPORTED
versus BOTH pairs,
while asking about one contributes one of the 190 OPPOSED versus
BOTH pairs. A record of any evidence loses all 581.

This is an instance of the [criterion for separating alternatives](../../agda/Manifestation.agda#L137-L156).
Here the reader knows the intervention and the question. Two
different verdicts possible with that same information must have
different labels. Since each single sign faces both OPEN and BOTH,
the single signs must share one bit value and the other two verdicts
the opposite value. No further contrasts occur, so **exactly one
sign** works and is unique up to reversal.

In the personal example the bit says yes twice for `681` and no
twice for `2014`. Reading across either row, we can tell that the
documents disagree on that count. Reading down the council’s
column, we cannot tell which count `681` supports in the trial.
The two yeses conceal even the fact that its verdicts differ.

## Does one objection per document suffice?

When we compared Leo with Nestorius, only one faced an objection.
Perhaps the code failed because we let Leo go unchallenged.
Here A makes exactly one hypothetical denial in each fresh session.
The target varies while the question about human suffering stays
fixed. Each row gives the three moves alongside the verdict from
the document alone and the answer to the final query.

| Document | Local denial | Query | Baseline | After denial |
| --- | --- | --- | --- | --- |
| `use Leo28` | `A - fusion` | `A ? suffered(word,human)` | SUPPORTED | SUPPORTED |
| `use 681` | `A - fusion` | `A ? suffered(word,human)` | OPEN | OPEN |
| `use Nestorius` | `A - suffered(word,human)` | `A ? suffered(word,human)` | OPEN | OPPOSED |
| `use Gregory101` | `A - suffered(word,human)` | `A ? suffered(word,human)` | SUPPORTED | BOTH |

Denying fusion leaves Leo’s inference by `cross` intact and
supplies neither sign of human suffering in the
[Exposition](../../sources/07-wills/case.json). The same two
starting verdicts recur in reverse order in the last two rows,
where A denies the event itself. [Nestorius's reply](../../sources/04-ephesus/case.json)
denies suffering in divinity. A alone supplies the denial of
human suffering in that session. In Gregory’s case
the denial meets a direct grant of the human event.

All six pairs now differ on one question. Dividing the four
answers two against two loses one pair on each side, while
dividing them one against three loses all three pairs in the
larger group. Even the best code therefore loses **two of six**.
Equal numbers of objections do not suffice.

The four sessions draw on two different trials, so the losses
within each common-denial trial stand unchanged. What gave us
the fourth answer, BOTH, was the decision to count Gregory’s
words as evidence of an event.

### Does capacity alone give the fourth verdict?

The [catalog gloss of Letter 101](../../sources/catalog.json#L175-L190)
describes a capacity to suffer in the flesh. How much of the
fourfold contrast survives if we hesitate to attribute an
actual human passion to the Word on that basis alone?

Only Gregory’s row changes under this hypothetical weakening
of the editorial mapping. Of the [registered grants](../../sources/12-gregory/case.json)
a fresh local context retains `mind(word)`, `requires(intellect)`,
`theotokos(mary)` and `!suffered(word,divine)`, withholding only
`suffered(word,human)`. Loading `Gregory101` itself would restore
the event grant. The trial introduces no reading or predicate
for capacity.

| Gregory's premises | Baseline | After `A - suffered(word,human)` | Distinct final verdicts across four sessions |
| --- | --- | --- | ---: |
| Registered grants | SUPPORTED | BOTH | 4 |
| Human event withheld | OPEN | OPPOSED | 3 |

Neither `cross` nor `passion` can recover the event from the
retained grants. The human question therefore stays OPEN until A
denies the event. At that point Gregory’s answer coincides with
Nestorius’s. Whether the letter warrants the step from capacity
to event remains a textual question.

On divine suffering, a record of affirmation alone made Leo’s
silence indistinguishable from Gregory’s denial. Recording whether
exactly one sign follows recovers that difference and every other
difference on a common question within each trial. Once the
objections vary, matching bits no longer guarantee matching
verdicts. On human suffering, what we grant Gregory determines
whether there is a difference from Nestorius to lose.

## Reproduction and scope

```sh
python3.12 -B -m unittest tests.test_research_translation_loss
```

The [test](../../tests/test_research_translation_loss.py) compares
forward closure with backward search over the same grants and
acyclic rules. For each denial table A makes the move `A - Q`
after each `use`, holding Q fixed across documents. The assertion
tables use the corresponding positive move. The finite Python
calculation exhausts the indicated pairs and codes without early
stopping.

Removing the two divine queries from the Leo transcript preserves
the change in the human verdict. Removing the one commitment
eliminates it. For each personal count the comparison survives
with just the `use`, the assertion and the relevant final query
in each session. Deleting the assertion restores the baseline.

[Agda's transcript certificates](../../agda/Sessions.agda#L819-L908)
cover the original wills judgments. A separate disposable Agda
check covered the six judgments emitted for the Leo block,
including the pre-commitment and clash reports. A disposable
`PersonalTrials` module checked the 12 judgments emitted for the
two personal-will transcripts (five for `681`, seven for `2014`).

Agda checks verdicts in the emitted contexts, while the enumeration
of tables, pairs and codes rests on the Python computation. Neither
check settles the historical readings. Other formulas and sequences
of commitments lie outside this comparison.
