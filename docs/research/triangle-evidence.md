# How much of the triangle can a reader recover from the excerpts?

In 553 the bishops at Constantinople II spoke of “the sufferings which he voluntarily
underwent in the flesh” (Anathema 3, Papal Encyclicals). Whom did they mean by “he”?
To cite this clause alongside Cyril of Alexandria’s account of
the Word’s suffering in the flesh, we need to know whether the
bishops and Cyril have the same sufferer in view.

In the [catalog entry for Cyril’s Twelfth Anathema](../../sources/catalog.json#L125-L141),
Cyril names the Word. The two participles, *παθόντα* and
*ἐσταυρωμένον*, “having suffered” and “having been
crucified,” describe what happened to him in the flesh.

With Gregory of Nazianzus the question is whether the words
describe an event at all. In the [entry for Gregory’s Letter 101](../../sources/catalog.json#L175-L190),
*παθητὸν σαρκί* describes Christ as *capable* of suffering in
the flesh. Both Greek extracts follow Early Church Texts.

The Greek and Latin catalog links both Cyril and Gregory to the
claim that the Word actually suffered in the flesh. For Gregory
that link depends on a
[reading of the letter](../../sources/12-gregory/case.json#L8-L16)
that goes beyond what the adjective alone warrants.

The catalog supplies no links at all for the council. In the
reference edition the editor credits the bishops with the Word’s
crucifixion in the flesh. We can infer his suffering from that
premise, though the suffering itself is missing from the council’s
premises. Neither omission means that the bishops denied that
the Word suffered in the flesh.

Of the three sides of the [triangle of agreements](agreement-topology.md#three-witnesses-three-grounds),
only the one joining Cyril and Gregory appears in the catalog.
Five links from the reference edition let us trace the two sides
that involve the council. We can then ask what becomes of the
triangle if we withhold the stronger reading of Gregory or take
the bishops’ pronoun to refer to the Word.

## A parallel edition with five links restored

Each link assigns a premise, or **grant**, directly to a document.
We can withdraw each independently. For now we retain the catalog’s
reading of Gregory as a witness to Christ’s suffering, the Passion.
For the five additions we rely on the
[local excerpts and their editorial context notes](../../sources/_editions/README.md).
We did not consult the external editions credited there.

What grounds do we have for citing Gregory and the council
together? Two conditions in the Greek of Letter 101 at Apôtre
begin with someone else’s views. In the first Gregory imagines a
reader who fails to acknowledge Mary as *Theotokos*, Mother of God
([E04](../../sources/_editions/passages.json#L29-L37)). In the second he
imagines someone who has put his hope in a man without a mind
([E05](../../sources/_editions/passages.json#L38-L46)).

To hear Gregory’s own voice we need the continuations. The notes
report that he excludes the first dissenter from divine fellowship
and rebukes the second. On that evidence we credit `Gregory101` with
Mary’s title (`theotokos(mary)`, **T**) and a human mind in the Word
(`mind(word)`, **M**). The [healing maxim](../../sources/12-gregory/README.md#map-the-passage)
that follows the second rebuke tells us that if Christ did not
assume a human mind, he did not heal it. The maxim by itself
does not affirm that he assumed one.

In the [council’s record](../../sources/06-one-nature/case.json#L12-L34)
(`553`), the evidence for a human mind comes from Anathema 4,
which speaks of “a rational and
intellectual soul” ([E09](../../sources/_editions/passages.json#L74-L82),
Papal Encyclicals). We take this to include a human intellect in
the humanity united to the Word.

On Mary’s title the bishops come closer to Gregory’s manner of
argument. In Anathema 6
([E10](../../sources/_editions/passages.json#L83-L91), the Greek collection
at Azbyka) they too condemn a refusal to confess the title,
according to the context note. They already call Mary mother of
God in [Anathema 2](../../sources/_editions/passages.json#L56-L64)
(Papal Encyclicals). The two occurrences give us one grant of T
from one witness.

These four links let us cite Gregory and the council together
on two questions that Cyril’s Twelfth Anathema leaves untouched.
Cyril’s second participle suggests another way to compare him
with the council. Who, according to the bishops, was crucified?

In the New Advent translation of Anathema 10, the bishops require
the confession that “our Lord Jesus Christ who was crucified in the flesh
is true God” ([E11](../../sources/_editions/passages.json#L92-L100)).
Where Cyril names the Word, the council names the Lord Jesus
Christ. Following the council mapping, we identify this Lord with
the incarnate Word and understand flesh in both passages to refer
to his humanity.

The fifth link gives us the same premise at `553` as in Cyril,
`crucified(word,human)`. From it the [rule `cross`](../../casaubon/corpus.py#L72-L73)
lets us infer that the Word suffered in his humanity
(`suffered(word,human)`, **P**).
We can cite both witnesses for the Passion without deciding whom
the pronoun in Anathema 3 refers to.

## Which pairs could we have tested?

Cyril can now stand alongside either witness in an argument for
the Passion. With Gregory he shares P itself, and with the council
he shares the premise of crucifixion. Can Gregory and the council
also establish P on [grounds they share](theory.md#which-distinctions-between-presentations-matter-under-which-operations)?

Pooling their premises gives us both routes to P. If we keep only
the grants they share **before** drawing conclusions, we lose both
routes. Gregory’s record lacks the premise of crucifixion, and
suffering enters the council’s record only as a conclusion. Their
two common grants, Mary’s title and a human mind in the Word,
cannot establish the Passion even together.

The title does let us draw the third side if we ask about a pair
of claims. For P and T we join two witnesses whenever their common
grants establish **either** the Passion **or** Mary’s title. To
fill the triangle, the grants common to all three must establish
at least one of those claims. Gregory and the council already
lack a common proof of P, and Cyril’s XII supplies no title.
Pairing P with M instead gives the same three sides and leaves
the same gap.

Could other witnesses fill the gap? Several filled triangles
might together have just this perimeter. When we add their
boundaries, edges that occur twice cancel over $\mathbf F_2$.
The rank counts the independent loops that remain after we set
aside all sums of such boundaries.

Which pairs of claims can we compare this way as we add evidence?
We keep the same 22 document keys throughout. An affirmation or
denial counts as a reachable **sign** if at least one document
establishes it on its own under the rules. An explicit denial
counts separately from the affirmation. A missing link supplies
neither. For each inventory of grants we calculate the rank for
every unordered pair of reachable signs.

| Direct evidence | Document–grant links | Reachable signs | Pairs of positive rank / unordered pairs | P with M | P with T |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Catalog links](../../casaubon/catalog.py#L84-L103) alone | 32 | 30 | 0 / 435 | Outside census | Outside census |
| Catalog plus the five links | 37 | 32 | 2 / 496 | 1 | 1 |
| All [registered mappings](../../sources/README.md#historical-catalog) | 114 | 65 | 2 / 2,080 | 1 | 1 |

**Neither Passion pair enters the count in the first row.**
The catalog makes P reachable, but no document there establishes
M or T. With the five links restored, each of the two new
signs can be paired with all thirty earlier signs. That gives
us sixty new comparisons, plus one between M and T. Only the
two comparisons with P leave a loop. Including all
the registered grants adds no further independent loop in
either pair and reveals no other pair of positive rank.

The [marked-edge argument](agreement-topology.md#why-the-other-nineteen-witnesses-cannot-fill-the-triangle)
explains why the perimeter survives the extra evidence. We mark
the side joining Gregory to Cyril. Since XII supplies neither M nor T
and Gregory’s record lacks crucifixion, the only ground a third witness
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
The excerpt [E12](../../sources/_editions/passages.json#L101-L109)
repeats the catalog’s contrast between capacity for suffering in
flesh and impassibility in divinity, so it gives us no independent
confirmation of the event. Gregory does demand worship of “the
crucified” ([E06](../../sources/_editions/passages.json#L47-L55), Apôtre).
Even if he means the Word, we would still have to supply “in flesh”
from the adjective. Neither inventory credits Gregory with
crucifixion in the flesh.

If we withhold just P from Gregory, we retain the denial that
the Word suffered in his divinity. Whether he suffered in his
humanity is then OPEN for this fragment. Without a premise of
crucifixion we cannot infer the event, and the denial concerns
only his divinity. The marked side joining Gregory to Cyril
disappears.

With the wider reading of Gregory in place, we can return to
the pronoun in Anathema 3, “the sufferings which he voluntarily underwent in
the flesh” ([E08](../../sources/_editions/passages.json#L65-L73), Papal Encyclicals).
According to the context note, the canon rejects a division between
the worker of miracles and the sufferer. If that unity of subject
warrants taking “he” to be the Word, we can credit the bishops
directly with P. Their conclusions stay fixed because they could
already infer P from crucifixion. But now we can cite all three
for the event itself on the same grounds. The marked side survives
as part of a filled triangle.

Either change alone gives rank zero for both pairs in each larger
inventory. **Withholding P from Gregory breaks the triangle.
Granting P to the council fills it.** In both trials Cyril still
supplies P, and the first four links still supply M and T. The
five additions make both comparisons possible, but they cannot
tell us whether Gregory’s letter warrants the step from capacity
to event.

## Check the comparison

The [census test](../../tests/test_v1_census.py) compares the
[minimal supports](../../casaubon/theory.py#L196-L217) and their
[suppliers](../../casaubon/agreement.py#L552-L558) with a separate
[calculation on intersections](../../tests/test_agreement_topology.py#L20-L57)
for every singleton, pair, and triple of documents. These give us
the vertices, edges, and filled triangles we need to compute
[first homology](agreement-topology.md#how-the-calculation-works).
From the repository root run

```sh
python3 -B -m unittest -v tests.test_v1_census
```
