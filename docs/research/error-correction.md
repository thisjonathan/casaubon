# How many wrong verdicts can obscure the identity of a reading?

[Investigations](README.md) · [Typed phrases](../language.md) · [Executable check](../../tests/test_inquiry_error_correction.py)

How can Christ have two wills and also one? The Cairo agreement
counts two capacities for willing, one belonging to each of Christ’s
natures, human and divine. It attributes one personal will to the
single person who acts. Suppose a reader left us notes on “one will”,
recording how each document answered the question but omitting the
label *natural* or *personal*. Could we tell what the reader meant?

[Which witnesses distinguish the readings?](witnesses.md) found five
documents that keep every pair of readings of the same phrase
distinct even if one document goes missing. A gap in the notes tells
us which answer we have lost. A wrong answer can look just as
trustworthy as the right one beside it. Even with all 22 fragments
we can then mistake one sense of *will* for the other.

Recording answers about “two wills” as well lets us correct one
mistake, provided it can spoil only one entry. We will see why
the guarantee disappears if a single slip can spoil both answers
for the same document. Then we turn to a choice made before copying
begins. For “one nature”, whether we can correct a single wrong
answer depends in part on how we read two Latin words in Vincent
of Lérins.

## Two ways to get the same record

In the [case 07 summaries](../../sources/07-wills/README.md), the
human will follows the divine. If agreement between the wills implied
one personal will, Constantinople III would already have settled
the personal count. The local [mapping](../../sources/07-wills/case.json)
keeps agreement and number distinct. Although both
[Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, *Exposition*, natural volitions and action) and
[Cairo](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`, §8, p. 5) count exactly two natural wills, only Cairo
specifies one personal will. Throughout this study we consulted
the local records alone. The links identify the external editions.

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

The first question is AMBIGUOUS because A has yet to say what
counts as a will. Once A chooses natural faculties, the council’s
exact count of two rules out one (OPPOSED). That inference works
only when both counts refer to the same thing. Two natural wills
therefore give B no grounds to deny one personal will. And although
the council counts one acting subject, our rules do not infer one
personal will from one subject. With neither a denial nor an
affirmation from the selected clauses, B gets OPEN. Both speakers
keep `681`. Only B adds `2014`, bringing the answer to SUPPORTED.

To reconstruct the notes we need a separate answer from each
document. Where B could draw on both texts, the entry for Cairo must
come from Cairo alone. In the order `681`, `2014`, a reader counting
natural wills writes **(OPPOSED, OPPOSED)**. A reader counting personal
wills writes **(OPEN, SUPPORTED)**. The other twenty fragments give
the same answers on either reading.

Suppose the council’s entry is blank and Cairo’s reads SUPPORTED.
If the surviving entries are faithful, Cairo alone tells us the
reader meant one personal will. Now suppose we find
**(OPPOSED, SUPPORTED)** and allow at most one copying mistake.
Neither reader would have written that pair. If we trust Cairo,
the copyist must have changed OPEN to OPPOSED at the council.
If we trust the council, the reader counted natural wills and the
copyist reversed Cairo’s answer. We can detect the mistake without
knowing where to correct it. Only one other copy fits both accounts
after one error, **(OPEN, OPPOSED)**, with the documents exchanging
roles.

## How far apart are the readings?

The council’s OPEN is as informative here as Cairo’s SUPPORTED.
Either, if copied faithfully, tells us the reader counted personal
wills. A blank tells us nothing. To see how far this distinction
carries, we keep one sense of each English phrase throughout the
collection. For each fragment (the passages selected from one
document), we start with the claims the editor attributes to it,
called *grants*, and derive all their consequences. The notes keep
just the verdict on the chosen claim.

Affirmation alone gives SUPPORTED and denial alone gives OPPOSED.
Each needs grounds of its own, either a grant or an inference.
If both follow we record BOTH, and if neither follows from this
fragment we record OPEN. All four are answers a copyist could enter.
AMBIGUOUS arises before we have chosen which claim to test.

A document is a *witness* to a distinction if it gives the two
readings different answers. Counting these witnesses gives the
*Hamming distance* between the records. For three readings the
distances appear in order (first–second, first–third, second–third).
To recover any reading we must be able to tell even the closest pair
apart, so the minimum sets both limits in the table. The errors
column allows only wrong answers at unknown places. The erasures
column allows only blanks at known places.

| Phrase | Readings | Distances | Minimum | Correctable errors | Tolerable erasures |
| --- | --- | --- | --- | --- | --- |
| one hypostasis | essence, person | 4 | 4 | 1 | 3 |
| three hypostases | essence, person | 4 | 4 | 1 | 3 |
| one will | natural, personal | 2 | 2 | 0 | 1 |
| two wills | natural, personal | 2 | 2 | 0 | 1 |
| one nature | union, fusion, number | 4, 4, 3 | 3 | 1 | 2 |
| one incarnate nature | union, fusion, number | 4, 4, 3 | 3 | 1 | 2 |
| god suffered | flesh, divinity | 7 | 7 | 3 | 6 |

Why does a third witness matter so much? For either will phrase,
one mistake can leave one witness pointing each way. For either
nature phrase, even the closest pair, fusion and number, differ
at three documents. However the copyist changes one answer, at
least two still favour the original. The largest number of mistakes
we can always correct is called the *correction radius*.

**Why the bounds are sharp.** A blank can hide only the difference
at its own position. If the minimum distance is *d*, we can lose
any *d* − 1 answers, but erasing all *d* differences of a closest
pair makes the records identical.

For wrong answers we must allow for two accounts of the same copy.
Wherever the originals differ, at least one account has to explain
a mistake. With at most *t* mistakes allowed in each account, the
two together can explain at most *2t* differences. Thus correction
is guaranteed while *2t < d*. As soon as that inequality fails,
we can divide the differing positions of a closest pair as evenly
as possible, copying one original on one part and the other on the
rest. The copy lies within *t* changes of either original.

## Does recording both will questions help?

Our copy of the answers to “one will” gave us OPPOSED at the
council and SUPPORTED at Cairo. Could the entries for “two wills”
tell us which answer to correct? Both questions share a single
[`will` key](../../casaubon/dialogue.py#L53-L57). We assume the reader
kept the same sense for both questions in every document. Otherwise
we would have two labels to recover.

Imagine a page with one row per document and two columns in the
order **(one will, two wills)**. A reader counting natural faculties
writes (OPPOSED, SUPPORTED) at both `681` and `2014`. A reader counting
personal wills writes (OPEN, OPEN) at `681` and (SUPPORTED, OPPOSED)
at `2014`, since Cairo’s count of one excludes two. The other twenty
rows read (OPEN, OPEN) either way.

Suppose we find SUPPORTED beside “two wills” for both documents
and the usual pair of OPEN answers in each of the other twenty rows.
The council’s row now reads (OPPOSED, SUPPORTED). On the personal
reading we would have to correct **both** entries to OPEN. If only
one answer on the page can be wrong, the reader must have counted
natural wills. Changing Cairo’s answer to “one will” from SUPPORTED
to OPPOSED gives us exactly the two matching rows we would expect.

Even if a copyist could replace a whole row in one stroke, we
could still correct this particular copy. Cairo’s two SUPPORTED
entries fit neither reading, so the mistake must be there. What
we lose is the guarantee that we can **always** locate the mistake.
The two records of 44 answers differ in 4 positions, two in each
of the decisive rows. If each row counts as one block,
the two records of 22 blocks differ in 2 positions. Asking a second
question doubles the number of distinguishing answers without
adding a third distinguishing document.

With three possible replacements per answer, including BOTH, there
are 132 single substitutions per reading. No copy occurs in both
sets. Allowing any of the 15 other pairs in a row gives 330 single
row replacements per reading. Exactly two copies now fit both
readings, with the other twenty rows unchanged.

* `681` (OPEN, OPEN) and `2014` (OPPOSED, SUPPORTED)
* `681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED)

