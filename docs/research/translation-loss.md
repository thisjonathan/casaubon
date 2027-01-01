# Can one bit preserve a disagreement?

[Investigations](README.md) · [Typed readings](../language.md) · [Executable tables](../../tests/test_research_translation_loss.py)

Does Leo say that the Son of God suffered in his divinity? A reader
of his letter to Flavian writes *no*. Beside Gregory of Nazianzus’s
letter to Cledonius she writes the same answer. Her notes leave a
second question unanswered. **Does either passage deny that the Son
suffered in his divinity?** On the readings we examine, Gregory
denies it and Leo leaves the matter open.

Even readers who agree about both passages can lose this difference
when they shorten each verdict to a yes or no, or *bit*. Suppose
our reader wants to know where the verdicts differ. She can keep
her short notes if she changes what she records. **Is there an
argument on just one side of the question?** For Leo she writes
*no*, since she finds grounds for neither answer. For Gregory she
writes *yes*, since she finds grounds for denial alone. The *yes*
by itself cannot tell her which side has the argument.

Why should that question work beyond these two letters? We first
look at which verdicts occur together when we put the same question
to different fragments. Then we see what happens when a reader
adds the same hypothetical denial or assertion to each fragment
in turn. For the passages and questions studied here, the same bit
preserves every difference in each such comparison. Changing the
question or the objection from one fragment to the next can hide
even a direct opposition.

## What the reader records

