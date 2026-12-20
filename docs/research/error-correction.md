# How many wrong verdicts can obscure the identity of a reading?

[Investigations](README.md) · [Typed phrases](../language.md) · [Executable check](../../tests/test_inquiry_error_correction.py)

Suppose a reader has recorded how each fragment answers “one will”
but lost the label *natural* or *personal*. One entry may be wrong.
Can we recover the label? [Which witnesses distinguish the readings?](witnesses.md)
found five documents that suffice even if one goes missing. It seems
plausible that all 22 together could correct a single mistaken entry.

## Two ways to get the same record

The [case 07 summaries](../../sources/07-wills/README.md) and
[mapping](../../sources/07-wills/case.json) give both
[Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, *Exposition*, natural volitions and action) and
[Cairo](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`, §8, p. 5) two natural wills. Exact counts exclude one on
that axis. Cairo also grants one personal will. Reading agreement of
wills as itself a personal count would go beyond the council mapping.
Only local records were consulted. The links identify the sources.

The [original dialogue](../../sources/07-wills/dialogue.txt) starts
with no chosen senses or local claims. These eight moves retain its
four questions about “one will” in order.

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

The replies are AMBIGUOUS, OPPOSED, OPEN and SUPPORTED. Both speakers
keep `681`. Only B adds `2014`. For the identification problem each
key instead stands alone. In the order `681`, `2014`, the natural
answers are **(OPPOSED, OPPOSED)** and the personal answers are
**(OPEN, SUPPORTED)**. All twenty other entries agree.

Now suppose the record reads **(OPPOSED, SUPPORTED)**. Either the
natural reader copied Cairo wrongly or the personal reader copied the
council wrongly. The other possible collision is **(OPEN, OPPOSED)**.
A known blank in either position leaves the other decisive. An unmarked
error can be detected here even when we cannot tell which entry to fix.

## How far apart are the readings?

For each registered English phrase the label is fixed across documents.
Each answer records which signs follow for the typed claim. SUPPORTED
and OPPOSED give one sign each, BOTH gives both and OPEN gives neither
in this fragment. A signed denial is a premise or conclusion in the
calculus. OPEN is an observed answer, distinct from a missing entry.
AMBIGUOUS precedes the choice of label.

The Hamming distance counts keys with unequal answers. The table gives
every pair in reading order (first–second, first–third, second–third
where applicable). The last two columns give the largest guaranteed
numbers of arbitrary substitutions and known erasures separately.

| Phrase | Readings | Distances | Minimum | Correctable errors | Tolerable erasures |
| --- | --- | --- | --- | --- | --- |
| one hypostasis | essence, person | 4 | 4 | 1 | 3 |
| three hypostases | essence, person | 4 | 4 | 1 | 3 |
| one will | natural, personal | 2 | 2 | 0 | 1 |
| two wills | natural, personal | 2 | 2 | 0 | 1 |
| one nature | union, fusion, number | 4, 4, 3 | 3 | 1 | 2 |
| one incarnate nature | union, fusion, number | 4, 4, 3 | 3 | 1 | 2 |
| god suffered | flesh, divinity | 7 | 7 | 3 | 6 |

**Why the bounds are sharp.** If two originals could each yield the
same record after at most *t* changes, they could differ in at most
*2t* places. Thus a minimum distance *d* guarantees correction while
*2t < d*. At the first failing bound, splitting the differing positions
of a closest pair as evenly as possible between their two answers gives
a record within budget of both. For erasures every difference must be
hidden. Erasing exactly those *d* positions suffices.

## Does recording both will questions help?

If a reader also copied the answers to “two wills”, could we now
identify the reading after one mistake? Both questions use the same
[`will` key](../../casaubon/dialogue.py#L53-L57). The reader fixes one
sense for both counts throughout the collection. Choosing a sense
afresh for each question would leave two labels to recover.

Each fragment stands alone. In the order **(one will, two wills)**,
the natural reading gives (OPPOSED, SUPPORTED) at both `681` and
`2014`. The personal reading gives (OPEN, OPEN) at `681` and
(SUPPORTED, OPPOSED) at `2014`. Cairo’s grant of one personal will
excludes two on that same axis. The other twenty fragments give
(OPEN, OPEN) under either reading.

**One wrong answer.** The two records of 44 answers differ in 4 positions.
After one substitution the original reading still agrees in at least
three of those four places, while its rival agrees in at most one.
The correction radius is **one answer**. Trying all three alternative
verdicts at each position, including BOTH, gives 132 substitutions per
reading and no collision.

**One wrong document pair.** If a copying error can replace a whole
pair, the two records of 22 blocks differ in 2 positions. Each block
has 15 alternative pairs, giving 330 substitutions per reading.
Exactly two records can arise from either reading after one such error.
With the other twenty pairs unchanged, they give

* `681` (OPEN, OPEN) and `2014` (OPPOSED, SUPPORTED)
* `681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED)

