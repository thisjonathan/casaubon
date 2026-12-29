# Which witnesses distinguish the readings?

[Research questions](README.md) · [Vocabulary](../language.md) · [Source notes](../../sources/README.md)

When a speaker says that Christ has “one nature”, does “one” describe
how his divinity and humanity are united, or does it tell us how many
natures he has? The [anathemas of 553](../../sources/06-one-nature/README.md)
show what hangs on the answer. In the seventh of these formal
condemnations, the Second Council of Constantinople objects to
dividing Christ into separate subjects on the strength of the
distinction between his natures. In the eighth, the objection is
to making a single substance out of divinity and humanity.

Suppose the speaker expressly denies any such fusion. On our reading
of anathemas 7–8, that denial helps make the case for a union in
which divinity and humanity remain distinct without dividing Christ.
But if the speaker means exactly one nature, a difficulty remains.
The council counts two.

To see what the objection turns on, we put three readings of the
phrase to each of three documents. Each column records what follows
under our rules from one *fragment*, the passages selected from a
single document. In this table a reading is SUPPORTED if we can
derive the claim and OPPOSED if we can derive its denial. Where we
can derive neither, we write OPEN. In that sense a fragment can be
silent even on a subject the council discusses.

| Reading of “one nature” | `553` | `681` | `2014` |
| --- | --- | --- | --- |
| Union without fusion or division | SUPPORTED | OPEN | SUPPORTED |
| Fusion | OPPOSED | OPEN | OPPOSED |
| Exactly one nature | OPPOSED | OPPOSED | OPEN |

The last two readings both meet opposition in 553, but for different
reasons. We take the council to reject fusion directly. To rule out
exactly one nature we need a further step, the editor’s rule that
two different exact counts of the same thing are incompatible.
That rule poses no difficulty for a speaker who means only that
divinity and humanity are united without fusion or division. The
support for this reading in the first row draws on anathemas 4–5
as well as 7–8.

The later fragments let us see each objection in isolation. Just
after its summary of the five synods, the
[Exposition of 680–681](../../sources/07-wills/README.md) counts two
natures. That rules out a count of one, but the selected clauses
leave fusion open. On our reading of §§4–5 of the Cairo agreement
of 2014, the reverse holds. They exclude fusion and leave the count
open. Pooling the two fragments would give us both objections again
and conceal the difference between them.

## What counts as a distinction?

A fragment witnesses a distinction whenever it gives two readings
different verdicts. By this test the two OPPOSED entries in 553
tie, however different the grounds for them. In 681, by contrast,
OPEN and OPPOSED count as different answers. That makes silence
part of the evidence for distinguishing the readings. It tells us
nothing about the council’s position beyond the selected clauses.

The same issue arises with “one will”. A passage can settle how
many capacities for willing belong to Christ’s natures while leaving
open how many wills to ascribe to the person who acts. We want to
know whether the documents that distinguish the readings of one
phrase can do the same for all seven registered [English phrases](../language.md).

There are eleven comparisons to make. Each of the two forms of
“one nature” has three readings and hence three pairs, while each
of the other five phrases has just one pair. The [reading table](../readings/README.md)
asks how few documents suffice for a single phrase. Here we need
one selection from the 22 fragments that works for all seven.

The council of 553 and either later witness suffice. The reason also
explains why it takes five fragments to keep every distinction after
losing any one of them. The council does two jobs that no other
fragment can do together. If we lose it, we need a different
replacement for each job.

## Why two become five

One job is to distinguish two senses of *hypostasis*. A speaker might
be counting the divine essence shared by Father, Son and Spirit, or
the persons who share it. The other job is to distinguish the claim
that Christ suffered in his humanity from the claim that he suffered
in his divinity. Neither later witness helps with either question.

Yet the very two fragments that separate fusion from number in the
opening table are the only witnesses to the distinction between one
natural will and one personal will. The table lists every witness
to each of these three distinctions.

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

Imagine losing `553` from either pair. Even if we had kept both
witnesses for wills, we would have no witness left for hypostasis
or suffering. We need a second witness for hypostasis and another
for suffering. We also need both witnesses for wills in case we
lose one of them.

Leaving `553` out from the start would cost us even more. To survive
the loss of one fragment, each comparison needs at least two witnesses.
Without `553` the three lists have no overlap, so we would need six
different fragments. Keeping `553` lets us fill two of those six
places with one document. Five is therefore the least we can hope for.

To see why five suffice, return to the opening table. Both `553`
and `2014` distinguish union from fusion and from number. Where
`553` leaves fusion and number tied, both `681` and `2014` break
the tie. The same holds for the other form of the phrase. Those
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
