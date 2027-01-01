# Where should a quotation begin?

“That is the reason why” opens the paragraph on Mary’s titles in the
[Catholic–Assyrian declaration of 1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html).
A collector of titles could begin there. But a reader who wants
to quote the reason as well has to follow “that” back across the
paragraph break. How far back?

The preceding paragraph says that Mary bore the Word as a human
being and that the Word is God. That much gives us a reason to
call Mary *Theotokos*, “Mother of God”. If the reason must also
explain how divinity and humanity belong to the same child, we
have to begin earlier still, where the declaration speaks of
their union in one person.

The choice matters if we want to cite the churches alongside
earlier writers. As we extend the quotation, a loop of agreement
disappears and then returns by another route.

## Two ways back to Nestorius

Casaubon’s editors credit the declaration with both *Theotokos*
and the title Nestorius prefers, *Christotokos*, “Mother of Christ”.
Starting from this agreement on *Christotokos*, we can follow the
[selected passages](../../sources/04-ephesus/README.md) and
[Gregory’s Letter 101](../studies/12-gregory.md) along two routes
from Nestorius back to the declaration.

| By way of | What this writer shares with Nestorius | What this writer shares with the declaration |
| --- | --- | --- |
| Gregory of Nazianzus | The Word did not suffer in his divinity. | Mary may be called *Theotokos*, “Mother of God”. |
| Cyril of Alexandria | Mary did not give birth to the Word in his divinity. | Divinity and humanity are united in Christ. |

Each row closes a triangle with *Christotokos*. To fill its interior
we need one answer shared by all three witnesses. We ask only about
the two titles, divine suffering, birth in divinity and union.
If the conjunction Nestorius accepts amounts to union,
all three in the second row affirm union. We keep [Cyril’s distinction](README.md#what-counts-as-a-witness)
between the two, so each triangle records three pairwise agreements.

## What the longer quotation costs

Which routes can we trace on shared grounds? Wherever we begin
the quotation, we keep all six [recorded premises](../../sources/04-ephesus/case.json#L37-L50)
of the declaration. Whatever precedes the quotation forms a separate
passage. We place the Word’s divinity with the account of his birth,
though a reader might hear it again in “Mother of Christ our God
and Saviour”.

For each division we try to make the argument of each passage
as economical as possible. We set aside any premise that follows
from the others under Casaubon’s rules. Two passages remain linked
if we can prove an answer from the premises they still have in common.

**The titles alone.** Neither title follows from the other, so we
need both. *Christotokos* links the quotation to Nestorius and
*Theotokos* to Gregory.

**One paragraph further back.** Since Mary bore the Word in his
humanity and the Word is God, the [rule for Mary’s title](../../casaubon/corpus.py#L76-L77)
lets us recover *Theotokos* without citing it. We can therefore
set the title aside in the declaration. Gregory’s passage supplies
neither premise of that inference, so there we must keep it. The
two passages still agree on what to call Mary, but the only premise
they shared was the very title we could spare. On these five
questions the quotation now connects only to Nestorius. No loop
can pass through it.

**Back to the union.** Until now the declaration’s account of
union has been in a separate passage. Bringing it into the
quotation puts union alongside *Christotokos*. Cyril affirms union
in the very passage where he denies that Mary bore the Word in his
divinity. We can now get back from Nestorius through Cyril, even
though Gregory and the declaration still lack a common proof of
*Theotokos* on these grounds.

## How can we tell that the same loop returns?

We compare all three divisions with one fixed picture of what the
22 documents conclude. Each passage goes back to its parent document,
where agreement on a conclusion suffices even if the proofs differ.

Cyril, Gregory and Nestorius all deny divine suffering. Since
their triangle fills, we can replace the side from Nestorius to
Gregory with a detour through Cyril. Now Cyril, Gregory and the
declaration all affirm *Theotokos*. Across this second filled
triangle we can go straight from Cyril to the declaration,
bypassing Gregory.

Over the field of two elements a side traced twice cancels.
The triangles share the Cyril–Gregory side, so their outer boundary
is exactly the difference between the routes. No filled triangle
contains the Nestorius–1994 side, so no sum of triangle boundaries
can erase it. Both circuits represent the same nonzero class in
first homology, the only independent loop for these five questions.

| Context kept with the titles | From indispensable premises | From all recorded premises |
| --- | ---: | ---: |
| Titles alone | 1 | 1 |
| Birth and divinity | 0 | 1 |
| Full registered passage | 1 | 1 |

Each entry counts how many independent document loops we can trace
from passage agreements (the rank of the map on first homology).
With only indispensable premises, the first and last rows give
the same result by different routes, through Gregory and Cyril
respectively. Keeping every recorded premise lets us go through
Gregory in all three rows.

Even when we keep only indispensable premises, the middle row
still has a loop among the passages. We get zero because that loop vanishes
when we group the passages into documents. The [offline test](../../tests/test_passage_scale.py)
checks the routes and computes the ranks in two ways.

Could we keep the middle boundary and ask more questions?
Of the remaining 60, none added alone recovers the loop. The only
pair that works asks whether Mary bore the Word in his humanity
and whether her child is the Word. If we count the
[earlier use of *Theotokos* at Constantinople II](../research/catalog-sufficiency.md#what-can-gregory-and-the-council-prove-on-the-same-grounds),
the [same search](../../tests/test_occurrences.py) needs only the
birth. The council then supplies the title in the very passage
that affirms the birth.

If all we wanted were a link to Gregory, we could simply quote
the titles alone. Yet the shortest quotation leaves “That is the reason why”
unexplained. The birth supplies a reason on either of two readings.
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
begin further back. The connective invites us to cross the paragraph
break without telling us where to stop.
