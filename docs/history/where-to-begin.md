# Where should a quotation begin?

If we want to list the titles given to Mary in the
[Catholic–Assyrian declaration of 1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
we could begin with the paragraph that names them. The local
account gives its opening words as “That is the reason why”.
To quote the reason too, we have to follow “that” back across
the paragraph break.

How far back? On the editors’ reading, the preceding paragraph
gives us an argument for calling Mary *Theotokos*, “Mother of God”.
It tells us that Mary bore the Word in his humanity and that
the Word is God.
To explain how divinity and humanity belong to the same child,
we might begin earlier still, with their union in one person.
An earlier writer might accept the title without giving the same
reason. As we extend the quotation, a loop of agreement with
earlier writers disappears and then returns by another route.

## Two ways back to Nestorius

Casaubon’s editors credit the declaration with both *Theotokos*
and the title Nestorius prefers, *Christotokos*, “Mother of Christ”.
That shared title takes us from the declaration to Nestorius.
Which writers agree with Nestorius on one point and with the
declaration on another? The [letters of Cyril and Nestorius](../../sources/04-ephesus/README.md)
and [Gregory’s Letter 101](../studies/12-gregory.md) suggest two routes.

| By way of | What this writer shares with Nestorius | What this writer shares with the declaration |
| --- | --- | --- |
| Gregory of Nazianzus | The Word did not suffer in his divinity. | Mary may be called *Theotokos*, “Mother of God”. |
| Cyril of Alexandria | Mary did not give birth to the Word in his divinity. | Divinity and humanity are united in Christ. |

In each row the two agreements complete a triangle whose third
side is the agreement on *Christotokos*. We fill in a triangle
only if all three witnesses give the same answer to at least one
of our five questions. We ask only about the two titles, divine
suffering, birth in divinity, and union.
If the conjunction Nestorius accepts amounts to union,
all three in the second row affirm union. We follow
[Cyril’s distinction between conjunction and union](README.md#what-counts-as-a-witness),
so both triangles remain unfilled.

## What the longer quotation costs

To see which agreements rest on shared grounds, we vary where the
quotation begins. We keep all six [premises recorded for the declaration](../../sources/04-ephesus/case.json#L37-L50)
and treat whatever precedes the quotation as a separate
passage. We place the Word’s divinity with the account of his birth,
though a reader might hear it again in “Mother of Christ our God
and Saviour”.

Within each passage we set aside any premise that follows
from the others under Casaubon’s rules. We then ask whether the
premises two passages still have in common suffice to answer
any of our five questions. If so, we draw a link between them.

**The titles alone.** If we begin with the paragraph that names
the titles, we need both, since neither follows from the other.
*Christotokos* links the quotation to Nestorius and *Theotokos*
to Gregory. In the same passage in which Gregory gives Mary that
title, he denies that the Word suffered in his divinity. Nestorius
agrees with him on this point, completing the loop.

**One paragraph further back.** We now include the account of the
birth along with the titles. Since Mary bore the Word in his
humanity and the Word is God, the [rule for Mary’s title](../../casaubon/corpus.py#L76-L77)
lets us infer *Theotokos* without citing the title itself.
Gregory’s passage supplies neither premise of that inference,
so there we still need the title. The two passages agree on what
to call Mary, but the title we could spare in the declaration
was the only premise they shared.

Could Cyril take Gregory’s place? The union that Cyril affirms
still lies outside our quotation. On these five questions the
quotation now connects only to Nestorius. No loop can pass through it.

**Back to the union.** We begin earlier still, with the union of
divinity and humanity in one person. Our quotation now includes
both the union and the title *Christotokos*. Cyril affirms union
in the very passage where he denies that Mary bore the Word in his
divinity. Nestorius shares that denial, so we can now get back
from Nestorius through Cyril, even though Gregory and the
declaration still lack a common proof of *Theotokos* on these grounds.

## How can we tell that the same loop returns?

The first route passes through Gregory and the last through Cyril.
To compare them we trace each route among the same 22 documents,
replacing each passage with the document it comes from. At this
scale we link documents whenever they agree on a conclusion,
even if the proofs differ.

Cyril, Gregory, and Nestorius all deny divine suffering. Since
their triangle fills, we can replace the side from Nestorius to
Gregory with a detour through Cyril. Now Cyril, Gregory, and the
declaration all affirm *Theotokos*. Across this second filled
triangle we can go straight from Cyril to the declaration,
bypassing Gregory.

Over the field of two elements a side traced twice cancels.
The triangles share the Cyril–Gregory side, so their outer boundary
is exactly the difference between the routes. No filled triangle
contains the Nestorius–1994 side, so no sum of triangle boundaries
can erase it. Both circuits represent the same nonzero class in
first homology, the only independent loop for these five questions.

The table counts the independent document loops we can trace from
passage agreements (the rank of the map on first homology). If we
keep every recorded premise, Gregory’s route stays open throughout
because we can always cite the explicit title.

| Context kept with the titles | From indispensable premises | From all recorded premises |
| --- | ---: | ---: |
| Titles alone | 1 | 1 |
| Birth and divinity | 0 | 1 |
| Full registered passage | 1 | 1 |

The zero in the middle row can be misleading. Even when we keep
only indispensable premises, a loop remains among the passages.
It vanishes when we group them into documents.
The [test of the three quotation boundaries](../../tests/test_passage_scale.py)
checks the routes and computes the ranks in two ways.

Suppose we keep the middle boundary and still use only indispensable
premises. Our quotation already says that Mary bore the Word in
his humanity, but the only question about birth so far asks whether
she bore him in his divinity. Could we recover the document loop
by asking about his human birth as well?

With the passages as Casaubon records them, none of the remaining
60 questions recovers the loop on its own. The only pair that
works asks whether Mary bore the Word in his humanity and whether
her child is the Word.

Whether we need the second question depends on which occurrence
of the title we count. At Constantinople II the council defends
*Theotokos* in Anathema 6. Casaubon records the title there,
apart from the account of the birth in Anathemas 2–3. Yet the
council already calls Mary *Theotokos* in Anathema 2. If we also
count that [earlier use of the title](../research/catalog-sufficiency.md#what-can-gregory-and-the-council-prove-on-the-same-grounds),
the [search for additional questions](../../tests/test_occurrences.py)
finds that the question about human birth alone suffices.
One passage now links Gregory to the quotation. It shares the
title with Gregory and the account of the birth with the declaration.

Whichever passage we cite at Constantinople, we take the council
itself to be calling Mary *Theotokos*. In the declaration two
churches speak together. Does it follow that both use the title?

Quoting the titles alone preserves the link to Gregory but
leaves “That is the reason why” unexplained. The account of the
birth supplies a reason on either of two readings.
The churches might be explaining why both call Mary *Theotokos*,
or why each can accept the other’s usage.
On the latter reading we could reconstruct an argument for the
title without attributing its use to both churches. To decide
between these readings we would need the wording that identifies
who uses each title and what the churches jointly affirm about that use.
The local account preserves the connective but lacks that detail.

For a reader citing the argument for *Theotokos*, the account of
the birth and the Word’s divinity suffices under the editor’s rule.
To cite the agreement with Cyril on union in the same quotation,
we need to begin further back. The connective invites us to cross
the paragraph break without telling us where to stop.