The second copy differs from our earlier example in just one
entry. Cairo now reads OPPOSED for “two wills”. The council’s row
matches the natural reading in both entries and Cairo’s matches the
personal reading in both. Either row could be the replacement.
The first copy exchanges their roles. Recovering either original
takes two changes of answer in one row. That puts the correction
radius at **one answer** when we copy individual entries and
**zero blocks** when we copy whole rows.

A mark identifying the damaged row resolves the doubt. In the
second copy a mark at `681` leaves Cairo’s (SUPPORTED, OPPOSED),
identifying the personal reading. A mark at `2014` leaves the
council’s (OPPOSED, SUPPORTED), identifying the natural reading.
All 22 single-block erasures leave at least one of these witnesses.

## What does one Latin clause contribute?

For “one nature” and “one incarnate nature” we do have a third
document. A reader might mean that divinity and humanity fuse into
one substance, or might simply be counting natures. Alongside `681`
and `2014`, only `Vincent14` distinguishes these readings. How can
Vincent help when he gives no count?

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
That leaves only the two witnesses we had for wills. One wrong
answer can now obscure the distinction for either nature phrase.
The change in what we can recover comes from a judgment about Latin
made before copying begins. It tells us nothing about how often
copyists err.

## Which withdrawals reduce the correction radius?

