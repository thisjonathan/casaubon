# How many wrong verdicts can obscure the identity of a reading?

[Investigations](README.md) · [Typed phrases](../language.md) · [Executable check](../../tests/test_inquiry_error_correction.py)

Constantinople III counts two natural wills in Christ. The Cairo
agreement can affirm that count and still speak of one personal will.
Suppose we inherit a reader’s notes on “one will”, with a verdict beside
each fragment but no indication of what the reader was counting.
If the copyist made one mistake, can we recover the lost label,
*natural* or *personal*?

[Which witnesses distinguish the readings?](witnesses.md) found five
documents that distinguish every pair of readings of the same phrase
even if one document goes missing. Yet all 22 fragments together
cannot guarantee recovery of this label after one unmarked mistake.
Recording each fragment’s verdict on two wills as well lets us correct
one wrong answer. If a single mistake can spoil both answers beside
one document, the same notes can leave us in doubt.

## Two ways to get the same record

The [case 07 summaries](../../sources/07-wills/README.md) describe
the human will as following the divine. If we took their agreement
itself to settle the personal count, the council would already have
answered the question that Cairo makes explicit. The local
[mapping](../../sources/07-wills/case.json) keeps agreement and number
distinct. It assigns the same count of two natural wills to
[Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, *Exposition*, natural volitions and action) and
[Cairo](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`, §8, p. 5). An exact count of two excludes one
on that same axis. Only Cairo supplies a count of one
for the will of the acting subject. The links identify the sources.
Only the local records were consulted.

In the [original dialogue](../../sources/07-wills/dialogue.txt), A and B
begin without chosen senses or local claims. They share the council
so that we can hear the effect of changing the question before anyone
adds evidence. These eight moves retain the four questions about
“one will” in order.

```text
use 681
A ? one will
A read will natural
A ? one will
B read will personal
B ? one will
B uses 2014
B ? one will
```

The first question is AMBIGUOUS until A specifies a natural faculty.
That reading gives OPPOSED. B’s choice of a personal will gives OPEN
on the very same evidence, since the selected clauses settle neither
side of the personal question. Both speakers keep `681`, but only B
adds `2014`. With that addition B’s answer becomes SUPPORTED.

In the reader’s notes, by contrast, each document has a separate
entry. Where B could draw on both sources, the entry for Cairo
records what that agreement alone supplies. In the order `681`,
`2014`, the natural reading gives
**(OPPOSED, OPPOSED)** and the personal reading **(OPEN, SUPPORTED)**.
The other twenty entries agree across readings.

A copy that reads **(OPPOSED, SUPPORTED)** therefore gives us a reason
to suspect an error and two equally good places to look for it. If the
reader counted natural faculties, the copyist got Cairo wrong. If the
reader counted personal wills, the mistake lies at the council. The
other possible collision, **(OPEN, OPPOSED)**, exchanges their roles.
A blank at either document would have left the other decisive. Here we
can detect the mistake but cannot tell which entry to correct.

## How far apart are the readings?

What matters in those twenty matching entries is that either reader
could have written them. For each registered English phrase we hold
the reader’s choice of meaning fixed across documents. Each fragment
supplies a set of premises, or grants, from which the rules give all
its signed consequences. The reader records just the answer to the
chosen claim. SUPPORTED means that only the affirmation follows,
OPPOSED that only the denial follows, BOTH that both follow and OPEN
that neither follows in this fragment. A signed denial can itself be
a premise or a conclusion. An OPEN entry is a complete observation
and counts just as much as OPPOSED when the two readings differ.
AMBIGUOUS arises before the reader has chosen a claim.

The Hamming distance between two records counts the keys at which
their answers differ. For a phrase with three readings, the closest
pair sets the limit on recovery even if the third reading is easy to
recognize. The table gives every distance in reading order
(first–second, first–third, second–third where applicable). The last
two columns give separate guarantees for arbitrary substitutions
whose locations are unknown and for erasures whose locations we know.

| Phrase | Readings | Distances | Minimum | Correctable errors | Tolerable erasures |
| --- | --- | --- | --- | --- | --- |
| one hypostasis | essence, person | 4 | 4 | 1 | 3 |
| three hypostases | essence, person | 4 | 4 | 1 | 3 |
| one will | natural, personal | 2 | 2 | 0 | 1 |
| two wills | natural, personal | 2 | 2 | 0 | 1 |
| one nature | union, fusion, number | 4, 4, 3 | 3 | 1 | 2 |
| one incarnate nature | union, fusion, number | 4, 4, 3 | 3 | 1 | 2 |
| god suffered | flesh, divinity | 7 | 7 | 3 | 6 |

Both will phrases survive one erasure and neither allows us to
correct even one error with certainty. The two nature phrases show
what one more difference buys us. Although fusion and number differ
at only three keys, a copyist who alters one answer leaves at least
two of those three pointing to the original reading.

**Why the bounds are sharp.** At each place where two originals
differ, a common copy must disagree with at least one of them. If
each original could yield that copy after at most *t* changes, the
originals could differ in at most *2t* places. A minimum distance *d*
therefore guarantees correction while *2t < d*. At the first failing
bound, a copy that divides the differing positions of a closest pair
as evenly as possible between their answers lies within budget of
both. For a known erasure to obscure the distinction, every difference
must disappear. Erasing exactly those *d* positions suffices.

## Does recording both will questions help?

The identical distances for the two will phrases might suggest
that little is gained by adding “two wills”. Yet both questions share the
same [`will` key](../../casaubon/dialogue.py#L53-L57). A reader who
fixes one sense for both counts throughout the collection leaves us
one label to recover from two sets of answers. Choosing afresh for
each question would leave two labels to recover.

In the order **(one will, two wills)**, the natural reading gives
(OPPOSED, SUPPORTED) at both `681` and `2014`. On the personal reading
we find (OPEN, OPEN) at `681` and (SUPPORTED, OPPOSED) at `2014`
because Cairo’s count of one personal will excludes two on that axis.
Each of the other twenty fragments gives (OPEN, OPEN) under either
reading. The same two documents now distinguish the senses twice over.

**One wrong answer.** The two records of 44 answers differ in 4 positions.
Even after one substitution, at least three of those four answers agree
with the original and at most one agrees with its rival. The correction
radius, the largest number of errors we can always correct, is
**one answer**. The three alternatives at each position, including
BOTH, give 132 substitutions per reading without a collision.

**One wrong document pair.** Suppose instead that the copyist entered
both answers for a document together and could have copied the whole
pair from the wrong reading. Now the two records of 22 blocks differ
in 2 positions. Allowing any of the 15 alternative pairs at each
position gives 330 substitutions per reading. Exactly two copies fit
both readings after one such error. The other twenty pairs agree with
both originals in each copy.

* `681` (OPEN, OPEN) and `2014` (OPPOSED, SUPPORTED)
* `681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED)

