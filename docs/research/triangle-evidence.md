# How much of the triangle can a reader recover from the excerpts?

Gregory of Nazianzus calls Christ *παθητὸν σαρκί*, capable of
suffering in the flesh. Cyril of Alexandria asks his readers to
confess that the Word *suffered* in the flesh. Even if we grant
that Gregory has the event in view, a reader following the links
in the Greek and Latin catalog can recover only part of the
[triangle of agreements](agreement-topology.md#three-witnesses-three-grounds).
The link between the two authors survives. Where has the council of
553 gone?

The [catalog entry for Cyril’s Twelfth Anathema](../../sources/catalog.json#L125-L141)
gives both *παθόντα* and *ἐσταυρωμένον*, “having suffered” and
“having been crucified.” Each describes the Word in the flesh.
The [entry for Gregory’s Letter 101](../../sources/catalog.json#L175-L190)
distinguishes the capacity expressed by the adjective from the
event attributed to Christ in the [reading of the letter](../../sources/12-gregory/case.json#L8-L16).
Both Greek extracts follow Early Church Texts. The catalog links
Gregory to that stronger reading, yet supplies no links at all for
Constantinople II. The difference matters even before we decide
whether the reading is persuasive.

## A parallel edition with five links restored

Keep the catalog’s reading of the Passion for now. A **grant** is a
premise an editor assigns directly to a document. We can restore
five such assignments from the reference edition by following the
[local excerpts and their editorial context notes](../../sources/_editions/README.md).
Each restoration can be withdrawn independently. The excerpts below
come from the editions named in the packet. No external text was
recollated for this comparison.

In the Greek of Letter 101 at Apotre, Gregory begins two conditions
by describing views he rejects. [E04](../../sources/_editions/passages.json#L29-L37)
mentions someone who fails to acknowledge Mary as *Theotokos*,
Mother of God. [E05](../../sources/_editions/passages.json#L38-L46)
speaks of someone who has put his hope in a man without a mind.
The notes supply the force of the continuations, exclusion in the
first case and rebuke in the second. Taking these rebukes as evidence
of what Gregory requires his readers to confess, we credit `Gregory101` with
the title (`theotokos(mary)`, **T**) and a human mind in the Word
(`mind(word)`, **M**). The [healing maxim](../../sources/12-gregory/README.md#map-the-passage)
that follows would by itself give us no such affirmation of a mind.

The [council’s record](../../sources/06-one-nature/case.json#L12-L34)
lets us ask whether Gregory shares either commitment with
the bishops. For `553` we take “a rational and intellectual soul”
in Anathema 4 ([E09](../../sources/_editions/passages.json#L74-L82),
Papal Encyclicals) to include a human intellect in the humanity
united to the Word. That supplies **M**. For **T** we follow
Anathema 6 ([E10](../../sources/_editions/passages.json#L83-L91),
the Greek collection at Azbyka). The context note identifies the
refusal to confess the title as the target of the condemnation.
The mention of Mary as mother of God in [Anathema 2](../../sources/_editions/passages.json#L56-L64)
(Papal Encyclicals)
offers another place to read the title, but gives us no second
document or extra grant.

Neither point of agreement brings Cyril’s XII into the comparison.
For that we need the fifth link. In the New Advent translation of
Anathema 10, “our Lord Jesus Christ who was crucified in the flesh
is true God” ([E11](../../sources/_editions/passages.json#L92-L100)).
Following the council mapping, we identify the Lord named here with
the incarnate Word and take flesh as the human respect. We enter
`crucified(word,human)` at `553`. The [rule `cross`](../../casaubon/corpus.py#L72-L73)
then gives us the Passion (`suffered(word,human)`, **P**).
This fifth link adds a witness to a claim already available from Cyril.

## Which pairs could we have tested?

For each of the same 22 document keys, begin with its direct grants
and add everything the rules entail. A sign enters the count if at
least one document reaches it on its own. An explicit denial counts
separately. A missing link supplies no denial.

To [compare grounds](theory.md#which-distinctions-between-presentations-matter-under-which-operations),
intersect the direct grants before drawing consequences. Pooling
would let one witness supply a premise the others lack. For a
pair of signs, draw an edge if two witnesses can establish either
sign this way. Fill a triangle if all three can establish one and
the same sign together from their common grants. The rank counts
independent loops left after cancelling boundaries of filled
triangles in pairs, over $\mathbf F_2$.

| Direct evidence | Document–grant links | Reachable signs | Pairs of positive rank / unordered pairs | P with M | P with T |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Catalog links](../../casaubon/catalog.py#L84-L103) alone | 32 | 30 | 0 / 435 | Outside census | Outside census |
| Catalog plus the five links | 37 | 32 | 2 / 496 | 1 | 1 |
| All [registered mappings](../../sources/README.md#historical-catalog) | 114 | 65 | 2 / 2,080 | 1 | 1 |

**The first row loses both questions.** Neither M nor T is reachable
anywhere in that inventory. The zero describes the pairs we could
still form from the other signs. Restoring the five links adds just
M and T to the vocabulary, hence sixty comparisons with the earlier
signs and one with each other. Only their respective pairings with
P leave a loop.

Why do the last two rows agree despite the extra evidence? In both,
Gregory and Cyril share P directly, while Cyril and the council
share crucifixion. Gregory and the council can each establish P,
but their common grants cannot. They close the circuit either by
M or by T. These are two ways of tracing the same three sides.
The [marked-edge argument](agreement-topology.md#why-the-other-nineteen-witnesses-cannot-fill-the-triangle)
applies unchanged. Since Gregory lacks crucifixion and XII supplies
neither M nor T, a third witness would have to grant P directly to
join their edge in a filled triangle. Only Gregory and Cyril do so.
No filled triangle
can contain their shared Passion edge, so no sum of boundaries can
contain it once. This explains survival in both inventories. The
calculation establishes that no other independent loop occurs in
either pair and no other pair has positive rank.

## What if the Passion is only implicit?

The two larger inventories agree in part because they inherit the
same decision about Gregory. [E12](../../sources/_editions/passages.json#L101-L109)
repeats the catalog’s contrast of flesh and divinity. It gives no
independent evidence for the event. If we withhold just P from
Gregory, leaving the denial about divinity intact, the human Passion
is OPEN for that fragment under these rules. Neither the event nor
its denial follows. The letter also speaks
of worshipping “the crucified” ([E06](../../sources/_editions/passages.json#L47-L55),
Apotre). To use that phrase as a grant of crucifixion in the flesh
we would have to supply both the identification and the respect.
Neither inventory makes that further move.

Return Gregory to the reference reading and consider instead what
the council leaves implicit in its formal record. Anathema 3 speaks
of “the sufferings which he voluntarily underwent in the flesh”
([E08](../../sources/_editions/passages.json#L65-L73), Papal Encyclicals).
If the rejection of a division between miracle worker and sufferer
warrants attributing those sufferings directly to the Word, all
three can cite the event itself. The council already reached P by
crucifixion, so its conclusions stay fixed.

Either change alone gives rank zero for both pairs in each larger
inventory. With Gregory’s more cautious reading the Gregory–Cyril
side disappears. With the fuller reading of 553 it belongs to a
filled triangle. In both trials M, T and P remain available for
comparison. That is how we can tell either change of reading from
the loss of coverage in the first row.

## Check the comparison

The [census test](../../tests/test_v1_census.py) compares the
[minimal supports](../../casaubon/theory.py#L196-L217) and their
[suppliers](../../casaubon/agreement.py#L552-L558) with a separate
[calculation on intersections](../../tests/test_agreement_topology.py#L20-L57)
for every singleton, pair and triple of documents. These suffice for
[first homology](agreement-topology.md#how-the-calculation-works).
From the repository root run

```sh
python3 -B -m unittest -v tests.test_v1_census
```
