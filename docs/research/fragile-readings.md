# Which distinction is easiest to lose when an editor withholds premises?

[Investigations](README.md) · [Source notes](../../sources/05-chalcedon/README.md) · [Executable check](../../tests/test_inquiry_fragile_readings.py)

In his analogy of soul and flesh, Vincent of Lérins describes the Word
uniting himself to humanity *non confundendo*. The
[local excerpt and gloss](../../sources/catalog.json#L285-L301)
render this “without confusion”. Does that qualification warrant a
denial of fusion in the precise sense disputed by readers of “one
nature”? The [mapping for `Vincent14`](../../sources/05-chalcedon/case.json)
says it does. An editor who hesitates over that identification could
retain union and the denial of change while withholding `!fusion`.
Vincent would then leave fusion as open as the count of natures.

How much more would an editor have to withhold before **every** fragment
gave the same answer to fusion and to a count of exactly one nature?
Three witnesses distinguish the readings, whereas only two distinguish
natural from personal will. If each difference cost one premise, the
distinction about will would be uniquely vulnerable. The answer turns
on what the editor is prepared to separate. Withholding individual
premises costs three withdrawals in either case. When both readings
must use the same evidence, withholding whole passages breaks the tie
because Cairo §8 supplies both counts of will. If the two accounts
can choose their evidence independently, the tie survives.

The same choice matters when the answers already agree. Two
editors can accept that the Word suffered in the flesh while differing
over which clause of Cyril’s twelfth anathema warrants the attribution.
If the whole anathema must stand or fall together, no withdrawal
will bring that difference to light.

## Where does the third withdrawal go?

A record gives one answer per fragment, keeping all 22 keys separate.
Each answer reports whether the claim follows and whether its signed
denial follows. OPEN means that neither follows from these premises.
For the first comparison a withdrawal removes one direct grant, a
premise attributed to a particular witness. We then derive the
consequences afresh, keeping even an empty fragment in the record.

After Vincent’s denial goes, two differences remain. The
[Exposition following the five synods](../../sources/07-wills/case.json)
at `681` counts two natures, excluding one, while Cairo (`2014`, §§4–5)
denies fusion. Withholding the count at the council and the denial at
Cairo completes the tie. Both readings still meet opposition at
[Chalcedon, final confession](../../sources/05-chalcedon/case.json)
and [Constantinople II, anathemas 7–8](../../sources/06-one-nature/case.json).
Every other entry is OPEN. Where the
[one-withdrawal comparison](README.md#what-if-the-copy-omits-the-editors-decision)
needed a missing entry at Cairo to make the records coincide,
withholding Cairo’s denial now suffices to keep the record intact.

For “one will” the extra cost falls inside Cairo §8. The
[case 07 account](../../sources/07-wills/README.md) assigns two natural
wills both to the council’s Exposition on natural volitions and to
Cairo. Only Cairo assigns one personal will. Withholding both natural
counts leaves the personal affirmation standing there. Conversely,
withholding that affirmation alone leaves the natural reading OPPOSED.
Agreement between the wills and the unity of the subject supply no
personal count under these rules.

In the [original dialogue](../../sources/07-wills/dialogue.txt) and its
[eight-move reduction](error-correction.md#two-ways-to-get-the-same-record),
A and B start without local grants or chosen readings and deliberately
share `681`. The question moves from AMBIGUOUS to OPPOSED for A’s
natural reading and OPEN for B’s personal reading. Only B adds Cairo,
obtaining SUPPORTED. Our comparison takes Cairo separately, as in
[OneWill.certified](../../agda/Separation.agda), so that each withdrawal
can be charged to the passage that supplied the grant.

## When can one withdrawal serve both readings?

[Independent.combine](../../agda/Observations.agda) lets us assemble
one mapping from local choices that produce a tie at each document.
We can apply it here because a choice at Vincent leaves the editor
free to decide what to retain at Cairo. To find the least cost we
also need to know which proofs overlap.
At every differing entry in this study the two answers have no sign
in common. Since deleting premises can only remove derivations, the
only possible tie there is OPEN. Entries already alike can stay intact.

Each proof of either sign at a key uses a set of direct grants.
The answer becomes OPEN exactly when the editor removes at least
one grant from every such set. Any missed proof survives, and any
surviving proof would have been missed. With **independent** mappings
each side therefore pays its own minimum. With a **shared** mapping
the same withdrawals must meet both families of proofs. The local
minima add across keys because grants are charged by document and
the minimizing choices can be combined. This also gives simultaneous
minima for both independent accounts, so their larger cost is the least
uniform budget per account.

Thus the shared minimum lies between the larger independent cost and
the sum. A common choice works on each side, and the union of separate
choices clears both sides at every difference. The latter argument
would need reconsideration for answers sharing a sign, or for a
[convention binding choices across documents](theory.md#when-a-convention-must-travel-between-texts).

### Costs in individual grants

| Phrase | Readings | Differing keys | Independent left, right | Per account | Total independent | Shared |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| one hypostasis | essence / person | 4 | 4, 3 | 4 | 7 | 7 |
| three hypostases | essence / person | 4 | 4, 3 | 4 | 7 | 7 |
| one will | natural / personal | 2 | 2, 1 | 2 | 3 | 3 |
| two wills | natural / personal | 2 | 2, 1 | 2 | 3 | 3 |
| one nature | union / fusion | 4 | 3, 4 | 4 | 7 | 4 |
| one nature | union / number | 4 | 3, 3 | 3 | 6 | 6 |
| one nature | fusion / number | 3 | 2, 1 | 2 | 3 | 3 |
| one incarnate nature | union / fusion | 4 | 3, 4 | 4 | 7 | 4 |
| one incarnate nature | union / number | 4 | 3, 3 | 3 | 6 | 6 |
| one incarnate nature | fusion / number | 3 | 2, 1 | 2 | 3 | 3 |
| god suffered | flesh / divinity | 7 | 6, 4 | 6 | 10 | 10 |

The two comparisons involving union reverse order. With separate
accounts, union and number can coincide on three withdrawals apiece,
while fusion needs four on its side. Under a common mapping three
of the four denials of fusion do double duty. At `451`, `553` and `2014`,
each denial also supplies a premise of the
[rule for union without fusion or division](../../casaubon/corpus.py#L74-L75).
Vincent lacks the denial of division, so only the fusion answer changes
there. The count of two natures, by contrast, plays no part in that
rule. At `451` and `553` the editor must withdraw the count as well
as break the argument for union, bringing the shared cost to six.

The count of two and the denial of fusion are logically distinct. Yet
at Chalcedon the editor took both from the final confession. What if
the reservation concerns the use of that passage as evidence at all?

## What changes when a whole passage is withheld?

A passage here comprises all the grants filed under one exact locator
in one document. Thus the [mapping for `553`](../../sources/06-one-nature/case.json)
keeps anathemas 7–8 together. Withholding that pair removes the count
and, with it, the denial of fusion on which the proof of `united`
depends. Withholding anathemas 4–5 instead would also break that proof,
but the count would survive. Only the first choice leaves both
questions OPEN.

The same argument about proofs applies to any partition of a document’s
grants. Each proof yields a list of groups, one for each distinct
source of its premises. The proof survives exactly when every group
on its list is retained. To clear a sign the editor must therefore
withhold at least one group on each of its lists. As long as choices
remain free across documents,
[Independent.combine](../../agda/Observations.agda#L69) still assembles
the local solutions. Each differing key costs at least one passage
because a withdrawal elsewhere leaves its answers intact. In all eleven
comparisons a single passage at each such key makes both answers OPEN.
This explains all three minima in each row. The shared cost counts
differing keys. Each independent cost counts just those differing
keys where that side has a proof of either sign, since the same
passage suffices and an answer already OPEN costs nothing.

| Phrase | Readings | Differing keys | Independent left, right | Per account | Total independent | Shared |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| one hypostasis | essence / person | 4 | 4, 3 | 4 | 7 | 4 |
| three hypostases | essence / person | 4 | 4, 3 | 4 | 7 | 4 |
| one will | natural / personal | 2 | 2, 1 | 2 | 3 | 2 |
| two wills | natural / personal | 2 | 2, 1 | 2 | 3 | 2 |
| one nature | union / fusion | 4 | 3, 4 | 4 | 7 | 4 |
| one nature | union / number | 4 | 3, 3 | 3 | 6 | 4 |
| one nature | fusion / number | 3 | 2, 1 | 2 | 3 | 3 |
| one incarnate nature | union / fusion | 4 | 3, 4 | 4 | 7 | 4 |
| one incarnate nature | union / number | 4 | 3, 3 | 3 | 6 | 4 |
| one incarnate nature | fusion / number | 3 | 2, 1 | 2 | 3 | 3 |
| god suffered | flesh / divinity | 7 | 5, 4 | 5 | 9 | 7 |

The independent columns conceal a difference. Both the dispute over
will and the dispute over fusion and number cost two passages on one
side and one on the other. A uniform budget of two per account
therefore suffices, with three withdrawals in total. What
matters for a shared account is whether the single passage needed
on the right is already among the two on the left.

For either numeral, the natural reading loses its grounds when the
editor withholds the council’s Exposition on natural volitions and
action and [Cairo §8](../../sources/07-wills/case.json). Since the
personal reading needs only §8 withheld, a shared account pays for
that passage once. Losing §8 also costs Cairo its counts of subjects
and operations. Equality of the answers about will thus tells us
little about how much of the original argument survives.

For fusion and number the two sides have no passage in common.
Vincent’s analogy and Cairo §§4–5 supply the denials of fusion,
while the council’s Exposition following the five synods supplies
the count. All three passages must go. At `451` and `553` the two
readings already agree in opposition. It is the comparison of
**union** with number that benefits from the joint loss of count
and denial there. Withholding the final confession and anathemas
7–8, together with Cairo §§4–5 and the passage following the five
synods at `681`, brings the shared cost down from six to four,
level with union versus fusion.
For that last comparison Vincent’s analogy takes the place of the
passage at `681`.

The two hypostasis rows show how far the overlap can extend. The
[Alexandrian agreement (`362`, §§5–6)](../../sources/02-hypostasis/case.json),
the [Trinitarian confession in the letter of `382`](../../sources/03-constantinople/case.json)
and anathema 1 of `553` each supply both one essence and three
hypostases. The fourth passage, Tertullian’s gloss on John 10:30
(`Tert25`, 25.1), supplies only the count of essences. Withholding
the first three clears the personal count for either numeral.
Adding the gloss to those three clears the essence count as well.
Here the shared cost falls from seven to four even though neither
independent cost changes.

### Two proofs in one confession

Why does even the independent cost of the flesh reading fall from
six to five? In the [excerpt from Cyril’s twelfth anathema](../../sources/04-ephesus/README.md#god-suffered),
“in the flesh” qualifies both suffering and crucifixion. The
[mapping for `Cyril12`](../../sources/04-ephesus/case.json) takes each
as a human predication of the Word. If the editor withholds
`suffered(word,human)`, the [rule `cross`](../../casaubon/corpus.py#L72)
still derives it from `crucified(word,human)`. Withholding crucifixion
alone leaves the direct assertion. Withholding anathema 12 removes
both proofs at once and leaves human suffering OPEN in that fragment.

At Cairo two answers depend on a single passage. In Cyril a single
passage supplies two proofs of **one** answer. The Agda proofs
[Passion.distinct and Passion.shared](../../agda/GrantSupports.agda#L187-L200)
distinguish the derivations while tracing both to the same document.
Suppose a second editor accepts the human attribution for crucifixion
alone, leaving the inference to `cross`. With the anathema retained,
both editors support human suffering. Without it, both leave the
question OPEN. Yet withholding crucifixion alone from both accounts
leaves the first editor with a direct assertion and the second with
no proof. Withholding the direct assertion instead preserves their
agreement through `cross`.

The qualification “is said” in [Leo’s Letter 28 to Flavian, V, opening
paragraph](../../sources/04-ephesus/README.md#god-suffered) raises a
different doubt. The mapping for `Leo28` licenses a personal attribution
of crucifixion in the human nature. If an editor hears a report alone,
the only grant disappears and human suffering is OPEN. These two
accounts differ before we withdraw anything. Both rival mappings are
hypothetical. Neither changes what the registered excerpts supply.

### Which passage in Cyril’s letter?

Cyril’s [second letter (`431`)](../../sources/04-ephesus/case.json)
poses a different difficulty. To attribute the child’s suffering to
the Word, the [rule `passion`](../../casaubon/corpus.py#L70) needs
the identity of the child with the Word. Withholding *Cyril II, union
and birth* removes that premise. Withholding *Cyril II, suffering*
instead removes the child’s suffering itself. Either choice leaves
the human attribution OPEN, but only the second also removes the
explicit denial of divine suffering. As with anathemas 4–5 and 7–8
at `553`, two equally economical choices for one reading cease to
be interchangeable when the other reading must use the same evidence.

The second choice explains why nine independent withdrawals become
seven shared ones. Both accounts can withhold the suffering passage
at `431` and [Gregory’s attribution of the passion in Letter 101](../../sources/12-gregory/case.json).
The flesh reading also requires Cyril’s twelfth anathema, the opening
of [Leo’s Letter 28, V](../../sources/04-ephesus/case.json) and
anathema 10 of `553` to be withheld. The divinity reading instead
requires Nestorius’s reply on impassibility and the Marian title
and the exclusions in the Chalcedonian Definition. Only Cyril’s
suffering passage and Gregory’s attribution occur on both lists.
Withholding both proofs at
`Cyril12` together has already reduced the independent cost of the
flesh reading to five. Neither calculation decides how to read Cyril’s
phrase or Vincent’s *non confundendo*.

## When can a withdrawal expose a difference?

In the second letter the human attribution and the denial of divine
suffering stand together. To ask whether they can come apart, we
compare `suffered(word,human)` with **the denial**
`!suffered(word,divine)`. Both are SUPPORTED at `431`. Asking instead
whether the Word suffered in his divinity would give OPPOSED from
the start. The denial is a claim in the text’s mapping. A proof that
we cannot derive its opposite is a separate matter.

Withholding *Cyril II, union and birth* leaves the denial in §2
intact while the human attribution becomes OPEN. This is the only
single passage that separates the answers. Withholding *Cyril II,
suffering* leaves both OPEN. The same distinction explains why the
[anathemas of 553](../../sources/06-one-nature/README.md) can support
both `united` and `!count(natures,one)` on different grounds.
Anathemas 4–5 supply union and the exclusion of division. Without
them the count of two in 7–8 still excludes exactly one nature.
Withholding 7–8 instead costs the argument both that count and the
exclusion of fusion, leaving both answers OPEN. Here too the first
withdrawal uniquely separates at cost one. Neither inference equates
the council’s language of union with a numeral.

The [argument from minimal supports](theory.md#constructing-the-classes-without-a-table-of-partners)
explains when two accounts agree under every addition of premises.
Its test for a surviving proof applies here once we describe each
proof by the units it needs. The further question is how few units
an editor may withhold to distinguish the accounts. A choice of
retained grants that would distinguish them may be unavailable when
the grants belong to one passage.

From the closure of the retained grants we record whether the
question itself follows and whether its opposite follows. For either
coordinate let $L$ and $R$ be the two families of proof supports.
Each support lists the editorial units needed by one proof. A unit
withheld in both accounts has no effect where it supplied no grant.
A common withdrawal $W$ leaves that coordinate present only on the
left exactly when

$$
  (\exists S\in L\; S\cap W=\varnothing)
  \quad\text{and}\quad
  (\forall T\in R\; T\cap W\ne\varnothing).
$$

The untouched support supplies a proof on the left. Any surviving
proof on the right would use none of the units in $W$, contradicting
the second condition. Conversely, any difference in verdicts gives a
coordinate and a side with a surviving proof, while every proof of
the corresponding sign on the other side has lost a premise.
Thus the least cost is the minimum of $|W|$ over **admissible**
withdrawals satisfying the test in either direction on either
coordinate. Every such set at the minimum is a witness. The empty
set witnesses cost zero for Leo. For Cyril’s two accounts of the
anathema there is no witness at all under the passage policy.

When every subset of units may be retained, agreement under all
withdrawals is itself an instance of the minimal support argument.
The smallest sets under inclusion that suffice for each sign recover
its minimal supports. Equal answers for every retained set therefore
force the same minimal supports on each side, and conversely.
This explains how grouping can hide the difference in Cyril. Both
of his derivations project to the very same passage, so omitting
one derivation leaves the family of minimal passage supports unchanged.

Under that same freedom of choice, suppose a coordinate has just one
support on each side. Withholding any single unit in their symmetric
difference separates the answers.
A unit common to both destroys both proofs, and one outside both
leaves both intact. Equal supports therefore survive or fail together
under every withdrawal. This explains why the two examples from
`431` and `553` have unique answers. In each, one proof needs two
passages and the other needs just the second. If two proofs instead
need disjoint passages, there can be several cheapest choices.
At `553`, for instance, the count of one essence depends on anathema 1
alone. Against `united`, any one of 1, 4–5 or 7–8 separates the answers.

## Scope and offline check

The test covers all eleven within-phrase pairs and 114 direct grants.
It compares all 539 local contexts obtained by withholding zero, one
or two grants per document, pairing contexts independently and also
using each in common. Every differing entry admits a common tie within
two withdrawals, so larger local choices cannot improve that cost.
Each side can already reach OPEN within two, which also bounds the
independent search. A separate backward construction enumerates proof
leaves and tests subsets in increasing size through the first set
meeting every proof. For the passage comparison the test exhausts all
128 local contexts formed from 37 groups, including retention of none
or all at each key, and checks the minima against the grouped proof
leaves. It also checks every minimizing set of passages, including
the alternatives at `431` and `553`.

For separation we compare the thirteen distinct questions in the
phrase readings and their thirteen opposites in all unordered pairs
within each document. This wider comparison includes questions from
different phrases and counts a pair and its simultaneous reversal of
signs separately when distinct. Of 572 document and sign combinations,
533 have no support, 37 have a single one-passage support and two
have a single two-passage support. Thus the simpler argument covers
every initial agreement here, since absent signs stay absent.

Of 7,150 local comparisons, 1,509 differ already and 5,571 never
separate. In the remaining 70, one passage suffices. Six have a
unique cheapest choice, 54 have two and ten have three. The test
compares every predicted separating set and all cheapest witnesses
with fresh closure over the same 128 contexts. The rival mappings
for Cyril and Leo are checked separately. Neither policy ranks the
historical plausibility of omissions, and OPEN concerns only the
retained fragment under the present rules.

Only the local records were consulted for [Vincent, *Commonitorium*
XIV](https://thelatinlibrary.com/vicentius.html),
[Cyril, second letter and *Twelve Anathemas*, 12](https://www.papalencyclicals.net/councils/ecum03.htm),
[Leo, Letter 28, V](https://www.newadvent.org/fathers/3604028.htm),
[Constantinople II](https://www.papalencyclicals.net/councils/ecum05.htm),
[Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
and [Cairo](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).
The linked editions remain unconsulted. The cost argument goes beyond
the Agda checks of the specified contexts.

```sh
python3.12 -B -m unittest tests.test_inquiry_fragile_readings
```