The first copy combines the personal answers for the council with
the natural answers for Cairo. Either the natural reader’s copy went
wrong at the council or the personal reader’s at Cairo. The second copy reverses the
assignments. The correction radius is **zero blocks**. Each of these
same copies differs from either original by two individual answers,
which also shows why correction of individual answers stops at one.

**What if the copyist marked the damaged pair?** In the second copy
a mark at `681` leaves Cairo’s (SUPPORTED, OPPOSED) intact and identifies
the personal reading. A mark at `2014` leaves the council’s (OPPOSED,
SUPPORTED) intact and identifies the natural reading. All 22
single-block erasures leave at least one of these two witnesses.
Asking a second question doubles the number of distinguishing answers
without adding a third distinguishing document.

## What does one Latin clause contribute?

For both nature phrases we do have a third document. Alongside `681`
and `2014`, only `Vincent14` distinguishes fusion from an exact count
of one. What qualifies Vincent as a witness here is a description of
union in a passage that leaves the number of natures undecided.

In the analogy of soul and flesh in Vincent of Lérins,
[*Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html),
the [catalog excerpt](../../sources/catalog.json#L286-L300) from
The Latin Library reads *uniendo se homini, non confundendo*. The
local gloss gives “without confusion”. The [editorial decision](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
to take this as a denial of fusion supplies the grant `!fusion`.
Hence fusion is OPPOSED where the count is OPEN.

A reader might accept Vincent’s account of how the Word unites
himself to humanity while declining to equate the denial of confusion
with the technical denial of fusion. In a hypothetical mapping that
retains only `union` and `!changed`, both questions are OPEN. The three
distances become **3, 4, 2**, leaving both nature phrases vulnerable
to a one-error collision on the very same two keys as the wills.
The change in what we can recover occurs before the copyist has made
a single mistake. It tells us nothing about how often mistakes occur.

## Which withdrawals reduce the correction radius?

At Vincent the vulnerability turns on *non confundendo* in particular.
`Vincent14` without `!changed` gives exactly the original answers for
all 16 readings. A reader inquiring about change would have reason to
care about that denial, but none of these readings needs it. By
contrast, the denial of fusion directly answers one of our questions.

Across the collection, **seven** of 114 single withdrawals reduce the
guarantee of correction. Each represents a separate hypothetical
decision to withhold one signed grant at one key. All 22 keys, the
remaining grants, the readings and the rules stay fixed. Since each
fragment yields its own consequences, only the answers at that key
can change. The evidence throughout is the local mapping in each
case. No passage has been emended or external edition consulted.

### When do fusion and number become confusable?

“One nature” and “one incarnate nature” share all three readings.
For each phrase the original distances are 4, 4, 3 in the order
union–fusion, union–number, fusion–number. The three withdrawals that
cost us a witness to the last distinction have different effects on
the first two. In each trial the minimum falls from 3 to 2 and the
radius from 1 to 0.

* `Vincent14` without `!fusion` gives 3, 4, 2.
* `681` without `count(natures,two)` gives 4, 3, 2.
* `2014` without `!fusion` gives 3, 3, 2.

The difference between the last two rows comes from the grounds
on which the [Exposition following the five synods and Cairo §§4–5](../../sources/07-wills/case.json)
distinguish fusion from number. At `681` the count of two excludes one
while fusion remains OPEN. At `2014` fusion is OPPOSED while the count
remains OPEN. Cairo’s denial of fusion also works together with `union`
and `!divided` in [the rule for `united`](../../casaubon/corpus.py#L74-L75).
Withholding `!fusion` there costs the union reading its support as
well, which is why all three distances fall in the Cairo trial.

Those opposite grounds for denial make it easy to see how a copy can
mislead once Vincent’s denial is withheld. Suppose `681` and `2014` both read OPPOSED
and the twenty common answers are copied faithfully. The fusion
reading requires one correction at `681`, the numerical reading one
at `2014`. Neither can be preferred on distance alone.

A withdrawal can even *increase* separation when two denials occur
together. In the [final confession at `451`](../../sources/05-chalcedon/README.md),
fusion and number are both OPPOSED. Withholding `count(natures,two)`
leaves the denial of fusion intact while the count of one becomes
OPEN. For both phrases the minimum rises from 3 to 4 as this new
difference appears, but the radius stays at 1. Two errors can still
split four differences evenly.

### Why does Leo’s crucifixion grant matter more than Cyril’s?

For “God suffered” the Word remains the subject. The two readings
ask whether he suffered in the flesh or in his divinity.
We can therefore distinguish them either by evidence against
divine suffering or by evidence for suffering in the flesh. Across
the four withdrawals that weaken the guarantee for this single pair,
the minimum falls from 7 to 6 and the radius from 3 to 2.

* `Nestorius` without `!suffered(word,divine)` gives 6.
* `Leo28` without `crucified(word,human)` gives 6.
* `451` without `!suffered(word,divine)` gives 6.
* `553` without `crucified(word,human)` gives 6.

The [reply on impassibility](../../sources/04-ephesus/case.json#L25-L35)
and the [Definition’s exclusions](../../sources/05-chalcedon/case.json#L4-L10)
oppose the divine reading directly. Without that signed denial each
fragment leaves both readings OPEN. We could then prove that divine
suffering cannot be derived from the retained grants and still lack
the evidence against divine suffering that once distinguished the
readings.

At [`553`, Anathema 10](../../sources/06-one-nature/case.json#L31-L34)
and [`Leo28`, Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/README.md#god-suffered),
the distinction depends on an inference in favour of the flesh
reading. The [rule `cross`](../../casaubon/corpus.py#L72-L73) derives
`suffered(word,human)` from `crucified(word,human)`. Taking Leo’s
“is said” as a report alone would deprive the inference of its sole
premise and the fragment of its sole grant. Counting suffering as
a separate assertion would preserve support even then.

That second route explains why Cyril’s crucifixion grant is absent
from the list. In the [mapping of `Cyril12`, Anathema 12](../../sources/04-ephesus/case.json#L51-L60)
the confession supplies both events. Without crucifixion the direct
suffering grant remains, and without the direct grant `cross` recovers
the same answer. Here either route survives the loss of the other, though
the copyist still has only one answer to record.

After the Leo withdrawal, a copy with OPPOSED at `431` and `Nestorius`,
SUPPORTED at `553` and `Gregory101`, and OPEN everywhere else lies three
errors from either reading. It differs from flesh at `431`, `Nestorius`
and `Cyril12`, and from divinity at `451`, `553` and `Gregory101`.
The same kind of ambiguity arises after each of the seven withdrawals.
Since the three nature withdrawals each affect two phrases and the
four suffering withdrawals each affect one, the seven trials account
for ten losses of correction capacity.

### Which copies fit two readings after each withdrawal?

Each row reconstructs one possible copy of all 22 answers. The first
two columns identify the editorial choice made **before** copying,
so that we can compare the copy with both readings of the same
evidence. The last two columns list every key where the copy records
opposition or support. All other entries are OPEN in the copy. A dash
means no key.

Withdrawn at | Grant | OPPOSED | SUPPORTED
--- | --- | --- | ---
Vincent14 | `!fusion` | 451 553 681 2014 | —
681 | `count(natures,two)` | 451 553 Vincent14 | —
2014 | `!fusion` | 451 553 | —
Nestorius | `!suffered(word,divine)` | 431 | 553 Gregory101
Leo28 | `crucified(word,human)` | 431 Nestorius | 553 Gregory101
451 | `!suffered(word,divine)` | 431 Nestorius | Leo28 553 Gregory101
553 | `crucified(word,human)` | 431 Nestorius | Leo28 Gregory101

The last four copies each lie three answers from flesh and three from
divinity. For either nature phrase the first three copies need only a
single correction to recover fusion and a different single correction
to recover number. In the Cairo trial, for instance, the copy leaves
both `Vincent14` and `681` OPEN. Restoring OPPOSED at Vincent recovers
fusion. Restoring it at the council recovers number.

The two oppositions that remain even in that shortest list, `451`
and `553`, offer no help in choosing the correction. Both documents
oppose both readings. Withholding `count(natures,two)` at either key
alone gives **4, 4, 4** for both nature phrases. The reason is the
same at both councils. As at Chalcedon, the [mapping of Anathemas 7–8 at
`553`](../../sources/06-one-nature/case.json#L25-L30) keeps the denial
of fusion independent of the count.
The extra difference still leaves two errors enough for a collision.

## Can one loss be safe when no witness is certain?

The first three rows leave us unable to locate a wrong answer.
Suppose instead that the copyist marks one document unreadable.
Even if the editor may first withhold **at most one grant in the whole
collection**, fusion and a count of one nature remain distinguishable.
Yet **no single document** distinguishes them under every allowed mapping.

The apparent difficulty lies in naming a witness in advance. Each of
the three original witnesses, `Vincent14`, `681` and `2014`, can be
made to tie at OPEN by withholding its own decisive grant. Whichever
one falls silent, the other two remain, and a single marked loss can
remove only one of them. Two losses can defeat the guarantee. With
Vincent’s `!fusion` withheld, erasing `681` and `2014` leaves identical
records.

The limit on withdrawals governs how many editorial decisions may
vary together. It gives us no reason to prefer either reading of
*non confundendo*. An editor may still accept Vincent’s description
of union while declining the technical denial of fusion.

### Which witnesses must remain?

For any one table of answers the [one-loss theorem](../../agda/Separation.agda)
(`ResilientObservations.Deletion.classification`) already settles the
question. Given decidable key equality, initial separation and survival
of any one deletion together amount to having two distinct witnesses
per pair. Applying the theorem once to each allowed table explains
why the witnesses need not have the same names throughout.

The [witness study](witnesses.md) fixes one table, while the
[mapping study](observations.md#when-do-local-ties-combine) asks when
separate possibilities of a tie can be realized together. To connect
the two for an arbitrary number of erasures, we need to know how few
witnesses can remain together under a single editorial choice.

For a fixed pair and a finite selection of distinct keys, an admissible
global assignment $a$ specifies a mapping for each fragment. Each
fragment closes separately under the same rules. Let $S_a$ contain
the keys where the two readings give different verdicts under the
**same** assignment. Erasure hides answers while leaving the family
of assignments unchanged. We ask whether the readings remain distinct
within every table. If rival readings could use different tables,
decoding would require comparisons across assignments.

For a nonempty family, the worst Hamming distance $d$ counts the
fewest witnesses in any one table, while $c$ counts those individually
certain to distinguish the pair in every table.

$$
d = \min_a |S_a|, \qquad c = \left|\bigcap_a S_a\right|.
$$

**Proof.** A known set of losses $E$ hides the distinction in some
assignment exactly when $S_a \subseteq E$ for some $a$. Thus every
loss of at most $k$ keys is safe exactly when $k < d$. A smallest
$S_a$ itself gives a failure, including the empty loss when $d=0$.
For several pairs the smallest of their distances controls the joint
guarantee, since an assignment need only spoil one pair to defeat it.

Every $S_a$ contains the intersection, so $c \le d$. Attaining the
size of the intersection means attaining that very set. Equality
therefore holds precisely when one assignment ties **all** keys
outside the intersection. With independent local choices,
[`Independent.combine`](../../agda/Observations.agda) lets us put
those ties together and make any allowed choices elsewhere.

The [two procession policies](theory.md#when-a-convention-must-travel-between-texts)
show the smallest strict gap. The narrow policy distinguishes one
principle from joint origin only at `Augustine5`, the collective
policy only at `Quicumque`. Each passage permits a tie, but the two
ties require different policies. With one policy for [these two
passages](../../sources/13-procession/README.md#three-readings) we have
$c=0$ and $d=1$, enough for initial separation alone.

### How much does a shared budget cost?

A limit on withdrawals also prevents some ties from occurring
together. Unlike a common policy, it leaves the editor free to choose
which keys to change. Suppose each key can retain its baseline mapping
or switch to one of its local alternatives, and every combination
changing at most $b$ keys is allowed. Of the $m$ baseline witnesses,
let $i$ be the number that distinguish the pair even under every local
alternative. The worst distance then has a simple expression.

$$
d_b = \max(i,m-b).
$$

At most $b$ original differences can disappear, and the $i$ certain
ones persist. To attain the bound the editor can switch $\min(b,m-i)$
of the other baseline witnesses to ties and leave every other key
alone. A change at `451` or `553` might create a difference, but the
editor need never make it. This freedom to choose the combination is
just what a shared convention like the procession policy can deny.

Even a budget of one allows each vulnerable witness to fall silent
in some table. Thus $c=i$ for positive budgets, while $c=m$ for zero
budget. In the collection each local alternative withdraws one direct
grant. The baseline and 114 individual withdrawals give the following
results for $b=1$. The last column counts how many arbitrary known
document losses are safe after the editorial choice.

Phrase | Pair | Baseline m | Certain c | Worst distance d | Safe losses
--- | --- | ---: | ---: | ---: | ---:
one hypostasis | essence–person | 4 | 3 | 3 | 2
three hypostases | essence–person | 4 | 3 | 3 | 2
one will | natural–personal | 2 | 1 | 1 | 0
two wills | natural–personal | 2 | 1 | 1 | 0
one nature | union–fusion | 4 | 0 | 3 | 2
one nature | union–number | 4 | 2 | 3 | 2
one nature | fusion–number | 3 | 0 | 2 | 1
one incarnate nature | union–fusion | 4 | 0 | 3 | 2
one incarnate nature | union–number | 4 | 2 | 3 | 2
one incarnate nature | fusion–number | 3 | 0 | 2 | 1
god suffered | flesh–divinity | 7 | 3 | 6 | 5

For both nature phrases, union–fusion and union–number survive two
known losses apiece. Yet no witness is certain for the first pair
and two are certain for the second. Both start with four witnesses,
so in either case a single withdrawal must leave at least three.
Conversely, fusion–number survives one loss with no certain witness,
whereas the will readings cannot count on surviving even one loss
despite having a certain witness.

**Why does the collection lose its one-erasure guarantee?** At
`681`, withholding `count(naturalwills,two)` leaves both senses of
“one will” OPEN. Erasing Cairo then hides the last difference.
Cairo itself has two separate grounds for distinguishing the senses,
since either its natural or its personal count suffices if the other
is withheld. The same reasoning applies to “two wills”. Both grounds
travel together when the copyist loses Cairo.

The force of the editorial limit is clearest if we let the editor
freely combine the three decisive withdrawals for fusion and number.
The local options at the three witnesses stay the same. Across their
eight combinations the guaranteed distances at budgets zero through
three are **3, 2, 1, 0**. With all three grants withheld the readings
tie before any erasure. Nothing in the passages imposes a shared
budget.

What we can recover from a damaged record thus depends on what
could have been lost together. Two grounds in a passage can preserve
an answer when one grant is disputed. Two answers beside a document
can identify a reading when one answer is wrong. Neither protection
supplies another copy of the document’s evidence once its whole
entry is lost.

## Offline reproduction

```sh
python3.12 -B -m unittest tests.test_inquiry_error_correction
python3.12 -B -m unittest tests.test_foundations_erasure
```

The first module replays the original and reduced dialogues and compares
forward answers with backward search on the same grants and acyclic
rules. It covers 16 vectors of length 22 and all 11 within-phrase
pairs, counting both registered forms of the nature question. For each
of 114 withdrawals it checks all 16 answers at the affected key in both
directions and recomputes the 11 distances. It checks the copies above
against both readings for all ten losses.

On the original vectors it checks every single deletion and all 66
single substitutions per vector, then constructs boundary examples
for each phrase. For the two will questions together it checks both
individual substitutions and replacements of document pairs. The larger correction
radii follow from the counting argument above. [Agda certificates](../../agda/README.md#what-the-check-establishes)
cover judgments in their emitted contexts. They do not certify the
tables or the readings.

The [erasure check](../../tests/test_foundations_erasure.py) compares
[forward distinctions](../../casaubon/observations.py) with backward
search for all 11 pairs in all 115 tables. For each pair it tests every
subset of the keys that ever distinguish it, **296** deletion sets
summed across pairs. Losing additional keys that always tie cannot
affect the comparison. It also checks the eight combinations above.
The budget formula is a counting argument beyond the fixed-table
Agda result. The trials change no registered grants or judgments.
