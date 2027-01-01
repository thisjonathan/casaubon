# How much of the triangle can a reader recover from the excerpts?

Constantinople II speaks of “the sufferings which he voluntarily
underwent in the flesh” (Anathema 3, Papal Encyclicals). Yet a
reader following the links in the Greek and Latin catalog can
trace only one side of the [triangle of agreements](agreement-topology.md#three-witnesses-three-grounds)
between the council of 553, Cyril of Alexandria, and Gregory of
Nazianzus. The catalog links both writers to the claim that the
Word suffered in the flesh.

Even that one side takes some reading. In the
[catalog entry for Cyril’s Twelfth Anathema](../../sources/catalog.json#L125-L141),
*παθόντα* and *ἐσταυρωμένον*, “having suffered” and “having been
crucified,” both describe the Word in the flesh. In the
[entry for Gregory’s Letter 101](../../sources/catalog.json#L175-L190),
*παθητὸν σαρκί* describes Christ as *capable* of suffering in the
flesh. Both Greek extracts follow Early Church Texts. To cite
Gregory alongside Cyril for the event itself we must accept the
stronger [reading of the letter](../../sources/12-gregory/case.json#L8-L16)
to which the catalog links his adjective.

The council presents the opposite difficulty. We have words for
the event, but whom do the bishops mean by “he”? The catalog
supplies no links at all for the council. In the reference edition
we can infer the suffering from the crucifixion, though the
suffering itself is missing from the council’s premises. Neither
omission means that the bishops denied the suffering.

Five links from the reference edition restore the two sides
that involve the council. **The third side still depends on how
we read Gregory.** To see why, we can trace each link to its
passage and ask what the witnesses can now prove together.

## A parallel edition with five links restored

Each link assigns a premise, or **grant**, directly to a document.
We can withdraw each independently. For now we retain the catalog’s
reading of Gregory as a witness to Christ’s suffering, the Passion.
For the five additions we rely on the
[local excerpts and their editorial context notes](../../sources/_editions/README.md).
We did not consult the external editions credited there.

Two conditions in the Greek of Letter 101 at Apôtre begin with
someone else’s views. One imagines a reader who fails to acknowledge
Mary as *Theotokos*, Mother of God ([E04](../../sources/_editions/passages.json#L29-L37)),
the other someone who has put his hope in a man without a mind
([E05](../../sources/_editions/passages.json#L38-L46)). To hear Gregory’s
own voice we need the continuations. The notes report that he
excludes the first dissenter from divine fellowship and rebukes
the second. On that evidence we credit `Gregory101` with Mary’s
title (`theotokos(mary)`, **T**) and a human mind in the Word
(`mind(word)`, **M**). The [healing maxim](../../sources/12-gregory/README.md#map-the-passage)
that follows the second rebuke would by itself give us no such
affirmation of a mind.

In the [council’s record](../../sources/06-one-nature/case.json#L12-L34)
(`553`), the corresponding affirmation rests on “a rational and
intellectual soul” in Anathema 4 ([E09](../../sources/_editions/passages.json#L74-L82),
Papal Encyclicals). We take this to include a human intellect in
the humanity united to the Word. On Mary’s title the bishops come
closer to Gregory’s manner of argument. In Anathema 6
([E10](../../sources/_editions/passages.json#L83-L91), the Greek collection
at Azbyka) they too condemn a refusal to confess the title,
according to the context note. They already call Mary mother of
God in [Anathema 2](../../sources/_editions/passages.json#L56-L64)
(Papal Encyclicals). The two occurrences give us one grant of T
from one witness.

Neither point of agreement brings Cyril’s XII into the comparison.
For that we need the fifth link. In the New Advent translation of
Anathema 10, “our Lord Jesus Christ who was crucified in the flesh
is true God” ([E11](../../sources/_editions/passages.json#L92-L100)).
Where Cyril names the Word, the council names the Lord Jesus
Christ. Following the council mapping, we identify this Lord with
the incarnate Word and take flesh in both passages as the human
respect.

The fifth link records `crucified(word,human)` at `553`, the
same premise we took from Cyril’s second participle. From it
the [rule `cross`](../../casaubon/corpus.py#L72-L73) lets us infer that
the Word suffered in his humanity (`suffered(word,human)`, **P**).
We can cite both witnesses for the Passion without deciding whom
the pronoun in Anathema 3 refers to.

## Which pairs could we have tested?

Cyril’s two participles now give us two sides of the triangle.
He shares the suffering itself with Gregory and the crucifixion
with the council. Can Gregory and the council also establish P
on [grounds they share](theory.md#which-distinctions-between-presentations-matter-under-which-operations)?

Pooling their premises gives us both routes to P. Keeping only
the grants they share **before** drawing conclusions costs us
both. Gregory lacks the premise of crucifixion, and suffering
enters the council’s record only as a conclusion. The first
four links give them just two grants in common, Mary’s title
and a human mind in the Word. Even together these grants cannot
establish the Passion.

When we pair P with T, however, the title gives Gregory and the
council the third side. We draw an edge wherever two witnesses
can establish either claim from their common grants. To fill
the triangle, the grants common to all three must establish at
least one of the two claims. We have seen why P fails, and
Cyril’s XII supplies no title. Substituting M for T traces the
same three sides and leaves the same gap.

Other witnesses might still account for that perimeter. When we
add the boundaries of filled triangles, edges that occur twice
cancel over $\mathbf F_2$. The rank counts independent loops that
remain after we set aside all such boundaries. To see which pairs
leave a loop, we keep the same 22 document keys throughout and
count an affirmation or denial as a reachable **sign** if at least
one document establishes it on its own under the rules. An explicit
denial counts separately from the affirmation. A missing link
supplies neither.

| Direct evidence | Document–grant links | Reachable signs | Pairs of positive rank / unordered pairs | P with M | P with T |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Catalog links](../../casaubon/catalog.py#L84-L103) alone | 32 | 30 | 0 / 435 | Outside census | Outside census |
| Catalog plus the five links | 37 | 32 | 2 / 496 | 1 | 1 |
| All [registered mappings](../../sources/README.md#historical-catalog) | 114 | 65 | 2 / 2,080 | 1 | 1 |

**Neither Passion pair enters the count in the first row.**
The catalog makes P reachable, but no document there establishes
M or T. Restoring those two signs adds sixty comparisons with
the earlier signs and one with each other.
Only the two comparisons with P leave a loop. Including all
the registered grants adds no further independent loop in
either pair and reveals no other pair of positive rank.

The [marked-edge argument](agreement-topology.md#why-the-other-nineteen-witnesses-cannot-fill-the-triangle)
explains why the perimeter survives the extra evidence. Mark the
side joining Gregory to Cyril. Since XII supplies neither M nor T
and Gregory lacks crucifixion, the only ground a third witness
could share with both for either comparison is P itself. In both
larger inventories only Gregory and Cyril grant P directly. No
filled triangle can therefore contain the marked edge, so no sum
of triangle boundaries can contain it once, as our perimeter does.

A historian might object to the premise that makes this proof
work. Why count Gregory among the direct witnesses to the event
on the strength of a wider reading of his letter, yet pass over
the very words in which the council speaks of sufferings?

## What if the Passion is only implicit?

Both larger inventories inherit the catalog’s reading of Gregory.
There is no independent confirmation in [E12](../../sources/_editions/passages.json#L101-L109),
which repeats the catalog’s contrast between capacity for suffering
in flesh and impassibility in divinity. The letter does demand worship of “the
crucified” ([E06](../../sources/_editions/passages.json#L47-L55), Apôtre).
Even if he means the Word, we would still have to supply “in flesh”
from the adjective. Neither inventory credits Gregory with
crucifixion in the flesh.

If we withhold just P from Gregory, keeping the denial about
divinity intact, the human Passion is OPEN for this fragment.
Neither the event nor its denial follows under these rules.
The marked side joining Gregory to Cyril disappears.

If we keep the wider reading of Gregory instead, what turns on
Anathema 3, “the sufferings which he voluntarily underwent in
the flesh” ([E08](../../sources/_editions/passages.json#L65-L73), Papal Encyclicals)?
According to the context note, the canon rejects a division between
the worker of miracles and the sufferer. If that unity of subject
warrants taking “he” to be the Word, we can credit the bishops
directly with P. Their conclusions stay fixed because they could
already infer P from crucifixion. But now all three can cite the
event itself. The marked side survives as part of a filled triangle.

Either change alone gives rank zero for both pairs in each larger
inventory. One reading breaks the triangle and the other fills
it. In both trials Cyril still supplies P, and the first four
links still supply M and T. The catalog alone never let us
make either comparison.

## Check the comparison

The [census test](../../tests/test_v1_census.py) compares the
[minimal supports](../../casaubon/theory.py#L196-L217) and their
[suppliers](../../casaubon/agreement.py#L552-L558) with a separate
[calculation on intersections](../../tests/test_agreement_topology.py#L20-L57)
for every singleton, pair, and triple of documents. These suffice for
[first homology](agreement-topology.md#how-the-calculation-works).
From the repository root run

```sh
python3 -B -m unittest -v tests.test_v1_census
```
