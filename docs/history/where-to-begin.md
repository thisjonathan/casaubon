# Where should a quotation begin?

“That is the reason why” opens the paragraph on Mary’s titles in the
[Catholic–Assyrian declaration of 1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html).
A collector of titles could begin there. A reader asking why each
church accepts the other’s language has to follow “that” back to
its source. The preceding paragraph says that Mary bore the Word
as a human being and that the Word is God. Does the reason extend
further back, to the union of divinity and humanity in one person?

As we read back through these paragraphs, a loop of agreement
with earlier writers disappears and then returns by another route.

## Two ways back to Nestorius

The declaration accepts the title Nestorius prefers, *Christotokos*,
“Mother of Christ”. With that link in place, the
[selected passages](../../sources/04-ephesus/README.md) and
[Gregory’s Letter 101](../studies/12-gregory.md) give us two routes
back from Nestorius to the declaration.

| By way of | What this writer shares with Nestorius | What this writer shares with the declaration |
| --- | --- | --- |
| Gregory of Nazianzus | The Word did not suffer in his divinity. | Mary may be called *Theotokos*, “Mother of God”. |
| Cyril of Alexandria | Mary did not give birth to the Word in his divinity. | Divinity and humanity are united in Christ. |

Each row closes a triangle with *Christotokos*. We fill its interior
only when all three witnesses share an answer to one of these five
questions. If the conjunction Nestorius accepts amounts to union,
all three in the second row affirm union. We keep [Cyril’s distinction](README.md#what-counts-as-a-witness)
between the two, so each triangle records three pairwise agreements.

## What the longer quotation costs

Which routes can we trace on shared grounds? In each division we
keep all six [recorded premises](../../sources/04-ephesus/case.json#L37-L50)
of the declaration. Whatever precedes the quotation forms a separate
passage. We place the Word’s divinity with the account of his birth,
though a reader might hear it again in “Mother of Christ our God
and Saviour”.

Whenever the boundary moves, we set aside in each passage whatever
we can infer from its other premises under Casaubon’s rules. To
link two passages we must then be able to prove an answer from
premises both still retain.

**The titles alone.** Neither title follows from the other, so we
need both. *Christotokos* links the quotation to Nestorius and
*Theotokos* to Gregory.

**One paragraph further back.** Since Mary bore the Word in his
humanity and the Word is God, the [rule for Mary’s title](../../casaubon/corpus.py#L76-L77)
lets us recover *Theotokos* without citing it. Gregory’s passage
gives us the title but lacks the premises of that inference.
Although the passages still agree on what to call Mary, they have
lost their common proof. On these five questions the quotation
now connects only to Nestorius. No loop can pass through it.

**Back to the union.** The quotation now puts union alongside
*Christotokos*. Since Cyril affirms union in the very passage
where he denies that Mary bore the Word in his divinity, we can
return through Cyril without recovering the lost link to Gregory.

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
can erase it. Both circuits
represent the same nonzero class in first homology, the only
independent loop for these five questions.

| Context kept with the titles | From indispensable premises | From all recorded premises |
| --- | ---: | ---: |
| Titles alone | 1 | 1 |
| Birth and divinity | 0 | 1 |
| Full registered passage | 1 | 1 |

Each entry counts how many independent document loops we can trace
from passage agreements (the rank of the map on first homology).
Keeping every recorded premise lets us go through Gregory in all
three rows. Even with only indispensable premises, the middle row
still has a passage loop. We get zero because that loop vanishes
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

Yet the shortest quotation leaves “That is the reason why”
unexplained. Whether the churches are explaining their own use of
a title or their acceptance of each other’s usage, the account of
the birth supplies a reason. The opening words leave us to decide
whether to include the union too. Stopping at the birth gives us
enough to infer the title while leaving the agreement with Cyril
just outside the quotation.