The first combines the personal answers for the council with the
natural answers for Cairo. Either the natural reader miscopied the
council or the personal reader miscopied Cairo. The second reverses
the assignments. The correction radius is **zero blocks**. Each mix
also lies two individual answers from either original, showing why
the guarantee for individual answers stops at one.

**What if the copyist marked the damaged pair?** In the second
record, a mark at `681` leaves Cairo’s (SUPPORTED, OPPOSED) intact,
so the reading was personal. A mark at `2014` leaves the council’s
(OPPOSED, SUPPORTED) intact, so the reading was natural. All 22
single-block erasures leave at least one of these two witnesses.
Asking a second question doubles the number of distinguishing answers
without adding a third distinguishing document.

## What does one Latin clause contribute?

For both nature phrases, fusion and an exact count of one differ only
at `Vincent14`, `681` and `2014`. In Vincent of Lérins,
[*Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html),
analogy of soul and flesh, the [catalog excerpt](../../sources/catalog.json#L286-L300)
from The Latin Library reads *uniendo se homini, non confundendo*.
The local gloss gives “without confusion”. The [editorial decision](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
to grant `!fusion` leaves the number OPEN but makes fusion OPPOSED.

Suppose we retained the description of how the Word unites himself to
humanity while declining to equate the denial of confusion with the
technical denial of fusion. In a hypothetical replacement for this
fragment, keeping only `union` and `!changed` makes both questions
OPEN. The three distances become **3, 4, 2**. Both nature phrases now
admit a one-error collision on the very same two keys as the wills.
This sensitivity concerns an editorial choice made before any copying
error. It supplies no estimate of how often readers make mistakes.

## Which withdrawals reduce the correction radius?

How much depends on *non confundendo* in particular? `Vincent14` without
`!changed` gives exactly the original answers for all 16 readings. The
denial of change matters to a question about change, but none of these
readings needs it. The denial of fusion itself answers one of them.

Across the collection, **seven** of 114 single withdrawals reduce the
guarantee. Each hypothetical trial starts afresh, withholds one signed
grant from one key and recomputes that fragment alone. All 22 keys,
the other grants, the readings and the rules stay fixed. The comparison
uses separate closures throughout. No passage has been emended. The
evidence here is the local mapping in each case, with external editions
unconsulted.

### When do fusion and number become confusable?

“One nature” and “one incarnate nature” share all three readings. For
each phrase the original distances are 4, 4, 3 in the order union–fusion,
union–number, fusion–number. In each trial below the minimum falls from
3 to 2 and the radius from 1 to 0.

* `Vincent14` without `!fusion` gives 3, 4, 2.
* `681` without `count(natures,two)` gives 4, 3, 2.
* `2014` without `!fusion` gives 3, 3, 2.

The [Exposition following the five synods and Cairo §§4–5](../../sources/07-wills/case.json)
distinguish the pair in opposite ways. At `681` two excludes one and
fusion is OPEN. At `2014` fusion is OPPOSED and the count is OPEN.
Cairo also supplies the other two premises of [the rule for `united`](../../casaubon/corpus.py#L74-L75),
`union` and `!divided`. Losing `!fusion` there costs the union reading
its support as well.

After the Vincent withdrawal, suppose `681` and `2014` both read OPPOSED
and the twenty common answers are copied faithfully. Fusion requires
one correction at `681`, number one at `2014`. Neither can be preferred
on distance alone.

Why can a withdrawal also *increase* separation? In the
[final confession at `451`](../../sources/05-chalcedon/README.md),
fusion and number are both OPPOSED. Without `count(natures,two)`,
number becomes OPEN while fusion remains OPPOSED. A new difference
appears. For both phrases the minimum rises from 3 to 4 but the radius
stays at 1. Two errors can still split four differences evenly.

### Why does Leo’s crucifixion grant matter more than Cyril’s?

For “God suffered” the only pair is flesh–divinity. Both readings keep
the Word as subject. In each of these trials the minimum falls from
7 to 6 and the radius from 3 to 2.

* `Nestorius` without `!suffered(word,divine)` gives 6.
* `Leo28` without `crucified(word,human)` gives 6.
* `451` without `!suffered(word,divine)` gives 6.
* `553` without `crucified(word,human)` gives 6.

The [reply on impassibility](../../sources/04-ephesus/case.json#L25-L35)
and the [Definition’s exclusions](../../sources/05-chalcedon/case.json#L4-L10)
each oppose the divine reading directly. Withholding that denial leaves
both readings OPEN in the selected fragment. A signed denial supplies
evidence against a claim. A proof that the claim cannot be derived
from the retained grants answers a different question.

At [`553`, Anathema 10](../../sources/06-one-nature/case.json#L31-L34)
and [`Leo28`, Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/README.md#god-suffered),
the lost distinction comes from support for the flesh reading. The
[rule `cross`](../../casaubon/corpus.py#L72-L73) derives
`suffered(word,human)` from `crucified(word,human)`. Reading Leo’s
“is said” as a report alone would withhold his sole grant. Counting
suffering as a separate assertion would preserve support even then.
That second route is available in the [mapping of `Cyril12`, Anathema 12](../../sources/04-ephesus/case.json#L51-L60).
The confession supplies both events. Without crucifixion the direct
suffering grant remains. Without the direct suffering grant, `cross`
recovers the same answer.

After the Leo withdrawal, a copy with OPPOSED at `431` and `Nestorius`,
SUPPORTED at `553` and `Gregory101`, and OPEN everywhere else lies three
errors from either reading. It differs from flesh at `431`, `Nestorius`
and `Cyril12`, and from divinity at `451`, `553` and `Gregory101`.

The three nature withdrawals each affect two phrases. The four
suffering withdrawals each affect one. That makes ten losses of
correction capacity across the seven trials.

### Which copies fit two readings after each withdrawal?

Each row gives one possible copy of all 22 answers. The first two
columns identify the editorial change made **before** copying. The
last two list the keys where the copy records opposition or support.
All other entries are OPEN in the copy. A dash means no key.

Withdrawn at | Grant | OPPOSED | SUPPORTED
--- | --- | --- | ---
Vincent14 | `!fusion` | 451 553 681 2014 | —
681 | `count(natures,two)` | 451 553 Vincent14 | —
2014 | `!fusion` | 451 553 | —
Nestorius | `!suffered(word,divine)` | 431 | 553 Gregory101
Leo28 | `crucified(word,human)` | 431 Nestorius | 553 Gregory101
451 | `!suffered(word,divine)` | 431 Nestorius | Leo28 553 Gregory101
553 | `crucified(word,human)` | 431 Nestorius | Leo28 Gregory101

For either nature phrase, each of the first three copies lies one
answer from fusion and one from number. In the Cairo trial, for
example, the copy leaves both `Vincent14` and `681` OPEN. Restoring
OPPOSED at Vincent recovers fusion. Restoring it at the council
recovers number. Each of the last four copies lies three answers
from flesh and three from divinity.

Why do `451` and `553` appear together even in the shortest list of
oppositions? Both oppose fusion and the count of one. Withholding
`count(natures,two)` at either key alone gives **4, 4, 4** for both
nature phrases. As at Chalcedon, the [mapping of Anathemas 7–8 at
`553`](../../sources/06-one-nature/case.json#L25-L30) keeps the denial
of fusion independent of the count. The extra difference still leaves
two errors enough for a collision.

## Offline reproduction

```sh
python3.12 -B -m unittest tests.test_inquiry_error_correction
```

The test compares forward answers with backward search on the same
grants and acyclic rules. It covers 16 vectors of length 22 and all
11 within-phrase pairs, counting both registered forms of the nature
question. For each of 114 withdrawals it checks all 16 answers at the
affected key in both directions and recomputes the 11 distances.
It checks the copies above against both readings for all ten losses.
On the original vectors it checks every single deletion and all 66 single substitutions
per vector, then constructs boundary examples for each phrase. Larger
radii follow from the argument above. These are finite Python checks
and a counting argument. [Agda certificates](../../agda/README.md#what-the-check-establishes)
cover emitted judgments. They do not certify this table or its readings.