Vincent also denies that the Word himself changes. An editor might
hesitate to give that denial a wider scope. Yet `Vincent14` without
`!changed` gives exactly the original answers for all 16 readings.
What makes one disputed grant matter more than another?

In each of 114 single withdrawals we withhold one affirmation or
denial at one document key, keeping all 22 keys, the other grants,
the readings and the rules fixed. Since we draw conclusions from
each fragment separately, only its answers can change. These trials
vary our interpretation without emending any passage. Just **seven**
withdrawals reduce the correction radius.

### When do fusion and number become confusable?

“One nature” and “one incarnate nature” admit a third reading,
union without fusion or division. For both phrases the original
distances are 4, 4, 3 in the order union–fusion, union–number,
fusion–number. Each trial below costs a witness to the last distinction,
so the minimum falls from 3 to 2 and the radius from 1 to 0. The first two distances
show where else the same witness made a difference.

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

Both readings of “God suffered” take the Word, the Son of God,
as the one who suffered. They differ over whether he suffered in
the flesh or in his divinity. A denial of divine suffering can
therefore distinguish the readings as readily as an affirmation of
suffering in the flesh. In each of the four trials that weaken the
guarantee for this pair, the minimum falls from 7 to 6 and the
radius from 3 to 2.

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

### Which copies fit two readings after each withdrawal?

The three nature withdrawals each affect two phrases and the four
suffering withdrawals each affect one, giving ten losses of correction
capacity. Each row shows a copy of all 22 answers that fits two
readings. Both readings start from the same evidence, with the
indicated grant already withheld. The last two columns list every
key showing opposition or support. A dash means no key.
All other entries are OPEN.

Withdrawn at | Grant | OPPOSED | SUPPORTED
--- | --- | --- | ---
Vincent14 | `!fusion` | 451 553 681 2014 | —
681 | `count(natures,two)` | 451 553 Vincent14 | —
2014 | `!fusion` | 451 553 | —
Nestorius | `!suffered(word,divine)` | 431 | 553 Gregory101
Leo28 | `crucified(word,human)` | 431 Nestorius | 553 Gregory101
451 | `!suffered(word,divine)` | 431 Nestorius | Leo28 553 Gregory101
553 | `crucified(word,human)` | 431 Nestorius | Leo28 Gregory101

Each of the last four copies lies three answers from flesh and
three from divinity. In the first three rows one correction suffices
for either nature phrase. In the Cairo trial, for instance,
the copy records OPEN at both `Vincent14` and `681`. Restoring
OPPOSED at Vincent recovers fusion, while restoring it at the
council recovers number.

