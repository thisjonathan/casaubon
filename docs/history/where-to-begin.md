# Where should a quotation begin?

“That is the reason why” opens a paragraph about what two churches
call Mary. Anyone collecting examples of the titles could begin
there. Anyone asking why the churches accept one another’s language
would have to start earlier. How much of the argument should travel
with the quotation?

In the [Catholic–Assyrian declaration of 1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
the preceding paragraph identifies the Word as God and describes
his human birth from Mary. Further back, the churches affirm the
union of divinity and humanity in one person. Reading backwards
through these paragraphs, we can watch a pattern of agreement with
earlier writers disappear and then return by a different route.

## Two ways back to Nestorius

The declaration and Nestorius both accept *Christotokos*, “Mother
of Christ”. Can we get from Nestorius back to the declaration by
way of a third witness, with a different agreement at each step?
The [selected passages](../../sources/04-ephesus/README.md) give us
two routes if we also include [Gregory’s Letter 101](../studies/12-gregory.md).

| By way of | What this writer shares with Nestorius | What this writer shares with the declaration |
| --- | --- | --- |
| Gregory of Nazianzus | The Word did not suffer in his divinity. | Mary may be called *Theotokos*, “Mother of God”. |
| Cyril of Alexandria | Mary did not give birth to the Word in his divinity. | Divinity and humanity are united in Christ. |

Here we keep [Cyril’s distinction](README.md#what-counts-as-a-witness)
between union and the conjunction that Nestorius accepts. Each route
closes a triangle with the shared title *Christotokos*. A triangle
records three pairwise agreements. We fill its interior only when
all three witnesses share a single answer to one of the five questions.

## What the longer quotation costs

For each division of the text we keep all six [recorded premises](../../sources/04-ephesus/case.json#L37-L50)
of the declaration. Whatever lies outside the quotation remains a
separate passage. We assign the Word’s divinity to the paragraph
about his birth, although the title “Mother of Christ our God and
Saviour” gives a reader grounds to hear it again. These divisions
test one way of locating the six premises in the text.

Each time we move the boundary, we work out afresh which premises
each passage needs to recover all its conclusions under the registered rules.
Two passages agree on grounds if they can prove an answer using only
premises they still share.

**The titles alone.** We need both titles to recover what this
paragraph says. Its explicit *Theotokos* connects it to Gregory,
and *Christotokos* connects it to Nestorius.

**One paragraph further back.** Once the Word’s divinity and human
birth from Mary are in view, the [rule for Mary’s title](../../casaubon/corpus.py#L76-L77)
lets us infer *Theotokos*. We can now omit that title. Gregory still
affirms it, but the two passages lack a common proof. The passage
about titles has just one neighbour left among all the passages,
Nestorius. No loop can pass through it.

**Back to the union.** Cyril’s account of the birth also affirms
union. Now that the declaration puts union beside *Christotokos*,
the passage has a way back through Cyril. The missing shared proof
with Gregory has never been restored.

## How can we tell that the same loop returns?

We compare all three divisions with one fixed picture of what the
22 documents conclude. Each passage goes to its parent document,
where agreement on a conclusion suffices even if the proofs differ.
In this picture Cyril, Gregory and Nestorius all deny divine suffering.
Cyril, Gregory and the declaration all affirm *Theotokos*. These
two filled triangles share the Cyril–Gregory side. Trace their outer
boundary and you get exactly the difference between our two routes.
Over the field of two elements a side traced twice cancels.

The Nestorius–1994 side, by contrast, belongs to no filled triangle
in the collection. No sum of triangle boundaries can contain it.
Both circuits therefore represent the same nonzero class in first
homology. It is the only independent class for these five questions.

| Context kept with the titles | From indispensable premises | From all recorded premises |
| --- | ---: | ---: |
| Titles alone | 1 | 1 |
| Birth and divinity | 0 | 1 |
| Full registered passage | 1 | 1 |

Each entry is the rank of the map from passage agreements to document
agreements on first homology. A zero means that no passage loop
reaches the class we just traced. In the middle row, even the
shortened passages still have a loop, but it vanishes when we
group them into documents. The [offline test](../../tests/test_passage_scale.py)
checks the named routes and computes the ranks in two ways.

The paragraph’s opening words give us a reason to include the account
of the birth. They do not tell us whether the earlier statement of
union must travel with it too. The middle row locates the cost of
stopping there. We have read enough to dispense with a title as a
premise, yet too little to see the argument shared with Cyril.

Which further questions could recover the loop in that middle row?
Of the remaining 60, none suffices alone. Exactly one pair works,
human birth from Mary and the identity of her child with the Word.
If we count the [earlier use of *Theotokos* at Constantinople II](../research/catalog-sufficiency.md#what-can-gregory-and-the-council-prove-on-the-same-grounds),
human birth alone suffices. The [same search](../../tests/test_occurrences.py)
then finds the title beside the birth in the council’s account.
