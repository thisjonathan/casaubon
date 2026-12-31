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

Suppose the speaker expressly denies any such fusion. Has that
answered the council’s objection? Much depends on whether the
speaker still means to count exactly one nature. On our reading
of anathemas 7–8, the council counts two.

To see where the objections come apart, we put three readings
of “one nature” to three documents. Each column records what follows
under our rules from one *fragment*, the passages selected from a
single document. In this table SUPPORTED means that only the claim
follows, OPPOSED that only its denial follows and OPEN that neither
follows.

| Reading of “one nature” | `553` | `681` | `2014` |
| --- | --- | --- | --- |
| Union without fusion or division | SUPPORTED | OPEN | SUPPORTED |
| Fusion | OPPOSED | OPEN | OPPOSED |
| Exactly one nature | OPPOSED | OPPOSED | OPEN |

The two OPPOSED entries in 553 hide a difference in the argument.
We read anathemas 7–8 as rejecting fusion directly. To exclude
exactly one nature takes a further step. The editor’s rule for
exact counts makes one and two incompatible when they count the
same thing. A speaker who means only that divinity and humanity
are united without fusion or division can accept the count of two.
Indeed, the council’s affirmation of union and rejection of division
in anathemas 4–5, together with its rejection of fusion in 7–8,
give us the first reading.

Each later fragment supplies grounds for just one of the objections.
Immediately after its summary of the five synods, the
[Exposition of 680–681](../../sources/07-wills/README.md) counts two
natures. We read §§4–5 of the Cairo agreement of 2014 as excluding
fusion. If we pooled their premises, we would have both objections
again and lose sight of the difference between the two passages.

## What counts as a distinction?

Suppose a reader wrote OPPOSED beside “one nature” but left out
which reading was tested. If the verdict came from 553, we cannot
tell whether the reader tested fusion or a count of one. If it came
from the Exposition, it must have been the count. The selected
clauses leave fusion open. Their silence helps us recover the
reader’s question without telling us what the council thought
about fusion beyond those clauses. In Cairo the same verdict
identifies fusion because the count is open.

We call a fragment a *witness* to a distinction whenever it gives
two readings different verdicts. The Exposition and Cairo each
pass that test for fusion and number. The two different arguments
in 553 end in a tie.

How few of the 22 fragments would we need to distinguish the
readings of all seven registered [English phrases](../language.md)?
The [reading table](../readings/README.md) lets us choose witnesses
for a single phrase. Here we must choose them before we know
which phrase the reader has in mind.

We compare readings within each phrase. “One nature” and “one
incarnate nature” each have three readings, giving three pairs
apiece. Each of the other five phrases adds one pair, for eleven
comparisons in all.

## Why two become five

Consider “one will”. A speaker might be counting the capacities
for willing that belong to Christ’s natures or the wills of the
person who acts. Only two fragments distinguish these readings.
They are the very ones that separate fusion from number in the
opening table.

Neither helps us decide whether a speaker using *hypostasis* is
counting the divine essence shared by Father, Son and Spirit or
the persons who share it. Nor can either distinguish the claim
that Christ suffered in his humanity from the claim that he
suffered in his divinity. The table lists every witness to each
of these three distinctions.

| Comparison | Documents with different verdicts |
| --- | --- |
| [One hypostasis](../studies/02-hypostasis.md) as essence or person | `362`, `Tert25`, `382`, `553` |
| [One will](../studies/07-wills.md) as natural or personal | `681`, `2014` |
| [God suffered](../studies/04-ephesus.md) in humanity or divinity | `431`, `Nestorius`, `Cyril12`, `Leo28`, `451`, `553`, `Gregory101` |

If we have room for just two fragments, one place must go to
`681` or `2014` for wills. Only `553` appears in both remaining
rows, so it must take the other place. The same lists serve for
“three hypostases” and “two wills”. In both forms of the nature
question, `553` distinguishes union from each rival while its
companion separates fusion from number. **These are the only two
pairs that suffice for all eleven comparisons.**

Now suppose we chose `553` and `681` and lost `553`. Adding Cairo
would restore every distinction about nature, yet we would still
have no way to tell the readings of *hypostasis* apart or to
distinguish the two claims about suffering. The gaps are the same
if we start with Cairo and add `681`. How many fragments must we
keep from the outset to withstand the loss of any one?

To survive a loss, each comparison needs at least two witnesses.
With two, we can lose either and still tell the readings apart.
That gives us six places to fill across the three rows. Only
`553` can fill two places at once, so without it we would need
six fragments. With it we need at least **five**. We must keep
both witnesses for wills and choose one more witness each for
hypostasis and suffering.

The opening table shows why the nature questions cost us nothing
extra. Both `553` and `2014` distinguish union from each rival,
and both `681` and `2014` separate fusion from number. This holds
for both forms of the phrase. We can therefore choose any of the
three remaining witnesses for hypostasis and any of the six for
suffering. That gives **18** minimum selections of five.

Losing both `681` and `2014` would leave the entire collection
without a witness to the distinction between the readings of
“one will”. Losing Cairo alone costs us something subtler.
Although both fragments rule out one natural will, only Cairo
§8 affirms one personal will. With the Exposition alone we can
still distinguish the readings, but the personal count is OPEN.

## What if only explicit disagreement counts?

A reader who insists that the same fragment support one reading
and oppose the other must therefore keep Cairo for “one will”.
For fusion and number even the full collection falls short.
No fragment among the 22 supports either reading on its own,
so wherever their verdicts differ, one meets a denial and the
other meets silence. The stricter test loses precisely this
comparison in both forms of the phrase.

The speaker who disclaims fusion still faces the council’s count
of two if “one” means exactly one nature. What changes is the
use we can make of the Exposition. It sustains the objection to
the count, but to pass the stricter test it would also have to
affirm fusion. The prominence of 553 in our smallest selections
depends on the passages as we have read them and on what we count
as a distinction. It gives us no ranking of the councils’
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
