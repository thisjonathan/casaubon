# Does a smallest repair preserve everything the speakers agree on?

[Investigations](README.md) · [Procession](../studies/13-procession.md) · [Executable comparison](../../tests/test_inquiry_sign_repair.py)

If a reader withdraws “alone” from “the Spirit proceeds from the Father
alone”, what becomes of “from the Father”? In the [local Latin
catalog](../../sources/catalog.json#L206-L268), the relative clause
*qui a Patre procedit* already supplies the relation. A reader who
takes the clause exclusively might nevertheless record just the stronger
claim, since the weaker one follows from it. The cost of that economy
appears when another reader objects.

Against Augustine’s account of Father and Son together, either of two
single withdrawals clears the dispute. **Both destroy the speakers’
agreement on procession from the Father** if the first reader recorded
only the stronger claim. Recording the relation separately saves the
agreement in one repair, even though every initial answer and the list
of smallest repairs stay the same.

## What does each reader grant?

The [registered reading](../../sources/13-procession/case.json) of
[`John1526`, Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
grants **F**, `proceeds(spirit,father)`, leaving exclusivity open. My
trial, **exclusive replacement**, substitutes **E**,
`soleorigin(spirit,father)`, for F in this one fragment. The
[source note](../../sources/13-procession/README.md) suggests adding E
instead. That gives a control for the tempting inference that two ways
of recording exactly the same consequences must fare alike under repair.
Neither trial attributes “alone” to the Latin.

The difference between the interlocutors matters just as much.
In the [Quicumque, Spirit clause](https://sourcebooks.fordham.edu/source/quicumque.asp),
the mapping takes *a Patre et Filio* distributively, granting F and
**S**, `proceeds(spirit,word)`, separately alongside a denial of
creation. For [`Augustine5`, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
the catalog appeals to the preceding argument to identify Father and Son
together as **J**, `jointorigin(spirit,father,word)`. Reading only
*unum principium* as a count would leave neither the agreement nor the
clash with E. [`1439`, Florence, *Laetentur caeli*, §1300, concluding
clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm) has *ex
utroque* alongside *ab uno principio*. Its [mapping](../../sources/09-florence/case.json)
likewise grants J and a count of one principle. These readings rely on
local excerpts and notes. External editions remain unconsulted.

Under the [rules](../../casaubon/corpus.py#L78-L89), E yields F and
denies S and J, while J yields F and S and denies E. Thus the two readers
can each prove F even as their pooled premises yield both signs of three
claims. A denial here is a signed conclusion. It can coexist with an
affirmation and supplies no proof that the affirmation is underivable.

## Which agreements survive?

Each speaker receives one fragment. A withdrawal costs one direct
grant from one speaker, even when the other holds an identical grant.
After each withdrawal I close the pooled survivors under all rules to
test for clashes, then intersect the two **separate** closures to measure
agreement. A repair must clear every clash. Its size is the number of
withdrawals, and all ties at the least size count.

With the registered readings only [Nicaea and Arius](../../sources/01-nicaea/case.json)
clash. [`325`, profession §1 and anathemas §2](https://www.papalencyclicals.net/councils/ecum01.htm)
and [`Arius`, close of the letter in Theodoret I.4](https://www.newadvent.org/fathers/27021.htm)
both grant **B**, `begotten(word,father)`. The mapping treats **P**,
`priorabsence(word)`, as Arius’s own assertion and the condemnation
of that proposition as **−P**. Treating the council’s quotation as mere
mention would remove this dispute.

Exclusive replacement gives the following complete list. Each arrow
leads from the grant withdrawn to the entire remaining agreement.
The last column counts repairs preserving the original agreement.

| Speakers | Clashes | Shared before | First withdrawal → shared after | Second withdrawal → shared after | Preserve |
| --- | --- | --- | --- | --- | ---: |
| 325 / Arius | P | B | 325 −P → B | Arius P → B | 2 |
| John1526 / Quicumque | S | F | John1526 E → ∅ | Quicumque S → F | 1 |
| John1526 / Augustine5 | S, E, J | F | John1526 E → ∅ | Augustine5 J → ∅ | 0 |
| John1526 / 1439 | S, E, J | F | John1526 E → ∅ | 1439 J → ∅ | 0 |

Nicaea and Arius can relinquish either contested sign without touching
begetting. The creed can similarly relinquish S while keeping F. Augustine
and Florence yield identical rows because their two mappings make the
same premise do double duty. Removing J costs the second speaker F as
well as S. Removing E costs the first speaker F. In either case the
pool still proves F, so consulting the pool alone would conceal the loss.

## Why can an apparently redundant grant matter?

The [minimal support argument](theory.md#constructing-the-classes-without-a-table-of-partners)
characterizes when a sign follows, and [GrantSupports](../../agda/GrantSupports.agda#L128-L163)
relates minimal contexts to proof leaves. The [procession study](../studies/13-procession.md#can-q-accept-an-open-claim-without-a-clash)
explains the one and three clashes. What remains to explain is how
the choices that break opposing proofs affect **both** proofs of an
agreement. The whole-document [union theorem](theory.md#one-theorem-about-all-selections)
does not cover withdrawals within documents.

For any finite calculation here, a support is a set of direct grants,
each marked with its owner, sufficient to prove a sign. Each minimal
support for an affirmation combines with each minimal support for its
denial to give a set of grants that proves a clash. A withdrawal repairs
the pool exactly when it meets every such union across all clashes.
An untouched union would replay both proofs, and any surviving clash
would supply such a union by shrinking its two supports.

When one withdrawal suffices, the minimum repairs are therefore the
grants in the intersection of all these unions. Preserving agreement
excludes exactly those candidates indispensable to some shared sign
on either side, since each speaker needs one surviving support for
each sign. In the last two rows all three clashes give the same union,
the pair E and J. Both candidates are indispensable to F on their
respective sides.

**Whenever a single withdrawal suffices, recording a shared conclusion
as an additional direct grant cannot change the minimum repairs.**
Indeed, after any one old withdrawal at least one speaker is untouched
and still proves the conclusion. The pooled survivors therefore already
prove it, so adding it leaves their entire closure unchanged. Withdrawing
the new grant alone merely restores the original clash. The same argument
works for a minimum of k withdrawals if more than k speakers independently
prove the conclusion. Fewer than k withdrawals cannot succeed by adding
premises, and spending any of the k on the new grant leaves too few to
repair the old pool.

The untouched speaker cannot supply the other’s **individual** proof.
With **E and F** the preserving counts become **2, 2, 1, 1** in table
order. John’s reader can now surrender E without losing F, but the extra
grant on John’s side cannot save Augustine’s proof when J goes. Equal
initial answers thus conceal a difference in what the two readers can
still affirm separately. The argument concerns deletion alone. A revision
that weakens E to F in one move would change the available operations.
The proof above is a paper argument beyond the contexts checked by Agda.

## A replay of the loss

In two fresh sessions without books, commitments or chosen readings,
X and Y take the trial premises for John and Augustine. The first two
questions ask separately about the Father. Only the last pools the
speakers, on the Son.

```text
X + soleorigin(spirit,father)
Y + count(principles,one)
Y + jointorigin(spirit,father,word)
X ? proceeds(spirit,father)
Y ? proceeds(spirit,father)
X&Y ? proceeds(spirit,word)
```

Deleting the count gives the smallest premises for the same three
answers, SUPPORTED, SUPPORTED and BOTH.

```text
X + soleorigin(spirit,father)
Y + jointorigin(spirit,father,word)
X ? proceeds(spirit,father)
Y ? proceeds(spirit,father)
X&Y ? proceeds(spirit,word)
```

In either dialogue, deleting X’s premise leaves X’s answer OPEN and
the pooled answer on the Son SUPPORTED. Deleting Y’s joint premise
leaves Y’s answer OPEN and the pooled answer OPPOSED. The silence in
each case concerns the surviving fragment. No further deletion can
restore the lost proof.

The [offline test](../../tests/test_inquiry_sign_repair.py) checks all
231 unordered pairs of distinct keys under each of the three assignments.
For clashing pairs it finishes the entire first successful size, one
grant throughout (8 trials at baseline, 18 under replacement and 21
under addition). It also reconstructs proof supports backwards and
checks the two dialogues against the certificate generator.

```sh
python3.12 -B -m unittest tests.test_inquiry_sign_repair
```
