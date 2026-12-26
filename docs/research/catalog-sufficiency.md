# Can the excerpts preserve a distinction while losing its grounds?

Chalcedon’s final confession describes Christ *ἐν δύο φύσεσιν*,
“in two natures” in the [catalog gloss](../../sources/catalog.json#L156-L174).
The adverbs that follow exclude confusion and division. Does a reader
who has those exclusions already have an affirmation of union? The
answer matters even if the reader can still tell two senses of “one
nature” apart.

The catalog entry `chalcedon-natures` links the numeral to an exact
count and the four adverbs to separate denials of fusion, change,
division and separation. The [wider reading of the Definition](../../sources/05-chalcedon/case.json)
at `451` also grants `union`. In the [calculus](../../casaubon/corpus.py)
the qualified union expressed by `united` requires that premise together
with `!fusion` and `!divided`. A reader who takes the qualifications
themselves to affirm a union could supply the missing premise here.
That would recover the wider answer without changing a single comparison
among the three readings.

| Evidence at 451 | Qualified union | Fusion | Exactly one nature |
| --- | --- | --- | --- |
| Final confession and exclusions | SUPPORTED | OPPOSED | OPPOSED |
| Excerpt links alone | OPEN | OPPOSED | OPPOSED |

Both rows set union apart. Only the first gives a reason to affirm it.
In the second, neither sign of qualified union follows from the selected
premises. Fusion still meets a direct denial and the count of two still
excludes one. OPEN records the limits of this fragment under these rules.
The Greek comes from the local transcription of the [Early Church Texts
edition](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml).
I used the local mappings and source notes throughout. The external
editions remain unconsulted.

## Which differences survive elsewhere?

If so little of Chalcedon suffices, perhaps the catalog retains every
distinction somewhere. The [coverage audit](../coverage/README.md)
counts direct links, and [the closure comparison](../../casaubon/coverage.py)
already identifies changed answers. The [witness theorem](observations.md)
makes the collection test a union of the distinctions obtained separately
at each key. What remains to find is how far the catalog lies from
recovering **who makes each distinction**, and how much more evidence
would recover what each witness says.

For this synthetic comparison each of the 22 fragments receives exactly
the union of the direct grants linked to its key across the 24 catalog
entries. An unrepresented key receives nothing. No other witness can
supply its premises. After inference the 32 linked grants out of 114
retain 47 of 177 signed conclusions, counting each sign once per key.
An explicit denial counts as a sign in its own right. Of 704 questions
about readings, 632 keep their answers. That figure includes unchanged
silences and counts both orientations of each of 16 phrase and sense
combinations at each key. Asking the negative reverses the roles of
the signs, so it adds no new test of equality.

Among the seven phrases there are eleven unordered pairs of rival
readings, counting “one nature” and “one incarnate nature” separately.
The excerpts distinguish **nine of eleven** somewhere, but preserve
only **14 of 41** instances of a witness distinguishing a pair. They
introduce no new ones. The two losses across the whole collection are
“one will” and “two wills”. Neither [Constantinople III nor Cairo](../../sources/07-wills/README.md)
has a linked excerpt.

Restoring just `count(naturalwills,two)` from the Exposition on natural
volitions at `681` answers both questions on the natural reading while
leaving both personal counts open. Among the other 81 omitted grants,
only the same count at `2014` and `count(personalwills,one)` there
each suffice on their own. The last reverses which reading
receives an answer. Restoring either count alone from Cairo §8, p. 5
would therefore suffice to distinguish the readings while obscuring
the agreement’s attribution of **both** counts. The [withdrawal
study](fragile-readings.md) keeps them together when it removes whole
passages. Here the unit of restoration is one document and grant.

## When can the answer change without changing the distinction?

At a single witness, readings of a phrase fall into groups according
to their full verdict. Since none of the full fragments yields both
signs of a claim, restricting the premises can only leave a verdict
intact or turn it into OPEN. If any answers change, the grouping
survives exactly when **one whole group changes to OPEN and no
reading was already OPEN**.

Indeed, losing only part of a group splits a tie. Losing two groups,
or one alongside an existing OPEN, merges different answers. Conversely,
moving one whole group to an unused OPEN changes only its label.
This argument uses monotonicity of signed inference and would fail
if BOTH could shrink to either single sign. It explains why Chalcedon
can lose the affirmation, yet the count at `681` cannot disappear
without losing the distinction about will.

There is a further hazard in restoring evidence piecemeal. At
[Constantinople II, anathemas 7–8](../../sources/06-one-nature/case.json)
(`553`), restoring only `!fusion` separates fusion from exactly one
nature. Restoring `count(natures,two)` as well makes both OPPOSED
again. Adding a witness preserves earlier distinctions. Adding a
premise within a witness need not.

## What would restore the record?

The first cost below requires exactly the original ties and differences
at each key. The second requires the original verdict of every reading.
Trials count subsets of missing grants occurring in proofs of either
sign of a reading. The other fifteen keys each require one trial with
no additions.

| Key | Trials | Linked differences | Full differences | Grants for differences | Grants for verdicts |
| --- | ---: | ---: | ---: | ---: | ---: |
| 362 | 4 | 0 | 2 | 1 | 2 |
| 382 | 4 | 0 | 2 | 1 | 2 |
| 431 | 8 | 0 | 1 | 1 | 3 |
| 451 | 4 | 4 | 5 | 1 | 2 |
| 553 | 128 | 0 | 7 | 4 | 7 |
| 681 | 4 | 0 | 6 | 2 | 2 |
| 2014 | 32 | 0 | 8 | 4 | 5 |

Chalcedon needs one addition even though all its distinctions about
nature survive. The missing difference concerns suffering. The
Definition’s exclusions supply `!suffered(word,divine)`, leaving
suffering in the flesh open. Recovering the verdict on union costs
the second grant. At Cairo the extra grant instead restores whichever
count of will the cheaper record omitted.

Since choices at different keys are independent, every local minimum
is a lower bound on that key’s contribution and the local solutions
can be combined. **Fourteen grants** suffice in sixteen minimum ways
to recover the comparisons. The choice between the two counts at
Cairo has three counterparts. At [Alexandria](../../sources/02-hypostasis/case.json)
(`362`), in the [synodal letter](../../sources/03-constantinople/case.json)
(`382`) and at `553`, either one essence or three hypostases suffices to
distinguish the readings of both hypostasis phrases. These four
independent choices disappear when the answers themselves matter.
**Twenty-three grants** are then needed in a unique minimum.

The [test](../../tests/test_inquiry_catalog_sufficiency.py) follows
every possible last rule back to direct premises, including alternative
proofs of direct grants. Any proof after restoration is also a proof
in the full mapping, so an omitted grant outside these leaves cannot
help. Forward inference checks all 199 local subsets through the last
subset at each key, with no early cutoff. These are calculations on
the registered rules and hypothetical restrictions of the mappings.
The [Agda certificates](../../agda/README.md) cover their emitted
contexts. They do not certify these replacements or settle how to read
the four adverbs.

```sh
python3.12 -B -m unittest tests.test_inquiry_catalog_sufficiency
```
