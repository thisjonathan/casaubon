# Which witnesses distinguish the readings?

[Research questions](README.md) · [Vocabulary](../language.md) · [Source notes](../../sources/README.md)

What objection could the [anathemas of 553](../../sources/06-one-nature/README.md)
raise against a reader who speaks of “one nature” but denies any
fusion of divinity and humanity? On our reading of anathemas 7–8, the
answer turns on the force of “one”. If the formula describes a union
without fusion or division, denying fusion helps make the case for
the formula. If it counts exactly one nature, a difficulty remains.
The council counts two.

Although the council rejects fusion and the numerical reading on
different grounds, the two objections look alike in the council’s
column. Either of the later witnesses brings the difference into view.
With either one alongside 553 we can distinguish every pair of
readings of the same phrase in the collection, even when the subject
is hypostasis, will or suffering. Yet to keep all those distinctions
after the loss of any one fragment, we need five witnesses.

| Reading of “one nature” | `553` | `681` | `2014` |
| --- | --- | --- | --- |
| Union without fusion or division | SUPPORTED | OPEN | SUPPORTED |
| Fusion | OPPOSED | OPEN | OPPOSED |
| Exactly one nature | OPPOSED | OPPOSED | OPEN |

In the passage following the summary of the five synods, the
[Exposition of 680–681](../../sources/07-wills/README.md) counts two
natures. The numerical reading thus meets the same objection as in
553, while the selected clauses leave fusion undecided. In our
reading of the Cairo agreement of 2014, §§4–5 reverse the pattern.
They exclude fusion but leave the count open. If we pooled the
premises of the two later witnesses, we would recover both objections
and lose sight of which one each fragment sustains on its own.
The same risk attends the two readings of “one will”. The witnesses
agree on the natural count, but only Cairo supplies a personal count.

## What counts as a distinction?

We count a fragment as a witness to a distinction whenever the two
readings receive different verdicts in its column. In 553 the denial
of fusion is direct, whereas the denial of exactly one nature follows
from the count of two. For all the difference in their grounds, the
two OPPOSED entries tie. In 681, by contrast, OPEN and OPPOSED count
as different answers. OPEN here means that neither fusion nor its
denial follows from the selected clauses under the rules in use.
It tells us nothing about the council’s position beyond those clauses.

The seven registered [English phrases](../language.md) yield eleven
comparisons between readings of the same phrase, counting each form
of “one nature” separately. The [reading table](../readings/README.md)
asks how few columns suffice for a single phrase. Here we want one
selection from the 22 fragments that will serve for all seven.

To survive the loss of one fragment, each comparison needs at least two witnesses.
Where a single column makes the difference, losing it leaves the
readings tied in every remaining column. With two distinct witnesses
we can lose either and still appeal to the other.
How many fragments we need in all depends on how often a witness to
one distinction can serve for another.

## Why two become five

The two later witnesses that separate fusion from number in the
opening table are the only fragments in the collection that distinguish
one natural will from one personal will. Neither helps with hypostasis
or suffering. The table gives the complete list of witnesses for each
of these three comparisons.

| Comparison | Documents with different verdicts |
| --- | --- |
| [One hypostasis](../studies/02-hypostasis.md) as essence or person | `362`, `Tert25`, `382`, `553` |
| [One will](../studies/07-wills.md) as natural or personal | `681`, `2014` |
| [God suffered](../studies/04-ephesus.md) in humanity or divinity | `431`, `Nestorius`, `Cyril12`, `Leo28`, `451`, `553`, `Gregory101` |

If two witnesses are to suffice, one must be `681` or `2014` for
wills. The other must therefore appear on the lists for both
hypostasis and suffering. Only `553` does. In both forms of the
nature question, `553` distinguishes union from each of its rivals,
while the witness we chose for wills separates fusion from number.
Since the same lists apply when we pass from one hypostasis to three
or from one will to two, these are the only two successful pairs.

To keep every distinction after a loss, we need two witnesses in each
of the three rows. That makes six places to fill. Only `553` can fill
two of them, one for hypostasis and one for suffering, so we need at
least five distinct fragments. To attain that minimum we must use
the council in both rows and take both witnesses on wills.

The opening table shows why the nature readings impose no further
constraint. In both forms of the phrase, `553` distinguishes union
from fusion and from number, as does `2014`. Where `553` leaves
fusion and number tied, both `681` and `2014` break the tie. Those
three fragments alone thus preserve every distinction about nature
after a loss. Any of the three remaining witnesses for hypostasis
can go with any of the six for suffering, giving **18** minimum
selections.

If we lost both `681` and `2014`, no fragment in the collection would
distinguish the two readings of a single will. Losing Cairo alone
would leave us with a distinction that depends on silence. Although
both witnesses exclude one natural will, only Cairo §8 affirms one
personal will. The selected clauses of the Exposition leave the
personal count open.

## What if only explicit disagreement counts?

A reader who requires support for one reading and opposition to the
other can now appeal only to Cairo on the question of a single will.
The Exposition’s silence on the personal count cannot take the place
of Cairo’s affirmation. How much of the opening comparison survives
if we apply the same test to fusion and number?

No fragment among the 22, taken on its own, supports either fusion
or an exact count of one nature. Wherever the verdicts differ, one
reading meets a denial and the other meets silence. Once we discount
that difference, even the full collection fails to distinguish
fusion from number in either form of the phrase.

The reader who disclaims fusion still faces the council’s count of
two if the formula is meant numerically. What changes with the test
is whether a later witness can bring out the difference between the
two objections in 553 by sustaining just one of them. The place of
553 in the smallest selections thus depends both on which claims an
editor represents in each fragment and on what we count as a
difference between answers. It gives us no ranking of the councils’
historical authority.

## Reproduction

Both commands run offline from the repository root. The first gives
the opening table and the grounds for each verdict. The
[test](../../tests/test_research_witnesses.py) derives the consequences
of each fragment separately. For each requirement it examines
selections in increasing order of size, finishing with all selections
of the first successful size. It checks every single deletion from
each qualifying five-member selection and identifies the comparisons
that fail under the stricter definition of disagreement.

```sh
python3 -m casaubon.readings 'one nature' 553 681 2014
python3 -m unittest tests.test_research_witnesses
```