In [Leo, Letter 28 to Flavian, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
the [catalog](../../sources/catalog.json#L146-L155) gives *Filius Dei
crucifixus dicitur ac sepultus*. The Son of God *is said* to have
been crucified and buried. If *dicitur* merely reports what others
say, the passage leaves suffering in both humanity and divinity
open. On the [local reading](../../sources/04-ephesus/README.md),
Leo attributes the crucifixion to the Son, whom we identify with
the Word. We take the contrast that follows to locate the
crucifixion in his humanity. We stop short of taking it to
exclude suffering in his divinity.

A *grant* is a premise the editor takes a passage to supply.
Leo’s fragment, `Leo28`, has just one, `crucified(word,human)`.
The rule `cross` lets us infer suffering from crucifixion in
the same respect. We can therefore affirm that the Word suffered
in his humanity. Neither the grant nor the rule settles whether
he suffered in his divinity.

For `Gregory101`, [Letter 101, contrast of flesh and divinity](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
the [catalog](../../sources/catalog.json#L175-L190) gives *παθητὸν σαρκί,
ἀπαθῆ θεότητι*. The gloss reads “Capable of suffering in flesh,
impassible in divinity.” The [case](../../sources/12-gregory/case.json)
takes impassibility as grounds for denying suffering in divinity.
For the flesh it goes further than the adjective alone warrants.
On our reading of the wider letter, Gregory affirms that the Word
*did* suffer in his humanity. So the two letters agree about what
happened in the flesh.

A reader who takes Leo’s contrast to exclude divine suffering
would find that both letters deny it. On that reading the verdicts
agree even in the full record. On ours, the full record preserves
a difference that disappears when we record only whether each
letter *affirms* divine suffering.

The distinction between a passage and its explanation matters
even within a single edition. In [Gregory, Oration 30 §1, pp. 108–109](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L116-L160),
Gregory distinguishes ways of speaking about Christ. The explanation
in terms of divine person and assumed nature belongs to the edition’s
footnote beginning at line 152. The oration is a separate work
(reader key `oration-30`, Mason 1899, [Open Greek and Latin](https://github.com/OpenGreekAndLatin/First1KGreek/blob/07e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
It supplies no grant here. Only local records and XML were consulted.

## Which pairs disappear?

[Witnesses](witnesses.md) asks which texts distinguish readings,
while [Silent pairs](silent-pairs.md) compares whole answer lists.
Here we shorten each entry in a list. Casaubon looks for two
*signs* of a claim, an affirmation and a denial. It records whether
each follows, in that order. Writing 1 for yes and 0 for no gives
four verdicts.

* OPEN (`.`) 00 means neither follows from this fragment under these rules.
* OPPOSED (`-`) 01 means only the denial follows.
* SUPPORTED (`+`) 10 means only the affirmation follows.
* BOTH (`B`) 11 means each has an argument.

On divine suffering Leo gives 00 and Gregory 01. Even a constructive
proof that we cannot derive the affirmation from Leo’s grant settles
only the first digit. A denial needs an argument of its own.

The seven disputed phrases have 16 readings between them. Since
“one nature” and “one incarnate nature” share three readings, we
have 13 distinct questions for each of 22 documents. Each document
stands alone with all its grants and no commitments by a speaker.
The formulas specify the readings, so no reading move is needed.
Of the 286 entries, the table shows every one for which either
sign follows. A document missing from a row gives OPEN there.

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

In the last row Gregory appears under OPPOSED and Leo goes unlisted.
Keeping only the first digit makes them look alike. In the shorthand
of the tables below, this report gives yes to `+B`, the two verdicts
with evidence for the claim. It merges `.` with `-` and `+` with
`B`. Only the first loss is visible so far because no fragment
gives both signs.

The same loss can hide a change of meaning within one document. In
[case 07](../../sources/07-wills/dialogue.txt) A and B deliberately
share Constantinople III (`681`) so that only the reading of “one
will” changes. The first reply, AMBIGUOUS, tells A to specify what
to count. When A counts natural faculties, the council’s two
rule out exactly one (OPPOSED). B asks whether the person who acts
has one will. The council counts one acting subject, but no rule
takes us from one subject to one personal will. The selected
clauses leave B’s question OPEN.
A record of affirmations alone gives *no* for both readings. B
keeps the personal reading and adds the Cairo agreement (`2014`).
With that additional witness, one personal will becomes SUPPORTED.

## One hypothetical denial at a time

A reader can also miss a disagreement when she writes *yes*.
Suppose A denies that the Word suffered in his humanity. We add
A’s objection to Leo’s fragment without withdrawing Leo’s premise.
The argument from crucifixion still stands, so a reader who records
only whether the event can be affirmed writes *yes* both before
and after the objection. Her second *yes* leaves us unable to tell
whether the affirmation now faces a denial.

We try each of the 13 claims Q in turn, making the same denial
separately with each document. These 286 moves include redundant
denials. Across the 3,718 entries in the resulting tables, the sole
effect is to set the second digit of Q to one. Even denying fusion
(`!fusion`) yields no new affirmation here, though it can help
establish `united`.

Across the trials A targets each original entry once. The 247 OPEN
entries become OPPOSED and the 21 OPPOSED stay so. All **18 SUPPORTED entries
become BOTH**. A reader recording only affirmation misses every
one of these clashes.

The table counts a loss whenever two different verdicts receive
the same answer. *Any* compares all 40,755 unordered pairs of
entries in a table. *Fixed question* keeps just the 3,003 pairs
in the same row, such as Leo and Gregory on divine suffering.
*Same phrase* compares readings within one document, as A and B
did with “one will”. There are 11 such pairs per document, 242
in all, counting both nature phrases. *Shipped* uses the original
table. *Trial* adds the counts made separately within each of
the 13 denial tables. We never pool the documents’ premises.

Adding the first two loss columns gives the cost of keeping only
affirmation (`+B`). *Strict yes* gives yes only to SUPPORTED (`+`).
To find the minimum we try all seven ways to give yes to at least
one verdict while keeping OPEN at no. Reversing every yes and no
would leave the same pairs tied.

| Evidence | Pairs | OPEN vs OPPOSED | SUPPORTED vs BOTH | Strict yes loss | Minimum loss | Best yes sets |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Shipped | Any | 5187 | 0 | 5187 | 378 | `+-, +-B` |
| Shipped | Fixed question | 391 | 0 | 391 | 0 | `+-, +-B` |
| Shipped | Same phrase | 14 | 0 | 14 | 7 | `-, -B` |
| Trial | Any | 118542 | 260 | 123366 | 9620 | `+-B` |
| Trial | Fixed question | 4692 | 0 | 5024 | 0 | `+-` |
| Trial | Same phrase | 562 | 0 | 589 | 84 | `-` |

## Why one bit sometimes works

Only *Fixed question* reaches zero loss. The reason is easiest
to see in the last two rows of the original table. On suffering
in humanity, some fragments affirm the event and the rest leave
it open. On suffering in divinity, some deny it and the rest leave
it open. The same pattern holds throughout the table. No single
question draws an affirmation from one document and a denial
from another. So far, asking whether **any** sign follows (`+-B`)
works as well as asking whether **exactly one** follows (`+-`).

Suppose we add A’s denial of human suffering to each of two
fragments, Leo’s letter and the reply of Nestorius to Cyril.
Leo’s argument from the cross gives us an affirmation alongside
A’s denial (BOTH). Nestorius denies suffering in *divinity*
but leaves human suffering open. On the human question A’s denial
stands alone (OPPOSED). Asking whether *any* sign follows gives
yes in both sessions. Asking whether *exactly one* follows gives
yes only in the session with Nestorius. Across the trials the
first question misses 332 such differences.

These comparisons also explain why only one choice works if we
use the same rule for every entry. Suppose OPEN receives a no.
To distinguish Leo from Nestorius on human suffering before the
objection, SUPPORTED must receive a yes. To distinguish Leo from
Gregory on divine suffering, OPPOSED must also receive a yes.
After the common objection we must distinguish BOTH from OPPOSED,
so BOTH must receive a no. This fixes all four answers up to
reversal. It suffices because the denial leaves every other row
unchanged and only OPPOSED and BOTH can occur in the row it targets.

If we compare two readings of a phrase within one document,
that same yes can hide outright opposition.
For “God suffered”, in the order humanity then divinity, Leo gives
SUPPORTED and OPEN, Nestorius OPEN and OPPOSED, and Gregory
SUPPORTED and OPPOSED. Each verdict must be distinguished from
both others, so we need three labels. Even on the human question
alone, if A denies the event at `Nestorius` but leaves Leo
unchallenged, the two sessions give OPPOSED and SUPPORTED.
Both receive a yes.

Leo also shows why the comparison marked *Any* loses distinctions.
In the exchange below, `use` selects the fragment, `?` asks a
question, and `-` adds a denial. One denial of the human event is
the shortest intervention that produces a clash. Asking about
divinity before and after the move gives us a control.

```text
use Leo28
A ? suffered(word,human)
A ? suffered(word,divine)
A - suffered(word,human)
A ? suffered(word,human)
A ? suffered(word,divine)
```

The denial line first reports OPPOSED because it tests A’s proposed
denial **before** adding it. Leo’s argument from crucifixion survives
the move, so the human verdict changes from SUPPORTED to BOTH while
the divine answer stays OPEN. The clash belongs to the trial.

Under the same denial, two natural wills remain SUPPORTED at `681`.
A report of affirmation alone gives yes both there and in Leo’s
new clash. This is one of the 260 SUPPORTED versus BOTH pairs under
*Any*. None qualifies under *Fixed question*, since the clash occurs
on the very claim A denies and no document can then give SUPPORTED
on that claim. The zero in the *Same phrase* row has a different
explanation. In the original table no document supports two
readings of the same phrase, so when one becomes BOTH there is
no SUPPORTED reading of that phrase left to compare it with.

The argument so far relies on a denial changing at most one row.
An assertion can reach further. Asserting one number can settle a
question about another.

## What changes when A asserts two personal wills?

The [local mapping](../../sources/07-wills/case.json) of the
[*Exposition* of Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, natural volitions and action) counts two natural wills.
The human will follows the divine. Does their agreement imply
one personal will? The [source note](../../sources/07-wills/README.md)
finds that count explicit in [Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`). Reading it back into the council would make the two
fragments agree on both personal counts before A spoke. On the
local evidence used here, only Cairo supplies a count for A to
challenge. The linked editions were unconsulted.

In case 07 B added Cairo to the council. Here A starts **separate
sessions**, each with one document alone, no readings, and no local
commitments. The formulas keep the personal sense fixed as A asks
about one and two before and after asserting two (`+`).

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

Cairo supplies one personal will and A supplies two. By
[exact-count exclusion](../../casaubon/corpus.py#L94-L100)
each count rules out the other. The two entries marked BOTH
therefore have their grounds reversed. For one, Cairo supplies
the affirmation and A the grounds for denial. For two, A supplies
the affirmation and Cairo the grounds for denial. The assertion
line reports the prior verdict on two, then both new clashes at
`2014`. The last two queries show the results after the move.

At `681` A alone supplies a personal count, supporting two and
ruling out one. After the move, asking whether the evidence conflicts
would distinguish the documents on either count. So would asking
whether exactly one sign follows. The latter gives yes twice for
`681` and no twice for `2014`. Reading down the council’s column,
we lose even the fact that its verdicts differ.

### Does the same bit still work?

The second clash at Cairo gives us a reason to check how far
each assertion reaches. We compare the document’s *closure*, all
the signs its grants and the rules yield, before and after A’s
move. This includes consequences outside the 13 questions. Of
286 assertions, 18 repeat an affirmation already derivable and
268 add it directly. We count each further consequence once per
trial in which it arises.

| Move | New direct signs | Exact-count denials among the 13 questions | Exact-count denials outside them | Other rules |
| --- | ---: | ---: | ---: | ---: |
| Denial | 265 | 0 | 0 | 0 |
| Assertion | 268 | 166 | 197 | 0 |

Exact-count exclusion accounts for every further consequence.
More of the resulting denials fall outside the comparison than
within it. Asserting two personal wills, for instance, also
excludes three, a count absent from the question list. Within
that list the 13 positive tables contain 2,808 OPEN, 408 OPPOSED,
471 SUPPORTED, and 31 BOTH cells.

The denials already rule out every rival to `+-`, so the combined
losses in the last row cannot tell us whether assertions alone
force the same choice. For that we need the first row. Each of
13 assertion tables compares 231 pairs of documents on each of
13 questions, giving 39,039 comparisons. Adding the denial tables
brings the total to 78,078. Each column lists the verdicts that
receive a yes and counts the differences that disappear.

| Yes set | `+` | `-` | `B` | `+-` | `+B` | `-B` | `+-B` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Assertions alone | 4692 | 4185 | 8296 | 0 | 4893 | 3984 | 581 |
| Lost pairs | 9716 | 8169 | 16972 | 0 | 9585 | 8300 | 913 |

The personal counts illustrate both kinds of clash that a report
of *any evidence* misses. Asking about two personal wills gives us
one of the 391 SUPPORTED versus BOTH pairs. Asking about a single
personal will gives us one of the 190 OPPOSED versus BOTH pairs.
These two kinds of pair account for all 581 losses under `+-B`.
The only other differences pit OPEN against OPPOSED (4,502 times)
or SUPPORTED (3,794 times).

These four contrasts give an instance of the
[criterion for separating alternatives](../../agda/Manifestation.agda#L137-L156).
Once the reader knows the question and A’s move, different verdicts
possible under those conditions must receive different labels.
With OPEN set to no, its contrasts force a yes for each single
sign. Their contrasts with BOTH then force a no for BOTH. Since
no other contrasts occur, **exactly one sign** works for assertions
alone and is unique up to reversal.

## Does one objection per document suffice?

When A denied human suffering only in the session with Nestorius,
the report gave the same answer for A’s denial there and Leo’s
affirmation in the unchallenged fragment. Would the report work
if every document faced one objection?
In each fresh session A makes one denial and asks about suffering
in humanity. This time A denies fusion in the first two sessions
and human suffering in the other two. The baseline gives the verdict
from the document alone.

| Document | Local denial | Query | Baseline | After denial |
| --- | --- | --- | --- | --- |
| `use Leo28` | `A - fusion` | `A ? suffered(word,human)` | SUPPORTED | SUPPORTED |
| `use 681` | `A - fusion` | `A ? suffered(word,human)` | OPEN | OPEN |
| `use Nestorius` | `A - suffered(word,human)` | `A ? suffered(word,human)` | OPEN | OPPOSED |
| `use Gregory101` | `A - suffered(word,human)` | `A ? suffered(word,human)` | SUPPORTED | BOTH |

Both groups start with one SUPPORTED and one OPEN. Denying
fusion leaves Leo’s inference by `cross` intact and supplies
neither sign of human suffering in the
[Exposition](../../sources/07-wills/case.json). Denying the event
itself changes both answers in the second group.
[Nestorius's reply](../../sources/04-ephesus/case.json) denies
suffering in divinity but leaves human suffering open, so A alone
supplies the denial in humanity. In Gregory’s case the same
objection meets a direct affirmation.

With all four verdicts present, every one of the six pairs differs.
A report that divides the four two against two loses one pair on
each side. A division of one against three loses all three pairs
in the larger group. Even the best report loses **two of six**.
The two losses under `+-` come from comparing across trials.
Leo ties with Nestorius and the council with Gregory. Within each
trial the same report still preserves every difference on this
question.

### Does capacity alone give the fourth verdict?

The clash in Gregory’s row depends on what we take the wider
letter to establish.
The [catalog gloss of Letter 101](../../sources/catalog.json#L175-L190)
describes a capacity to suffer in the flesh. What happens to the
comparison if we accept that description but withhold the claim
that the Word *did* suffer?

We change only Gregory’s row. A fresh local context keeps four
[registered grants](../../sources/12-gregory/case.json),
`mind(word)`, `requires(intellect)`, `theotokos(mary)`, and
`!suffered(word,divine)`. Loading `Gregory101` itself would restore
the one grant withheld, `suffered(word,human)`. We introduce no
new reading or predicate for capacity.

| Gregory's premises | Baseline | After `A - suffered(word,human)` | Distinct final verdicts across four sessions |
| --- | --- | --- | ---: |
| Registered grants | SUPPORTED | BOTH | 4 |
| Human event withheld | OPEN | OPPOSED | 3 |

Without a crucifixion premise, `cross` cannot recover the event.
The other route, `passion`, needs evidence that the child suffered
and that the child is the Word. Neither premise is among the four.
The human question stays OPEN until A denies the event, when
Gregory’s verdict coincides with Nestorius’s.

For Leo and Gregory on divine suffering, the difference between
silence and denial survived until our reader wrote *no* twice.
She could preserve it by asking whether exactly one sign follows.
Here even the full verdicts coincide. To recover a difference
between Gregory and Nestorius on human suffering, she would need
grounds in the letter for passing from capacity to event.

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
with just the `use`, the assertion, and the relevant final query
in each session. Deleting the assertion restores the baseline.

[Agda's transcript certificates](../../agda/Sessions.agda#L819-L908)
cover the original wills judgments. A separate disposable Agda
check covered the six judgments emitted for the Leo block,
including the pre-commitment and clash reports. A disposable
`PersonalTrials` module checked the 12 judgments emitted for the
two personal-will transcripts (five for `681`, seven for `2014`).

Agda checks verdicts in the emitted contexts, while the enumeration
of tables, pairs, and codes rests on the Python computation. Neither
check settles the historical readings. Other formulas and sequences
of commitments lie outside this comparison.
