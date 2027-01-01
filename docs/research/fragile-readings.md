# Which distinction is easiest to lose when an editor withholds premises?

[Investigations](README.md) · [Source notes](../../sources/05-chalcedon/README.md) · [Executable check](../../tests/test_inquiry_fragile_readings.py)

In his analogy of soul and flesh, Vincent of Lérins describes the
Word of God uniting himself to humanity *non confundendo*. The
[local excerpt and gloss](../../sources/catalog.json#L285-L301)
render this “without confusion”. Does that rule out making a single
substance of divinity and humanity? The
[mapping for `Vincent14`](../../sources/05-chalcedon/case.json)
takes it to do so. On that reading, the analogy counts against
“one nature” understood as **fusion**. It leaves **exactly one
nature** open, since the excerpt gives no count.

Suppose we accept the translation but hesitate to give “without
confusion” that precise force. We still credit Vincent with affirming
the union and denying that the Word himself changes. Under our
rules even those two claims together leave open whether divinity
and humanity form a single substance. If we withhold the separate
denial of fusion (`!fusion`), we lose Vincent’s only objection to
the fusion reading. The numerical reading was open all along.

Across the reference edition, three witnesses distinguish fusion
from number, while only two distinguish natural from personal will.
Yet each distinction takes three individual premises to erase. The
reason lies in §8 of the Cairo agreement, where two premises answer
different questions about Christ’s will. We will see why the
distinction about will becomes easier to lose only when we withhold
whole passages and use the same evidence for both readings. Then
we turn the inquiry around. When two answers agree, what can we
learn by withholding a passage that only one of them needs?

## Where does the third withdrawal go?

For each reading we keep a record of how the 22 documents answer
the question, taking each document separately. A *grant* is a premise
we credit directly to a document. From the grants for its selected
passages we may derive just the claim (SUPPORTED), just its denial
(OPPOSED), or neither (OPEN). After each withdrawal we derive the
consequences afresh. Even a document left with no grants keeps its
place in the record. To erase a distinction the answers must agree
at every entry.

Once we set aside Vincent’s denial, two differences remain. In the
[Exposition following the five synods](../../sources/07-wills/case.json)
we credit Constantinople III (`681`) with a count of two natures.
Two different exact counts of the same thing are incompatible,
so the count of two rules out exactly one. It tells us nothing
about how the natures are united. The local Greek excerpt (E02)
does add *ἀσυγχύτως*, “without confusion”. In the reference edition
we credit Vincent’s *non confundendo* with a separate denial of
fusion but make no such inference from the council’s Greek.
That choice makes the council a witness to the distinction.
The numerical reading is OPPOSED and fusion is OPEN. Crediting the
council with the denial would leave both readings OPPOSED.

The Cairo agreement (`2014`, §§4–5) gives us the reverse of the
council’s answers. We credit it with excluding fusion but leave
the count OPEN. Withholding Cairo’s denial thus removes the last
distinctive objection to fusion. Withholding the council’s count
removes the only distinctive objection to exactly one nature.
Only [Chalcedon, final confession](../../sources/05-chalcedon/case.json)
and [Constantinople II, anathemas 7–8](../../sources/06-one-nature/case.json)
still oppose both readings. Every other entry is OPEN.

The [one-withdrawal comparison](README.md#what-if-the-copy-omits-the-editors-decision)
allowed each account to lose just one grant. With Vincent’s denial
withheld on the fusion side and the council’s count on the numerical
side, Cairo still distinguished the readings unless the copy lost
that entry. Here a third withdrawal lets us keep Cairo in the record
with both questions OPEN.

For “one will” we need two withdrawals from Cairo §8 itself. In the
[case 07 account](../../sources/07-wills/README.md), both the council
and Cairo count two natural faculties of willing, one for each of
Christ’s natures. Only Cairo also counts one personal will of the
acting subject. A count of two natural wills excludes one natural
will. It cannot exclude one personal will, since we have changed
what we count.

At Cairo, then, “one will” is OPPOSED on the natural reading and
SUPPORTED on the personal reading. Withholding the personal count
alone leaves both witnesses opposed to one natural will. Withholding
both natural counts instead leaves Cairo’s support for one personal
will intact. We need all three withdrawals. Neither the unity of
the subject nor the agreement of the wills supplies a missing
personal count under these rules.

The [original dialogue](../../sources/07-wills/dialogue.txt) and its
[eight-move reduction](error-correction.md#two-ways-to-get-the-same-record)
let us hear the difference. Starting without local grants or chosen
readings, A and B deliberately share `681` to vary the meaning while
holding the evidence fixed. The initially AMBIGUOUS question receives
OPPOSED for A’s natural reading and OPEN for B’s personal reading.
Only B adds Cairo and gets SUPPORTED. Here we consider Cairo on its
own, as in [OneWill.certified](../../agda/Separation.agda), so we can
tell which passage supplied each count.

## When can one withdrawal serve both readings?

The first table lets us compare two ways of editing the record.
With **independent** choices we can withhold just the two natural
counts in one account and just the personal count in the other.
A budget of two *per account* thus covers either side, with three
withdrawals in total. With a **shared** choice both readings must
use the same remaining grants. We still pay for three withdrawals
because the two lists have no grant in common.

In either case we can solve the problem one document at a time.
[Independent.combine](../../agda/Observations.agda) lets us assemble
local ties because even editors bound to use the same evidence for
both readings at Vincent can decide afresh at Cairo. Each document
bears its own costs, so the local minima add.

Why must we lose both counts at Cairo? Withdrawing evidence cannot
turn an objection to one natural will into an affirmation of it,
or supply an objection to one personal will. The only answer within
reach of both readings is OPEN. The same reasoning applies wherever
answers differ in these eleven comparisons. They share neither
affirmation nor denial, and every proof available after a withdrawal
was already available before it. So we must break every proof of
either sign by removing at least one of its grants. We can leave
matching entries intact.

Independent editors can therefore attain both minima at once.
The larger minimum gives the least uniform budget per account and
a lower bound on the shared cost, since a common choice must work
for each reading. Their sum gives an upper bound. Combining both lists
leaves both readings OPEN at every difference, with each common
grant charged only once. This reasoning needs reconsideration for
answers sharing a sign or for a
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

A third reading of “one nature” takes the phrase to describe how
Christ’s divinity and humanity are united. Which rival is easier to
confuse with this reading? With separate accounts, union and number
can coincide on three withdrawals apiece, while fusion needs four
on its side. Sharing evidence reverses the order. At `451`, `553`
and `2014` each denial of fusion also helps establish
[union without fusion or division](../../casaubon/corpus.py#L74-L75).
Withdrawing it leaves both readings OPEN. Vincent lacks the denial
of division required by the rule, so only the fusion answer changes
there.

The count of two natures plays no part in that rule. At `451` and
`553` we must withdraw the count as well as break the argument for
union, bringing the shared cost to six against four for union and
fusion. Yet at Chalcedon the count and the denial of fusion come
from the same confession. What if the editor doubts the use of that
whole passage?

## What changes when a whole passage is withheld?

We treat all grants under one exact locator in a document as a
passage. For example, the [mapping for `553`](../../sources/06-one-nature/case.json)
groups anathemas 7–8 together. Withholding them takes away both the
count of two and the denial of fusion needed to prove `united`.
Withholding anathemas 4–5 would also break the proof of union, but
the count would survive. Only the first choice leaves both union
and number OPEN.

For any grouping of grants, a proof survives exactly when we keep
every group it draws on. We must therefore withhold at least one
group per proof. With choices free across documents,
[Independent.combine](../../agda/Observations.agda#L69) still lets
us assemble the local solutions.

Each differing key costs at least one passage because a withdrawal
elsewhere leaves its answers intact. In all eleven comparisons one
passage at each such key suffices to make both answers OPEN. Hence
the shared cost counts differing keys. Each independent account can
use the same passages, skipping keys where its answer was already OPEN.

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

With independent accounts both opening comparisons still cost
two passages on one side and one on the other. The shared cost
turns on whether the single passage is already among the two.

For either “one will” or “two wills”, the natural reading loses its
evidence when we set aside the council’s Exposition on natural
volitions and action and [Cairo §8](../../sources/07-wills/case.json).
That second withdrawal also removes the only personal count. The
shared cost falls to two, though losing §8 costs Cairo its counts
of subjects and operations as well.

For fusion and number there is no such saving. The denials of
fusion come from Vincent’s analogy and Cairo §§4–5, the count
from the council at `681`. All three passages must go. At `451` and
`553`, where count and denial do come together, the two readings already agree in opposition.

It is **union** versus number that benefits there. Withholding the
final confession and anathemas 7–8, together with Cairo §§4–5 and
the passage following the five synods at `681`, brings the shared
cost down from six to four. Union versus fusion now costs just as
much, with Vincent’s analogy in place of the passage at `681`.

For *hypostasis* the question is whether to count the divine essence
or the persons who share it. The
[Alexandrian agreement (`362`, §§5–6)](../../sources/02-hypostasis/case.json),
the [Trinitarian confession in the letter of `382`](../../sources/03-constantinople/case.json)
and anathema 1 of `553` each supply one essence and three hypostases.
Withholding all three clears the personal count for either numeral.
To clear the essence count as well we need only add Tertullian’s
gloss on John 10:30 (`Tert25`, 25.1), which counts essences alone.
The shared cost falls from seven to four while both independent
costs stay fixed.

### Two proofs in one confession

Only the flesh reading of “God suffered” gets cheaper even for an
editor working alone. The reason lies in the repeated words “in the
flesh” in [Cyril’s twelfth anathema](../../sources/04-ephesus/README.md#god-suffered).
They qualify both suffering and crucifixion. The
[mapping for `Cyril12`](../../sources/04-ephesus/case.json) attributes
both events to the Word in his humanity. Even without the direct
assertion `suffered(word,human)`, the [rule `cross`](../../casaubon/corpus.py#L72)
derives it from `crucified(word,human)`. Withholding crucifixion
alone leaves the direct assertion intact.

Where Cairo §8 supplies two answers, Cyril supplies two proofs of
**one** answer. The Agda proofs
[Passion.distinct and Passion.shared](../../agda/GrantSupports.agda#L187-L200)
distinguish the derivations while tracing both to the same document.
Withholding anathema 12 removes both proofs at once, leaving human
suffering OPEN. The independent cost falls from six to five.

Grouping the two clauses also hides a disagreement. Suppose a second editor grants
crucifixion alone and relies on `cross` for suffering. Keeping the
anathema gives both editors SUPPORTED and losing it gives both OPEN.
To tell their accounts apart we must withhold just the crucifixion.
Only the first editor can still point to a direct assertion of
suffering. Withholding that assertion instead would leave both
editors able to infer suffering from the cross.

In [Leo’s Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/README.md#god-suffered)
the decision turns on “is said”. The mapping for `Leo28` takes this
as warrant to attribute crucifixion to the Word in his humanity,
so `cross` gives us suffering. An editor who hears a report alone
withholds the sole grant. Human suffering is then OPEN, and the
accounts differ from the outset. Both here and in Cyril the rival
mapping is hypothetical.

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

Two overlaps bring nine independent withdrawals down to seven shared
ones. Both accounts can withhold the suffering passage at `431` and
[Gregory’s attribution of the passion in Letter 101](../../sources/12-gregory/case.json).
The flesh reading also loses Cyril’s twelfth anathema, the opening
of [Leo’s Letter 28, V](../../sources/04-ephesus/case.json) and
anathema 10 of `553`. The divinity reading loses Nestorius’s reply
on impassibility and the Marian title and the exclusions in the
Chalcedonian Definition.

## When can a withdrawal expose a difference?

In Cyril’s second letter we chose the passage that would erase
two answers together. The passage we passed over can show how
they come apart. To see this, keep the human attribution
`suffered(word,human)` and change the second question. The claim
that the Word suffered in his divinity is OPPOSED from the start.
Its **denial**, `!suffered(word,divine)`, is SUPPORTED, just like
the human attribution. That denial is a claim credited to §2.
Proving that no derivation of its opposite exists is a separate task.

Only *Cyril II, union and birth* separates the two answers in one
withdrawal. Without the identity of the child and the Word, the
human attribution becomes OPEN while the denial in §2 stands.
Withholding *Cyril II, suffering* leaves both OPEN.

The [anathemas of 553](../../sources/06-one-nature/README.md) show
why this works. Again one proof needs two passages and the other
needs only the second. To prove `united` we need union and the
exclusion of division from 4–5 as well as the exclusion of fusion
from 7–8. To prove `!count(natures,one)` the count of two in 7–8
suffices. Only withholding 4–5 separates the answers in one move.
Withholding 7–8 leaves both OPEN. Neither inference equates the
council’s language of union with a numeral.

In the two accounts of Cyril’s twelfth anathema, both editors can
infer suffering from crucifixion. As long as that proof survives,
we cannot tell from their answers which editor also grants the
direct assertion of suffering. To tell them apart we must keep
that assertion and withhold crucifixion. If we can withdraw only
whole passages, the very passage we need to keep is the one we
need to withdraw.

The [argument from minimal supports](theory.md#constructing-the-classes-without-a-table-of-partners)
asks when accounts agree under every addition of premises. We can
apply it here by asking which sets of premises still suffice for
a proof after a withdrawal. To separate the answers we must protect
one proof on one side while breaking **every** proof of the
corresponding sign on the other.

From all the consequences of the retained grants (their *closure*)
we record whether the claim follows and whether its opposite follows.
For each of these two questions, or *coordinates*, a *support* lists
the units one proof needs, whether individual grants or whole passages.
For a fixed coordinate let $L$ and $R$ collect all such supports on
the left and right **before** any withdrawal. We make the same
withdrawals $W$ on both sides, with no effect where a unit supplied
no grant. The coordinate survives only on the left exactly when

$$
  (\exists S\in L\; S\cap W=\varnothing)
  \quad\text{and}\quad
  (\forall T\in R\; T\cap W\ne\varnothing).
$$

The first condition leaves one support untouched. The second says
that every support on the right loses at least one unit, so no
proof there survives. Conversely, whenever verdicts differ, one
side retains a proof of some sign and the other has no surviving
proof of that sign. Trying both directions and both coordinates
therefore gives the least cost by minimizing $|W|$, the number of
units withheld, over **admissible** choices satisfying the test.
Each minimizing set is a witness. For Leo the empty set suffices.
For the two accounts of Cyril’s anathema no set of whole passages
works.

If we can retain any subset of units, agreement under all withdrawals
is an instance of the minimal support argument. Among the sets that
suffice for a sign, those from which nothing can be dropped are
exactly its minimal supports. Equal answers for every retained set
therefore give equal minimal supports for each sign. Conversely,
a sign follows as soon as we keep any one of its minimal supports.
In Cyril’s twelfth anathema both proofs need the same passage.
Dropping the direct proof leaves this minimal support unchanged.

Under the same freedom of choice, a coordinate with just one support
on each side is especially easy to check. The units belonging to
exactly one support form their *symmetric difference*. Withholding
any one of them separates the answers. A common unit destroys both
proofs and an outside unit leaves both intact. Equal supports thus stand or fall together.
At `431` and `553` just one passage belongs to only one of the two
supports in each example. Disjoint supports can give several cheapest
choices. At `553` the count of one essence needs only anathema 1,
so withholding any one of 1, 4–5 or 7–8 separates it from `united`.

## Scope and offline check

For all eleven pairs of readings of the same phrase, the test
recomputes consequences in 539 local contexts, withholding zero,
one or two grants per document from 114 grants in all. It pairs contexts
independently and also uses each in common. At every difference
two withdrawals or fewer suffice to make both answers OPEN together.
That bounds each independent minimum as well. A backward search
from the same rules and grants lists the premises of each proof and
tries sets of withdrawals in increasing size until one meets every
proof.

Grouping the grants by passage gives 37 groups and 128 local contexts
across the documents. The test exhausts these, including retaining
none or all at each key, and checks the minima against the grouped
proofs. It checks every minimizing set of passages, including the
alternatives at `431` and `553`.

To look for differences we widen the comparison to all unordered
pairs drawn from the thirteen distinct questions and their thirteen
opposites within each document. This includes pairs across phrases
and counts a pair and its simultaneous reversal of signs separately
when distinct. Of 572 document and sign combinations, 533 have no
support, 37 have a single one-passage support and two have a single
two-passage support. Since absent signs stay absent, the simple
test for single supports covers every initial agreement here.

Of 7,150 local comparisons, 1,509 differ already and 5,571 never
separate. In the remaining 70, one passage suffices. Six have a
unique cheapest choice, 54 have two and ten have three. The test
compares every predicted separating set and all cheapest witnesses
with fresh closure over the same 128 contexts. It checks the
hypothetical mappings for Cyril and Leo separately.

These costs give no ranking of the historical plausibility of
omissions. For Vincent they locate exactly what hangs on *non
confundendo*. Withholding the technical denial costs us his
objection to fusion. Whether his words warrant that objection
remains a question for the reader of the Latin.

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
