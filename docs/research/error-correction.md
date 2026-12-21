# How many wrong verdicts can obscure the identity of a reading?

[Investigations](README.md) · [Typed phrases](../language.md) · [Executable check](../../tests/test_inquiry_error_correction.py)

The Cairo agreement affirms the two natural wills that Constantinople III
counts in Christ, yet speaks of one personal will. Suppose we inherit
a reader’s notes on “one will”, with a verdict beside each fragment
but no indication of what the reader was counting. Could we recover
the lost label, *natural* or *personal*, if the copyist got one
verdict wrong?

[Which witnesses distinguish the readings?](witnesses.md) found five
documents that suffice to distinguish every pair of readings of the
same phrase even if one document goes missing. Yet all 22 fragments
together can leave us in doubt about the sense of *will* if we do
not know where the mistake lies. If the reader also records each
fragment’s verdict on two wills, we can correct one wrong answer.
We lose that advantage if a single mistake can spoil both answers
beside one document.

## Two ways to get the same record

In the [case 07 summaries](../../sources/07-wills/README.md), the
human will follows the divine. If agreement between the wills settled
the personal count, the council would already have answered the
question that Cairo makes explicit. The local
[mapping](../../sources/07-wills/case.json) keeps agreement and number
distinct. Both [Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, *Exposition*, natural volitions and action) and
[Cairo](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`, §8, p. 5) supply an exact count of two natural wills.
That count excludes one natural will, but leaves us free to ask how
many wills to attribute to the acting subject. Only Cairo supplies
the personal count of one. The links identify the sources, though
we consulted only the local records.

In the [original dialogue](../../sources/07-wills/dialogue.txt), A and B
begin without chosen senses or local claims. They deliberately share
the council so that we can hear the effect of changing the question
while the evidence stays fixed. These eight moves retain the four
questions about “one will” in order.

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

At first the question is AMBIGUOUS. Once A specifies a natural
faculty, the council’s count of two gives OPPOSED. B asks about a
personal will and gets OPEN on the very same evidence, since neither
an affirmation nor a denial follows from the selected clauses. Both
speakers keep `681`. Only B adds `2014`, and only then does B’s answer
become SUPPORTED.

Where B can draw on both sources, the reader’s notes give each
document an entry of its own. The entry for Cairo therefore records
what the agreement alone supplies. In the order `681`, `2014`, the
natural reading gives **(OPPOSED, OPPOSED)** and the personal reading
**(OPEN, SUPPORTED)**. The other twenty entries agree across readings.

Suppose the copy reads **(OPPOSED, SUPPORTED)**. If the reader counted
natural faculties, the copyist got Cairo wrong. If the reader counted
personal wills, the mistake lies at the council. In the only other
copy that fits both accounts after one error, **(OPEN, OPPOSED)**,
the two documents exchange roles. A blank at either document would
have left the other decisive. Here we can detect the mistake but
cannot tell which entry to correct.

## How far apart are the readings?

Either reader could have written those twenty matching entries.
To see how much the remaining entries tell us, we hold the meaning
of each registered English phrase fixed across documents. From the
premises, or grants, assigned to each fragment, the rules yield all
its signed consequences. The reader records only the verdict on the
chosen claim.

If the affirmation alone follows, the verdict is SUPPORTED. If only
the denial follows, it is OPPOSED. A signed denial can be a premise
in its own right or the conclusion of an inference. When both signs
follow we get BOTH, and when neither follows in this fragment we get
OPEN. An OPEN entry counts just as much as OPPOSED when the readings
differ. A blank would tell us nothing. AMBIGUOUS arises earlier,
before the reader has chosen a claim.

The Hamming distance between two records counts the document keys
at which the verdicts differ. Even if one of three readings is easy
to recognize, the closest pair sets the limit on recovery. The table
gives the distances in reading order (first–second, first–third,
second–third where applicable). The last two columns distinguish
arbitrary substitutions at unknown locations from erasures at known
locations. Each guarantee assumes only that kind of damage.

| Phrase | Readings | Distances | Minimum | Correctable errors | Tolerable erasures |
| --- | --- | --- | --- | --- | --- |
| one hypostasis | essence, person | 4 | 4 | 1 | 3 |
| three hypostases | essence, person | 4 | 4 | 1 | 3 |
| one will | natural, personal | 2 | 2 | 0 | 1 |
| two wills | natural, personal | 2 | 2 | 0 | 1 |
| one nature | union, fusion, number | 4, 4, 3 | 3 | 1 | 2 |
| one incarnate nature | union, fusion, number | 4, 4, 3 | 3 | 1 | 2 |
| god suffered | flesh, divinity | 7 | 7 | 3 | 6 |

For either will phrase we can lose one answer if we know which
one we lost. Neither phrase lets us correct one unmarked error with
certainty. The two nature phrases show what one more difference buys
us. Even for the closest pair, fusion and number, changing one answer
leaves at least two of the three distinguishing entries pointing to
the original reading.

**Why the bounds are sharp.** Wherever two originals differ, a copy
common to both must disagree with at least one of them. If each could
have yielded the copy after at most *t* changes, the originals can
differ in at most *2t* places. A minimum distance *d* therefore
guarantees correction while *2t < d*. At the first value of *t* for
which the inequality fails, we can take a closest pair and divide the
differing positions as evenly as possible between the two originals.
The resulting copy lies within *t* changes of either. Erasures must
hide every difference to obscure the distinction. Erasing exactly
those *d* positions suffices.

## Does recording both will questions help?

The identical distances in the table might suggest that we gain
little by adding “two wills” to the reader’s notes. Yet both questions
share a single [`will` key](../../casaubon/dialogue.py#L53-L57).
If the reader keeps the same sense for both counts throughout the
collection, we have two sets of answers from which to recover one
label. A fresh choice for each question would leave us two labels
to recover.

In the order **(one will, two wills)**, a reader counting natural
faculties writes (OPPOSED, SUPPORTED) at both `681` and `2014`.
A reader counting personal wills writes (OPEN, OPEN) at `681` but
(SUPPORTED, OPPOSED) at `2014`, since Cairo’s count of one personal
will excludes two. Each of the other twenty fragments gives (OPEN,
OPEN) on either reading. The same two documents now distinguish the
senses twice over.

**One wrong answer.** The two records of 44 answers differ in 4 positions.
After one substitution, at least three of those four answers still
agree with the original and at most one agrees with its rival.
Allowing all three alternatives at each position, including BOTH,
gives 132 substitutions per reading. No copy occurs in both sets.
The correction radius, the largest number of errors we can always
correct, is **one answer**.

**One wrong document pair.** Suppose the copyist entered both answers
for a document together and could have copied the whole pair from the
wrong reading. With each pair now a unit, the two records of
22 blocks differ in 2 positions. Allowing any of the 15 alternative
pairs at each position gives 330 substitutions per reading. Exactly
two copies fit both readings after one such error. In each, the other
twenty pairs agree with both originals.

* `681` (OPEN, OPEN) and `2014` (OPPOSED, SUPPORTED)
* `681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED)

