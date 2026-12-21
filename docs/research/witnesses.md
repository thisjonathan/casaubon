# Which witnesses distinguish the readings?

[Research questions](README.md) · [Vocabulary](../language.md) · [Source notes](../../sources/README.md)

Could a reader of the [anathemas of 553](../../sources/06-one-nature/README.md)
deny any fusion of divinity and humanity and still meet an objection
to the formula “one nature”? On our reading of anathemas 7–8, much
depends on what the reader means by “one”. If the formula describes
a union that admits neither fusion nor division, the denial of fusion
is part of the case for it. If the formula counts exactly one nature,
the council’s count of two still stands in the way.

The council thus opposes fusion and the numerical reading on different
grounds. The two later witnesses in the table bring the difference
to light in complementary ways. With either of them alongside 553 we
can distinguish every pair of readings of the same phrase in the
collection, even for phrases about hypostasis, will and suffering.
Yet preserving those distinctions after the loss of any one fragment
takes five witnesses.

| Reading of “one nature” | `553` | `681` | `2014` |
| --- | --- | --- | --- |
| Union without fusion or division | SUPPORTED | OPEN | SUPPORTED |
| Fusion | OPPOSED | OPEN | OPPOSED |
| Exactly one nature | OPPOSED | OPPOSED | OPEN |

The [Exposition of 680–681](../../sources/07-wills/README.md) counts
two natures in the passage following the summary of the five synods.
That gives us the same objection to the numerical reading as in 553,
though the selected clauses leave fusion undecided. In our reading of
the Cairo agreement of 2014, §§4–5 supply the other objection. They
exclude fusion while leaving the count open. Pooling the premises
would obscure which objection each witness can sustain on its own.
That same attention to what each fragment leaves undecided will matter
when we come to the two readings of “one will”.

## What counts as a distinction?

For any two readings we count a witness if the verdicts in its column
differ. In 553 the denial of fusion is direct and the denial of exactly
one nature follows by inference, yet the two OPPOSED entries tie.
In 681 the contrast between OPEN and OPPOSED counts. Here OPEN means
that neither fusion nor its denial follows from the selected clauses
under the rules in use. It leaves the council’s views beyond those
clauses undecided.

The seven registered [English phrases](../language.md) give rise to
eleven comparisons between meanings of the same phrase, including those
that recur in both forms of “one nature”. Where the
[reading table](../readings/README.md) asks how few columns suffice for
a single phrase, we need one selection from the 22 fragments that will
serve for all seven.

To survive the loss of one fragment, each comparison needs at least two witnesses.
If we lost the sole witness to a distinction in our selection, the
readings would tie in every remaining column. With two distinct witnesses
we could lose either and still appeal to the other. The size of the
selection therefore turns on how often the same fragment can serve
for several comparisons.

## Why two become five

The two later witnesses in the opening table turn out to be the only
fragments that distinguish a single natural will from a single personal
will. Neither can help us with hypostasis or suffering. The lower bounds
follow from the way the three lists below overlap. Each list is complete
for its comparison.

| Comparison | Documents with different verdicts |
| --- | --- |
| [One hypostasis](../studies/02-hypostasis.md) as essence or person | `362`, `Tert25`, `382`, `553` |
| [One will](../studies/07-wills.md) as natural or personal | `681`, `2014` |
| [God suffered](../studies/04-ephesus.md) in humanity or divinity | `431`, `Nestorius`, `Cyril12`, `Leo28`, `451`, `553`, `Gregory101` |

Once we have chosen `681` or `2014` for wills, a selection of two
must cover both hypostasis and suffering with its remaining witness.
Only `553` occurs in both lists. In the opening table it distinguishes
union from each of the other readings, while either witness on wills
separates fusion from number. Both pairs continue to work when the
question changes from one hypostasis to three or from one will to two.
These are therefore the only two successful pairs.

To withstand a loss we must fill two places in each of the three rows.
Of those six places only two can go to the same fragment, since `553`
alone occurs twice. That leaves at least five distinct fragments. To
attain five we must use `553` for both hypostasis and suffering and
take both witnesses on wills.

The opening table shows why these three already suffice for both forms
of the nature question even after a loss. Where `553` distinguishes
union from fusion and from number, `2014` does so too. Where `553`
leaves fusion and number tied, `681` and `2014` both distinguish them.
We are free, then, to choose any of the three remaining witnesses on
hypostasis and any of the six on suffering. The choices are independent,
giving **18** minimum selections.

Even the entire collection would lose the distinction in the middle
row if both `681` and `2014` disappeared. Yet the two witnesses earn
their places on different grounds. Both exclude one natural will,
but only Cairo §8 affirms one personal will. The selected clauses of
the Exposition leave that question open.

## What if only explicit disagreement counts?

For a reader seeking a witness who supports one reading and opposes
the other, only Cairo now qualifies on the question of a single will.
The Exposition’s silence on the personal count cannot do the work of
Cairo’s affirmation. What becomes of the distinction with which we
began if we require the same degree of disagreement there?

Neither fusion nor an exact count of one nature receives support in
any of the 22 fragments considered separately. Wherever the verdicts
differ, then, one reading meets a denial and the other meets silence.
Once we set that difference aside, the distinction disappears in both
forms of the phrase, however many of these witnesses we consult.

The two objections in 553 retain their different grounds whichever
test we adopt. What changes is whether another witness can show the
difference by sustaining just one objection. The prominence of 553 in
the smallest selections thus depends both on which claims an editor
represents in each fragment and on what counts as a difference between
answers. It gives us no ranking of the councils’ historical authority.

## Reproduction

The first command reproduces the opening table with the grounds for
each verdict. The [test](../../tests/test_research_witnesses.py) computes
the consequences of each fragment separately and enumerates selections
in order of size through the first successful size for each requirement.
It checks every single deletion from the five-member selections and
identifies the comparisons that fail under the stricter definition of
disagreement. Both commands run offline from the repository root.

```sh
python3 -m casaubon.readings 'one nature' 553 681 2014
python3 -m unittest tests.test_research_witnesses
```