The two visible objections in that row, at `451` and `553`, cannot
decide between the corrections because both documents oppose both
readings. As at Chalcedon, the [mapping of Anathemas 7–8 at `553`](../../sources/06-one-nature/case.json#L25-L30)
keeps the denial of fusion independent of the count. Withholding
`count(natures,two)` at either key alone therefore gives **4, 4, 4**
for both phrases.

## Can one loss be safe when no witness is certain?

In the first three rows we know that an answer is wrong but cannot
say where. Suppose instead that the copyist marks one document
unreadable. Even if the editor may first withhold **at most one grant
in the whole collection**, we can still distinguish fusion from a
count of one nature. Yet **no single document** distinguishes them
under every allowed mapping.

Suppose the editor withholds Vincent’s denial of fusion. We
can afford to lose the council’s answer because Cairo still
distinguishes the readings. Could we rely on Cairo in advance?
The editor could instead withhold Cairo’s denial, leaving Vincent
and the council to distinguish them. At each of the three original
witnesses, `Vincent14`, `681`, and `2014`, withholding the decisive
grant makes the two readings tie at OPEN. The limit of one withdrawal
means that at least two witnesses remain in any one table, and a
single marked loss can remove only one of them. Two losses can
defeat the guarantee.
With Vincent’s `!fusion` withheld, erasing `681` and `2014` leaves
identical records.

### Which witnesses must remain?

The [one-loss theorem](../../agda/Separation.agda)
(`ResilientObservations.Deletion.classification`) explains this result
for each table of answers separately. Provided we can decide whether
two document keys are the same, we can distinguish every pair both
initially and after any one deletion exactly when each pair has two
witnesses with distinct keys. Their names can change from table to
table.

The [witness study](witnesses.md) fixes one table, while the
[mapping study](observations.md#when-do-local-ties-combine) asks
whether ties possible in separate fragments can occur together.
To find how many losses we can afford, we need to know how few
witnesses can remain under a single set of editorial choices.

Fix a pair of readings and a finite selection of distinct document
keys. An *assignment* $a$ is an allowed choice of grants for every
fragment. We apply the same rules to each fragment separately and
collect the keys where the two verdicts differ in a set $S_a$.
Both readings use the **same** assignment. We ask whether they
remain distinct within every table, leaving comparisons across
different assignments aside. Erasing answers never changes which
assignments are allowed.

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

The witnesses we can name in advance form the intersection of
the sets $S_a$. Since every set contains this common part,
$c \le d$. If a smallest set has the same size as that common
part, it can contain nothing else.
Thus equality holds precisely when one assignment ties **all** the
remaining keys at once. When local choices are independent,
[`Independent.combine`](../../agda/Observations.agda) lets us put
those ties together and make any allowed choices elsewhere.

The [two procession policies](theory.md#when-a-convention-must-travel-between-texts)
show the smallest positive gap. One claim counts a single source
of the Spirit. The other names Father and Son together as the origin.
Under the narrow policy only `Augustine5` distinguishes these claims, supplying
the count alone. Under the collective policy only `Quicumque` does,
supplying joint origin alone. Each passage permits a tie, but the
ties require opposite policies. Requiring one policy for [these two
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

For both nature phrases, union–fusion and union–number survive
two known losses apiece. We can name two certain witnesses for
the second pair and none for the first. What the pairs have in
common is that each starts with four witnesses and can lose only
one to the editor. Even fusion–number, with no certain witness,
survives one erasure.

How much protection does the editor’s limit give us? Allow the
three decisive withdrawals for fusion and number to vary freely.
Across the eight combinations the guaranteed distances at budgets
zero through three are **3, 2, 1, 0**. With all three grants withheld
the readings tie before any erasure. The limit on withdrawals is our
own assumption. It gives us no reason to prefer either reading
of *non confundendo*.

For the will questions we can name a certain witness and still
lose the distinction in a single erasure. Either of Cairo’s counts
would distinguish the readings of both “one will” and “two wills”
if the editor withheld the other. But suppose the editor withholds
`count(naturalwills,two)` at `681` instead. Both senses of each
phrase are now OPEN at the council. All our evidence for recovering
the reader’s meaning lies in Cairo. Its two counts can withstand
a challenge to either one, yet a single stroke through the row
takes both answers with it.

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