The first copy combines the personal reading at the council with
the natural reading at Cairo. It fits a natural reading copied
wrongly at the council just as well as a personal reading copied
wrongly at Cairo. The second copy reverses the assignments.

Each copy differs from either original by one document pair, so the
correction radius is **zero blocks**. Measured in individual answers,
each is two errors away from either original. The four differences
between the originals guarantee that we can correct one wrong answer.
These two copies show why the guarantee stops at one.

**What if the copyist marked the damaged pair?** In the second copy
a mark at `681` leaves us Cairo’s (SUPPORTED, OPPOSED), which identifies
the personal reading. A mark at `2014` leaves us the council’s (OPPOSED,
SUPPORTED), which identifies the natural reading. All 22 single-block
erasures leave at least one of these witnesses. Asking a second
question doubles the number of distinguishing answers without adding
a third distinguishing document.

## What does one Latin clause contribute?

For both nature phrases we do have a third document. Alongside `681`
and `2014`, only `Vincent14` distinguishes fusion from an exact count
of one nature. Vincent earns his place here by describing the union
in a passage that leaves the number of natures undecided.

In the analogy of soul and flesh in Vincent of Lérins,
[*Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html),
the [catalog excerpt](../../sources/catalog.json#L286-L300) from
The Latin Library reads *uniendo se homini, non confundendo*. The
local gloss gives “without confusion”. The [editorial decision](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
to read those words as a denial of fusion gives us the grant
`!fusion`. Fusion is thus OPPOSED where the count is OPEN.

A reader might accept Vincent’s account of how the Word unites
himself to humanity while declining to equate the denial of confusion
with the technical denial of fusion. If we retain only `union` and
`!changed` in this hypothetical mapping, both questions are OPEN.
The three distances become **3, 4, 2**. For either nature phrase,
one wrong answer can now obscure the distinction on the very same
two keys as for the wills. What we can recover has changed before
the copyist has made a single mistake. We learn nothing here about
how often mistakes occur.

## Which withdrawals reduce the correction radius?

The loss of a witness turns on *non confundendo* in particular.
Withholding Vincent’s other denial leaves the record untouched.
Although the denial of change might matter for a different inquiry,
`Vincent14` without `!changed` gives exactly the original answers for
all 16 readings.

Across the collection, **seven** of 114 single withdrawals reduce the
guarantee of correction. In each trial an editor hypothetically
withholds one signed grant at one key, keeping all 22 keys and
leaving the other grants, the readings and the rules intact. Only
the answers at the chosen key can change, since each fragment yields
its own consequences. We rely throughout on the local mappings.
No passage has been emended or external edition consulted.

### When do fusion and number become confusable?

“One nature” and “one incarnate nature” share all three readings.
For each phrase the original distances are 4, 4, 3 in the order
union–fusion, union–number, fusion–number. Each withdrawal below costs
us one witness to the last distinction, so in every trial the minimum
falls from 3 to 2 and the radius from 1 to 0. The first two distances
tell us where the trials differ.

* `Vincent14` without `!fusion` gives 3, 4, 2.
* `681` without `count(natures,two)` gives 4, 3, 2.
* `2014` without `!fusion` gives 3, 3, 2.

The [Exposition following the five synods and Cairo §§4–5](../../sources/07-wills/case.json)
distinguish fusion from number on opposite grounds. At `681` the
count of two excludes one while fusion remains OPEN. At `2014` fusion
is OPPOSED while the count remains OPEN. Only the Cairo withdrawal
reduces all three distances because the denial of fusion does double
duty there. Together with `union` and `!divided` it satisfies
[the rule for `united`](../../casaubon/corpus.py#L74-L75), so withholding
`!fusion` also costs the union reading its support.

Once Vincent’s denial is withheld, a copyist can give the impression
that the council and Cairo agree. Suppose `681` and `2014` both read OPPOSED
and the twenty common answers are copied faithfully. The fusion
reading requires one correction at `681`, the numerical reading one
at `2014`. Distance gives us no reason to prefer either correction.

Where the two denials occur together, a withdrawal can even *increase*
separation. In the [final confession at `451`](../../sources/05-chalcedon/README.md),
fusion and number are both OPPOSED. Withholding `count(natures,two)`
leaves the denial of fusion intact while the count of one becomes
OPEN. The new distinction means that for both phrases the minimum
rises from 3 to 4, but the radius stays at 1. Two errors can still
split four differences evenly.

### Why does Leo’s crucifixion grant matter more than Cyril’s?

Both readings of “God suffered” keep the Word as subject. What
changes is the respect in which he suffered, in the flesh or in
his divinity. Evidence against divine suffering can therefore
distinguish the readings as readily as evidence for suffering in
the flesh. In each of the four trials that weaken the guarantee
for this pair, the minimum falls from 7 to 6 and the radius from 3 to 2.

* `Nestorius` without `!suffered(word,divine)` gives 6.
* `Leo28` without `crucified(word,human)` gives 6.
* `451` without `!suffered(word,divine)` gives 6.
* `553` without `crucified(word,human)` gives 6.

The [reply on impassibility](../../sources/04-ephesus/case.json#L25-L35)
and the [Definition’s exclusions](../../sources/05-chalcedon/case.json#L4-L10)
oppose the divine reading directly. Once the signed denial is
withheld, each fragment leaves both readings OPEN. We can still
prove that divine suffering cannot be derived from the retained
grants. Such a proof supplies no denial of divine suffering to
distinguish the readings.

At [`553`, Anathema 10](../../sources/06-one-nature/case.json#L31-L34)
and [`Leo28`, Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/README.md#god-suffered),
the distinction depends on an inference in favour of the flesh
reading. The [rule `cross`](../../casaubon/corpus.py#L72-L73) derives
`suffered(word,human)` from `crucified(word,human)`. If we took Leo’s
“is said” as a report alone, the fragment would lose its sole grant
and the inference its sole premise. Counting suffering as a separate
assertion would preserve support even then.

That second route explains why Cyril’s crucifixion grant is absent
from the list. In the [mapping of `Cyril12`, Anathema 12](../../sources/04-ephesus/case.json#L51-L60)
the confession supplies both events. Withholding crucifixion leaves
the direct grant of suffering intact, while withholding that direct
grant leaves `cross` to derive suffering from crucifixion. Either proof
can stand without the other, though the copyist still has only one
answer to record.

After the Leo withdrawal, a copy with OPPOSED at `431` and `Nestorius`,
SUPPORTED at `553` and `Gregory101`, and OPEN everywhere else lies three
errors from either reading. It differs from flesh at `431`, `Nestorius`
and `Cyril12`, and from divinity at `451`, `553` and `Gregory101`.

Each of the seven withdrawals admits a copy with two such explanations.
Since the three nature withdrawals each affect two phrases and the
four suffering withdrawals each affect one, the seven trials account
for ten losses of correction capacity.

### Which copies fit two readings after each withdrawal?

Each row gives one possible copy of all 22 answers. The first two
columns identify the document and the grant withheld **before**
copying began. We compare the copy with both readings on that same
evidence. The last two columns list every key at which the copy records
opposition or support. All other entries are OPEN. A dash means no key.

Withdrawn at | Grant | OPPOSED | SUPPORTED
--- | --- | --- | ---
Vincent14 | `!fusion` | 451 553 681 2014 | —
681 | `count(natures,two)` | 451 553 Vincent14 | —
2014 | `!fusion` | 451 553 | —
Nestorius | `!suffered(word,divine)` | 431 | 553 Gregory101
Leo28 | `crucified(word,human)` | 431 Nestorius | 553 Gregory101
451 | `!suffered(word,divine)` | 431 Nestorius | Leo28 553 Gregory101
553 | `crucified(word,human)` | 431 Nestorius | Leo28 Gregory101

The last four copies each lie three answers from flesh and three
from divinity. In the first three rows a single correction suffices
for either nature phrase. Which correction we make determines which
reading we recover. In the Cairo trial, for instance, the copy leaves
both `Vincent14` and `681` OPEN. Restoring OPPOSED at Vincent recovers
fusion, while restoring it at the council recovers number.

The only two entries marked OPPOSED in the Cairo trial, `451` and
`553`, offer no help in choosing the correction. Both documents
oppose both readings. Yet withholding `count(natures,two)` at either
key alone gives **4, 4, 4** for both nature phrases. As at Chalcedon,
the [mapping of Anathemas 7–8 at `553`](../../sources/06-one-nature/case.json#L25-L30)
keeps the denial of fusion independent of the count, so the withdrawal
creates a difference. Even then, two errors suffice for a collision.

## Can one loss be safe when no witness is certain?

In the first three rows we know that an answer is wrong but cannot
say where. Suppose instead that the copyist marks one document
unreadable. Even if the editor may first withhold **at most one grant
in the whole collection**, we can still distinguish fusion from a
count of one nature. Yet **no single document** distinguishes them
under every allowed mapping.

The difficulty is in naming a witness in advance. At each of the
three original witnesses, `Vincent14`, `681` and `2014`, withholding
the decisive grant makes the two readings tie at OPEN. Whichever
witness falls silent, the other two remain, and a single marked loss
can remove only one of them. Two losses can defeat the guarantee.
With Vincent’s `!fusion` withheld, erasing `681` and `2014` leaves
identical records.

The limit on withdrawals governs how many editorial decisions can
vary together. It gives us no reason to prefer either reading of
*non confundendo*. An editor may still accept Vincent’s description
of union while declining the technical denial of fusion.

### Which witnesses must remain?

For a fixed table of answers the [one-loss theorem](../../agda/Separation.agda)
(`ResilientObservations.Deletion.classification`) already settles the
question. Given decidable key equality, initial separation and survival
of any one deletion together amount to having two distinct witnesses
per pair. The theorem applies to each allowed table separately.
The names of the witnesses can therefore change from table to table.

The [witness study](witnesses.md) fixes one table, while the
[mapping study](observations.md#when-do-local-ties-combine) asks
whether ties possible in separate fragments can occur together.
To extend the guarantee to an arbitrary number of erasures, we need
to know how few witnesses can remain under a single editorial choice.

For a fixed pair of readings and a finite selection of distinct keys,
an admissible global assignment $a$ specifies a mapping for each
fragment. The rules are the same throughout, but each fragment closes
separately. Let $S_a$ be the set of keys at which the readings give
different verdicts under the **same** assignment. Erasure hides
answers without changing which assignments are admissible. We ask
whether the readings remain distinct within every table. Allowing
rival readings to use different tables would require us to compare
answers across assignments.

For a nonempty family of assignments, the worst Hamming distance $d$
counts the fewest witnesses left in any one table. The number $c$
counts the witnesses we can name in advance because they distinguish
the pair in every table.

$$
d = \min_a |S_a|, \qquad c = \left|\bigcap_a S_a\right|.
$$

**Proof.** A known set of losses $E$ hides the distinction under
assignment $a$ exactly when $S_a \subseteq E$. Fewer than $d$ losses
cannot cover any $S_a$, while erasing a smallest $S_a$ suffices to
make the readings coincide. This includes the empty loss when $d=0$.
Thus every loss of at most $k$ keys is safe exactly when $k < d$.
For several pairs the smallest of their distances controls the joint
guarantee, since an assignment need only spoil one pair to defeat it.

Every $S_a$ contains the intersection, so $c \le d$. If a smallest
$S_a$ has the same size as the intersection, it must be the
intersection itself. Equality therefore holds precisely when one
assignment ties **all** keys outside the intersection. When local
choices are independent, [`Independent.combine`](../../agda/Observations.agda)
lets us put those ties together and make any allowed choices elsewhere.

The [two procession policies](theory.md#when-a-convention-must-travel-between-texts)
show the smallest strict gap. Under the narrow policy only `Augustine5`
distinguishes one principle from joint origin. Under the collective
policy only `Quicumque` does. Each passage permits a tie, but the two
ties require different policies. Requiring one policy for [these two
passages](../../sources/13-procession/README.md#three-readings) gives
$c=0$ and $d=1$, enough for initial separation alone.

### How much does a shared budget cost?

A limit on withdrawals can also keep ties from occurring together,
though it leaves the editor free to choose which keys to change.
Suppose each key can retain its baseline mapping or switch to one
of its local alternatives. We allow every combination that changes
at most $b$ keys. Of the $m$ baseline witnesses, let $i$ count those
that distinguish the pair under every local alternative as well.
The worst distance is then

$$
d_b = \max(i,m-b).
$$

At most $b$ original differences can disappear, and the $i$ certain
ones persist. The editor can attain the bound by switching
$\min(b,m-i)$ of the other baseline witnesses to ties and leaving
all remaining keys alone. A change at `451` or `553` might create a
difference, but the editor need never make it. A shared convention
like the procession policy can deny precisely this freedom.

Even a budget of one lets each vulnerable witness fall silent in
some table, so $c=i$ for positive budgets and $c=m$ for a zero
budget. In this collection each local alternative withdraws one
direct grant. The baseline and 114 individual withdrawals give the
following results for $b=1$. The last column counts how many document
losses we can tolerate wherever they fall, provided we know their
locations after the editorial choice.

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
known losses apiece. How can the guarantees agree when no witness
is certain for the first pair and two are certain for the second?
Both pairs start with four witnesses, so a single withdrawal must
leave at least three. The difference between counting witnesses
and naming them is sharper still for fusion–number. That pair survives
one loss with no certain witness, whereas the will readings have a
certain witness and can fail after a single loss.

**Why does the collection lose its one-erasure guarantee?** At
`681`, withholding `count(naturalwills,two)` leaves both senses of
“one will” OPEN. Cairo still distinguishes them. Indeed, either
its natural or its personal count would suffice if the other were
withheld. The same reasoning applies to “two wills”. But erasing
Cairo takes both grounds with it and hides the last difference.

For fusion and number we can see just how much depends on the
editorial limit by allowing the three decisive withdrawals to vary
freely. The local options at each witness stay the same. Across the
eight combinations the guaranteed distances at budgets zero through
three are **3, 2, 1, 0**. With all three grants withheld the readings
tie before any erasure. Nothing in the passages imposes a shared
budget.

Whether we can recover the reader’s lost label depends on what
could have gone wrong together. Two grounds in a passage can preserve
an answer when one grant is disputed. Recording both will questions
lets us correct one mistaken answer, but a copyist who gets the
whole pair wrong can leave us as uncertain about the reader’s meaning
as we were with one question. Cairo supplies two counts, but it occupies
only one place in the record. A single erasure takes both counts
with it.

## Offline reproduction

```sh
python3.12 -B -m unittest tests.test_inquiry_error_correction
python3.12 -B -m unittest tests.test_foundations_erasure
```

The first module replays the original and reduced dialogues and
compares forward answers with backward search on the same grants
and acyclic rules. The comparison covers 16 vectors of length 22
and all 11 within-phrase pairs, counting both registered forms of
the nature question. For each of 114 withdrawals the module checks
all 16 answers at the affected key in both directions and recomputes
the 11 distances. It compares the copies above with both readings
for all ten losses.

On the original vectors the module checks every single deletion and
all 66 single substitutions per vector, then constructs boundary
examples for each phrase. For the two will questions together it
checks both individual substitutions and replacements of document
pairs. The larger correction radii follow from the counting argument
above. [Agda certificates](../../agda/README.md#what-the-check-establishes)
cover judgments in their emitted contexts. They do not certify the
tables or the readings.

The [erasure check](../../tests/test_foundations_erasure.py) compares
[forward distinctions](../../casaubon/observations.py) with backward
search for all 11 pairs in all 115 tables. For each pair it tests
every subset of the keys that ever distinguish it, giving **296**
deletion sets across pairs. Losing additional keys that always tie
cannot affect the comparison. The check also covers the eight
combinations of withdrawals above. The budget formula rests on a
counting argument beyond the fixed-table Agda result. The trials
change no registered grants or judgments.
