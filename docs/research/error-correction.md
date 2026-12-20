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

## Offline reproduction

```sh
python3.12 -B -m unittest tests.test_inquiry_error_correction
```

The test compares forward answers with backward search on the same
grants and acyclic rules. It covers 16 vectors of length 22 and all
11 within-phrase pairs, counting both registered forms of the nature
question. It checks every single deletion and all 66 single substitutions
per vector, then constructs boundary examples for each phrase. Larger
radii follow from the argument above. These are finite Python checks
and a counting argument. [Agda certificates](../../agda/README.md#what-the-check-establishes)
cover emitted judgments. They do not certify this table or its readings.
