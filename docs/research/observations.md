# Can the same witnesses distinguish readings when editors disagree?

[Research](README.md) · [Witness selection](witnesses.md) · [Executable check](../../tests/test_observations.py)

If the Word of God was crucified in the flesh, in what sense did
he suffer? The Word here is the Son of God. A reader can attribute
suffering to Christ in his humanity without deciding whether he
suffered in his divinity. Our reading of anathema 10, one of the
formal condemnations issued by the Second Council of Constantinople
in 553, gives grounds for just that distinction.

Take the claim that God suffered. A document can distinguish the
two readings of that claim even if its selected passages settle
only one of them. We call it a *witness* to the distinction because
the readings receive different answers there. Across the seven
phrases studied in Casaubon, two of the 22 documents suffice to
distinguish every reading from its rivals. Both pairs that work
rely on the same clause about crucifixion.

An editor maps a passage to a set of starting premises, or *grants*,
by deciding which claims the passage warrants. Suppose we must
choose our documents before the editor decides whether to keep all
the grants or withhold **any one grant from the mapping of
Constantinople II**. All other documents retain their usual readings.

**Three witnesses are necessary.** Of the 28 smallest selections that
work throughout, seven still include Constantinople II (`553`). The
other 21 dispense with it altogether. One brings together Alexandria
(`362`), Chalcedon (`451`) and Constantinople III (`681`).

## The clause that changes the minimum

The [mapping of 553](../../sources/06-one-nature/case.json) assigns
two grants to anathema 10. One affirms that the Word is divine.
The other, `crucified(word,human)`, says that the Word was crucified
in his humanity. From the second premise Casaubon’s rule `cross`
derives suffering in the flesh. The verdict is SUPPORTED. Suffering
in divinity remains OPEN because neither the claim nor its denial
follows from the selected clauses under these rules.

Now keep the affirmation of divinity but withhold the crucifixion
premise. The rule has lost its starting point, and nothing else in
the fragment establishes suffering in the flesh. Both readings now
receive OPEN. Withdrawing the grant tests our dependence on a reading
while leaving the text untouched. Some omissions are much harder to
defend historically than others.

Why can neither of the [two pairs](witnesses.md#why-two-become-five)
recover the distinction? Each needs either Constantinople III or the
Cairo agreement of 2014 (`2014`) to distinguish the capacities for
willing that belong to Christ’s natures from the will of the person
who acts. Neither document distinguishes the readings of suffering.
That leaves one place for a witness that can settle this comparison
and also distinguish two senses of *hypostasis*. Is a speaker counting
the divine essence shared by Father, Son and Spirit, or the persons
who share it? Only `553` does both jobs on the original reading.
Once it loses the distinction about suffering, a reader needs a
third document.

A reader already consulting `553` and `681` can keep both and add
Chalcedon for suffering. A reader starting afresh can also replace
`553` with Alexandria for hypostasis. In either selection,
Constantinople III distinguishes the readings of will and works
with Chalcedon to separate three meanings of one nature. The phrase
can describe a union that keeps humanity and divinity distinct
without dividing Christ, a fusion that blends them, or an exact
count of one nature. Chalcedon distinguishes union from each rival
but opposes both fusion and the count of one. Constantinople III
leaves fusion open while ruling out one nature, so it separates
the pair that Chalcedon leaves tied.

If we can wait for the editor’s decision, a pair suffices in 15
of the 16 cases we checked. Of the original mapping and the 15
single omissions, only the omission of the crucifixion premise
raises the minimum to three. A historian who wishes to retain a pair thus
knows which premise needs defending.

## What does a collection let us observe?

What does a reader recover by consulting Chalcedon? Where `553`
supports suffering in the flesh and leaves suffering in divinity
open, Chalcedon denies suffering in divinity and leaves suffering
in the flesh open. Either document distinguishes the readings.
A reader seeking positive evidence of suffering in the flesh,
however, cannot cite the selected clauses of Chalcedon in place
of anathema 10.

We can now specify what the count of witnesses measures. Each of
the two phrasings about nature admits three readings, giving three
pairs apiece. The two phrases about hypostasis, the two about will
and the one about suffering each contribute a single pair.

Let $P$ consist of the eleven unordered comparisons **within** the
seven phrases. For a document $d$, let $B_d$ contain just those
comparisons on which the verdicts differ. A difference at
any one witness suffices, so a selection $S$ separates precisely

$$
B(S) = \bigcup_{d\in S} B_d.
$$

Readings of a phrase that give the same verdict at every selected
document form a group. These groups partition the readings, with
each reading in exactly one group. With no witnesses all readings
of each phrase tie. Adding a witness can split a group but can never
reunite readings already distinguished, since we keep each document’s
answers separate. We never pool the grants of different documents
or compare a reading of *will* to one of *nature*.

Combining two selections preserves every distinction made by either
and adds no others. Recovering just the distinctions they share is
harder. A witness to one of those distinctions may bring others
with it that fall outside the intersection.

Order the sets of distinctions we can realize by inclusion. They
form a finite lattice, meaning that any two sets
have both a least upper bound and a greatest lower bound. The first,
their join, is their union. The second, the meet of two sets $X,Y$, is

$$
X\wedge Y = \bigcup_{d\, :\, B_d\subseteq X\cap Y} B_d.
$$

A selection that realizes a lower bound can use only documents
whose distinctions all lie in the intersection. Since every such
document contributes a set below both $X$ and $Y$, their union gives
the greatest lower bound even when no selection realizes the
intersection itself.

The [proof checked by Agda](../../agda/Observations.agda) establishes
these bounds for arbitrary documents and comparisons. In `Family`, a document fits
a profile if every pair it distinguishes belongs to that profile.
The two directions `restrict` and `extend` let us check a bound one
document at a time. A selection stays within a profile exactly when
every selected document fits it. The proofs `greatest` and `least`
give the bounds for meet and join respectively. Which distinctions
actually occur together, and how often, depends on the collection.

### An obstruction to distributivity

To see why the intersection can elude us, let $X=B(451)$, $Y=B(431)$
and $Z=B(\{\mathrm{Vincent14},681\})$, using single keys for singleton
selections. We are comparing Chalcedon, Ephesus (`431`) and a selection
that pairs Vincent of Lérins with Constantinople III. Here U, F and N
stand for union, fusion and number.
Each comparison of nature readings applies to both phrasings.

| Selection | Nature comparisons separated | Other distinctions |
| --- | --- | --- |
| X | U–F, U–N | Suffering |
| Y | None | Suffering |
| Z | U–F, U–N, F–N | Both will phrases |

Both $X$ and $Z$ distinguish union from each of its rivals. Yet
every document that makes even one of those distinctions adds
something outside their intersection. Since no nonempty subset
of the common distinctions is realizable, $X\wedge Z$ is empty.

The only distinction in $X$ missing from $Z$ concerns suffering.
As the middle row shows, $Y$ supplies that distinction alone.
We have $Y\subsetneq X\subseteq Y\cup Z$, so $X\wedge(Y\vee Z)=X$,
whereas $(X\wedge Y)\vee(X\wedge Z)=Y$. Distributivity fails because
of the way distinctions travel together in this corpus.

So far we have recorded both signs of evidence at each witness.
Affirmation alone gives SUPPORTED, denial alone OPPOSED, both together
BOTH and neither OPEN. How much of this structure would remain if we
recorded only one sign?

### Does keeping less evidence simplify the lattice?

| Observation at each document | Realizable sets of distinctions | Pairs distinguished by all documents taken together |
| --- | ---: | ---: |
| Both evidence coordinates | 20 | 11 |
| Affirmative evidence only | 30 | 9 |
| Negative evidence only | 44 | 11 |

The first and last rows agree on the reach of the collection as a
whole. With denials alone we can still distinguish all eleven pairs.
How, then, do the 20 sets of distinctions become 44? Discarding a sign
can never separate a previously tied pair on a **fixed** selection,
but it can erase a distinction at one witness while leaving it intact
at another. Two selections that once gave the same partition can then
give different ones.

The middle row illustrates the same effect when we discard denials.
With full verdicts, Alexandria (`362`) and Tertullian (`Tert25`) each
distinguish both pairs of readings about hypostasis. Alexandria still
distinguishes both on affirmations alone, whereas Tertullian now
separates only the readings of “one hypostasis”. The denial of three
essences disappears from our record, leaving us as little to report
as we had for three persons. Across the collection only nine pairs
remain distinguishable. The 30 sets realizable with affirmations
alone are closed under intersection as well as union, so this
lattice is distributive.

Even with both signs available, nine document keys contribute no
distinctions. The apparent redundancy of one of them, `Augustine5`,
has much to do with our choice of questions. None of the seven
phrases asks about the Spirit’s origin.

## A family of mappings for Augustine

Augustine’s *unum principium* gives us one principle, a single
source of the Holy Spirit. Does that tell us that the Spirit
proceeds from the Son, that is, that the Son participates in the
Spirit’s origin? The [case 13 study](../studies/13-procession.md#augustine5--augustine-de-trinitate)
distinguishes what the numeral supplies from what we learn by
identifying the participants in context.

An editor who confines the evidence to the count can rule out two
principles while leaving the participants unnamed. An editor who
also accepts the identification in the [source notes](../../sources/13-procession/README.md)
takes Father and Son together as the origin. Only then can the rule
`jointson` infer the Son’s participation. The comparison below uses
the count alone in the first trial and the full set of premises
recorded for Augustine in the second. In the formula, `word` again
names the Son.

```python
from casaubon.observations import assess
from casaubon.registry import DOCS

family = {
    "count": ["count(principles,one)"],
    "context": DOCS["Augustine5"].claims,
}
result = assess("proceeds(spirit,word)", family)
print(dict(result.verdicts))
```

| Question | Count | Context | Consequence across these two assignments |
| --- | --- | --- | --- |
| One principle | Supported | Supported | Robust |
| Two principles | Opposed | Opposed | Its denial is robust |
| The Spirit proceeds from the Son | Open | Supported | Possible, without an opposing witness |
| The Spirit is created | Open | Open | Underdetermined |

The numeral accounts for the agreement in the first two rows,
since a count of one excludes two principles. The last two rows
show how much can turn on an OPEN verdict. Withholding the contextual
premise costs us the inference to the Son’s participation, though
neither reading opposes it. On the question of creation even the
fuller reading leaves us without evidence in either direction.

We call a claim robust if every mapping supplies affirmative evidence
and possible if any does. A contested claim requires affirmative
evidence from one mapping and opposing evidence from a **different**
one. Even a robust claim can be contested, since BOTH contributes to
each sign. A claim is underdetermined when it remains OPEN throughout.
Casaubon keeps each verdict along with the names of the mappings
that supply each sign. Which mappings to admit remains a question
for the reader of the passage.

## Does a rebuttal explain the plural?

In Augustine the count stays fixed while the answer about the Son
changes. Much the same difficulty arises even when two readers agree
on every detail of a reported exchange. In the [local paraphrase of
*Genesis Rabbah* 8.9](../history/divine-plurals.md#what-did-the-visitors-hear),
Rabbi Samlai answers visitors who hear several gods in “let us make”
(Genesis 1:26). He points to the singular verb and possessive in 1:27.
The singular verb gives grounds to resist their inference. Yet “he
created” would fit “I will make” equally well. What accounts for the
plural that the visitors actually heard?

After they leave, Samlai distinguishes for his students the first pair
from later generations, in which a man, a woman and the divine presence
take part. **The editorial step is to let the proposal in 1:26 anticipate
the birth of descendants.** Only then does this contrast supply a reason
for plural speech. A reader who confines the proposal to the formation
of Adam and Eve can accept the entire reply and still find the wording
unexplained. An explicit application of the verse to descendants would
favour the first reading. The paraphrase leaves even the precise demand
of the students uncertain.

The [trial rules](../../casaubon/plurals.py) credit a citation of the
singular verb with rebuttal and require both parts of the contrast for
the explanation by generation. We apply them separately to each reply.
A zero means that the material fails to supply that answer under the
chosen test. It says nothing about denial or the audience’s satisfaction.

| Scope of the proposal | Rebuttal (visitors, students) | Explanation (visitors, students) |
| --- | --- | --- |
| First pair alone | (1, 0) | (0, 0) |
| Includes descendants | (1, 0) | (0, 1) |

Within either row the rebuttal score identifies the reply, so it also
determines the explanation score. In the first row always answer zero.
In the second reverse the score. Neither procedure licenses inferring
explanation from a successful rebuttal. Across rows even a record of
**who received which rebuttal** cannot recover the students’ explanation
score. The editor can change that answer without moving a word between
audiences.

More generally, let $R$ record what we observe and $E$ what we want to
recover on a specified set of admissible cases. A function $h$ on the
image of $R$ satisfies $E=h\circ R$ exactly when

$$
R(x)=R(y) \quad\Longrightarrow\quad E(x)=E(y).
$$

Any such function must give one answer to equal records. Conversely,
given a realized record $r=R(x)$, return $E(x)$. The condition makes
the choice of witness immaterial and forces this value everywhere on
the image. No answer is required for an unrealized record. Thus two
editors who can each recover the answers separately can use one
procedure exactly when their answers agree wherever their records
overlap.

[`OnImage.criterion`](../../agda/Observations.agda) specializes the
[reception theorem](../../agda/Manifestation.agda) to one record per
case with no editorial label disclosed. `TwoAudiences.obstruction`
uses the two rows as cases. If we credited the students alone with
the rebuttal in both rows, the same proof would go through. Yet
Samlai cites the singular while the visitors are still present.
To check that attribution, the [finite check](../../tests/test_warrant_explanation.py)
derives the scores for each reply separately and compares both columns
in visitor–student order with the Agda definitions. Agda verifies the
two resulting equalities, `first-pair` and `descendants`.

Imagine instead that the visitors heard the account of generation
as well. On the anticipatory reading both versions of the reply
rebut the objection, but only the
extended reply explains the wording. Combining the grounds in this
trial would misrepresent the reported exchange if attributed to Samlai
as a single answer.

In the independent account in *Sanhedrin* 38b the appeal to 1:27 also
meets the objection. Consultation with the heavenly household explains
plural speech on the occasion itself, whether or not the proposal looks
ahead. Both readings therefore give the second row’s scores for the
objection and the subsequent question. These are two turns without
an attested change of audience. Neither consultation nor the comparison
assigns the advisers a share in making humanity. For both discussions
we rely on the linked local paraphrases. The editions were not consulted.

## A limit on the equivalence relation

In Samlai the two replies remain distinguishable by rebuttal under
either reading. At Constantinople II an editorial decision changes
which claims receive the same answer. This time the disputed
premise comes from anathemas 7–8. The editor records a denial of
fusion as `!fusion`, where the exclamation mark indicates denial.
That premise also helps establish union without fusion or division.

With the denial in place, fusion (F) and an exact count of one
nature (N) tie at OPPOSED, while union (U) is SUPPORTED. Withhold
it and we lose both the objection to fusion and a premise needed
to establish union. U and F now tie at OPEN. The count of two
natures still rules out one, so U and N remain distinguishable.

Grouping F with N on the strength of the first mapping and U with F
on the strength of the second would force us, by transitivity, to
group U with N. We would lose the very distinction that survives
both. Thus “can tie under some mapping” fails transitivity. Each
editorial choice gives a partition, but in general no one partition
represents all possible ties. A guarantee concerns the **same** pair
across every admitted choice.

### When do local ties combine?

To defeat a guarantee for a fixed pair of claims, we need one
permitted reading of the whole selection on which the claims tie
at every witness. Consider the claim that the Spirit has one
principle and the claim that Father and Son together are the
Spirit’s origin. In Augustine the count is already secure. The
only way to obtain a tie is to admit the contextual identification
so that both claims have support.

The Latin creed known as the Quicumque presents the reverse difficulty.
It names Father and Son but gives no count of principles. An editor
can take the words to say that the Spirit proceeds from each, leaving
open whether they constitute a joint source. Then both questions
remain OPEN. Reading the two names as a joint source would settle
the second question alone and break the tie.

An editor free to decide separately can therefore obtain both ties
by admitting joint origin in Augustine and withholding it in the
creed. These choices are **independent** when every combination is
allowed. For any fixed pair of questions we can then combine the
local readings that yield ties into a single assignment, as proved
in [`Independent.combine`](../../agda/Observations.agda).

Suppose instead that an editor requires us to accept joint origin
in both passages or in neither. The choices are now **correlated**.
If we accept it in both, the creed distinguishes the claims. If we
withhold it in both, Augustine does. Agda checks this pattern in
`Correlated`. Whether the two passages warrant a common convention
is a separate question. To see what evidence could decide it, we
need to know exactly how much of each passage the editor selected.

### Does a rational soul warrant a human mind?

In his Second Letter to Nestorius, Cyril describes the flesh as
*ἐμψυχωμένην ψυχῇ λογικῇ*, animated by a rational soul. Why, then,
does a reader looking for an affirmation of Christ’s human mind find
one at Chalcedon but none under Cyril’s letter at Ephesus? The
[local quotation](agreement-topology.md#what-would-we-have-to-read-differently) supplies the wording
for the [Second Letter, on the union](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml).
The [mapping of that passage, `431`](../../sources/04-ephesus/case.json#L8-L15)
records the union and the child’s identity with the Word but leaves
the mind unrecorded. For [Chalcedon’s final confession, `451`](https://www.papalencyclicals.net/councils/ecum04.htm),
the [source note](../../sources/05-chalcedon/README.md#L10) expressly
takes a rational human soul to warrant the narrower claim `mind(word)`.
We consulted the local quotation, gloss and mappings only. Neither
linked edition was checked.

We can see what depends on the missing premise by drawing a
[triangle of shared conclusions](agreement-topology.md#when-one-triangle-replaces-another).
Give each witness a corner and connect two corners whenever the
witnesses affirm the same claim about the child’s human birth,
the Word’s human suffering or his human mind. If all three affirm
one claim, it fills the triangle. Otherwise three sides trace a
loop around an empty centre.

Cyril and Chalcedon agree on the birth. Cyril and
[Constantinople II, `553`](../../sources/06-one-nature/case.json)
agree on suffering, although in our reconstruction Cyril’s argument
turns on the identity of the child and the council’s on crucifixion
in Anathema 10. Chalcedon and `553` (Anathemas 4–5) complete the
circuit by affirming the mind. Pooling the premises would obscure
which pair supplies each side.

Suppose both descriptions of the soul are in scope. Write 1 for
granting the mind on that evidence and 0 for withholding it, keeping
every other grant fixed. No rule concludes either sign of `mind(word)`,
so 0 leaves the question OPEN in these fragments and 1 gives SUPPORTED.
In the order `431`, `451`, the independent choice **01** alone preserves
both registered answers. Reversing them to 10 preserves the number
of affirmations but loses Chalcedon’s agreement with `553`.

Requiring the same decision at both passages is the editor’s step.
It gives an instance of `Correlated` above and of the
[three-constraint test](theory.md#an-obstruction-that-every-pair-misses).
Preserve Cyril’s answer, preserve Chalcedon’s answer, and equate the
two choices. All three requirements together are impossible. Dropping
each in turn admits 11, 00 and 01 respectively, proving minimality.
If equality is fixed in advance, the two labelled demands alone
are minimally incompatible.

Both uniform readings destroy the loop, for opposite reasons. Under
00 Chalcedon and `553` have no side left. Under 11 all three share
the mind, so the triangle fills. More generally, with the other
answers fixed here, the circuit needs Chalcedon’s affirmation to
close and the silence of the selected Cyril fragment to remain
unfilled. Only `431` and `451` among the 22 affirm the child’s birth,
their sole shared affirmation under 01. No triangle can cover
that side, even by way of another witness. This explains why the
named loop detects precisely 01.

But a common standard for interpreting a clause need not imply a
common decision to excerpt it. Consider the [four adverbs of the
final confession](../../sources/catalog.json#L156-L174). As the
[counterpositions study](../studies/11-counterpositions.md#L122-L136)
observes, that shorter excerpt of `451` still excludes fusion but
leaves the mind OPEN. The same reader could answer differently on
the wider confession without changing how she understands a rational
soul.

If Cyril’s selected evidence likewise stops
short of the description of the soul, either standard leaves his
answer OPEN. A uniform willingness to grant the mind wherever that
description is selected now recovers the original loop. The standard
has no occasion to apply at `431`. To infer a difference between
readers we would need evidence that both included the description
and that one declined its force. The omission alone cannot tell us
that Cyril rejected the inference.

In this trial R starts with no documents, grants or readings. The
supposition supplies the disputed grant for Cyril alone. Discharging
it before changing documents keeps the two answers independent.

```dialogue
R uses 431
R ? mind(word)
push
R + mind(word)
R ? mind(word)
pop
R uses 451
R ? mind(word)
```

In this dialogue `?` asks a question and `+` adds a premise after
reporting the current verdict. The addition therefore repeats OPEN
before the next question returns SUPPORTED. The commands `push`
and `pop` mark the beginning and end of the supposition.
Removing the supposition leaves just the two observations
to be preserved, OPEN at `431` and SUPPORTED at `451`.

```dialogue
R uses 431
R ? mind(word)
R uses 451
R ? mind(word)
```

The [regression test](../../tests/test_warrant_reader_scope.py)
uses [`preserving_rows`](../../casaubon/observations.py) to keep
each document’s choices separate until the equality is imposed.
It also tests the circuit under each choice against all triangle
boundaries in the collection. The trial changes no registered grant
or certificate.

## Which local choices extend?

What replaces [`Independent.combine`](../../agda/Observations.agda)
when some choices constrain others? In the
[procession example](theory.md#an-obstruction-that-every-pair-misses)
the Quicumque names two contributors, Father and Son, while Augustine
counts one principle. The statements can stand together if two
contributors can constitute one principle. Suppose instead that an
editor equates the counts. The equation can accommodate
the creed’s number by setting both counts to two, or Augustine’s by
setting both to one. Every pair of constraints admits a match, yet
there is no match for all three.

The constraints form a path with the equation in the middle. The
difficulty is that each end requires a different row of the middle
table. If the path branches into a tree, we face the same question
at every vertex. Which rows can we use consistently throughout?

### A criterion for every row

Each vertex $i$ of a finite nonempty tree carries a finite table $R_i$.
A row assigns values to exactly the variables in a local set $X_i$,
the scope of the table. Wherever a variable recurs it keeps its meaning
and domain. An assignment on the union of the scopes belongs to the
natural join $J$ if its restriction to each scope belongs to the
corresponding table.

In the editorial problem, a row records choices about passages.
For each mapping separately we apply the rules until no further
affirmation or denial follows. This gives its *closure*. From that
closure we read off the observation we seek, such as whether two
verdicts agree, and retain the mappings that pass the test.
A further table can specify which combinations of those choices
are admissible.
The tables constrain how we read the passages without pooling
their grants.

A row has support across an edge if some row at the other end agrees
with it on **all** shared variables at once. Even an empty overlap
requires a row at the other end. A supporting row may itself lose
support elsewhere, so we proceed in rounds. At both ends of every
edge we discard rows that lacked support across that edge in the
previous round. At most $\sum_i |R_i|$ rounds can delete rows.
Write $S_i$ for the tables at stability.

**Projection theorem.** Suppose the vertices containing each variable
form a connected subtree (running intersection). Then at every vertex

$$
S_i = \pi_{X_i}(J).
$$

In other words, the rows left at each vertex are exactly those
we would see there if we listed every complete assignment and
kept only the variables at that vertex. More generally, any agreeing
choice of surviving rows on a nonempty connected subtree extends
to the whole tree.

**Proof.** A global assignment protects all its restrictions in every
round because they support one another. Conversely, suppose we have
chosen agreeing survivors on a nonempty connected subtree. A neighbouring
vertex outside it has a unique edge into the subtree. At stability
the chosen row at the old endpoint has a supporting row across that
edge. By running intersection, every variable the new vertex shares
with any earlier vertex occurs at the old endpoint. The new row
thus agrees with all our earlier choices. Induction extends the choice
to a global assignment. Starting with a single survivor proves the
reverse inclusion.

One nonempty final table therefore suffices for existence. For **every
original row** to extend, the two original tables at each edge must
have equal projections onto their overlap. Necessity follows by
restricting an extension of each row. Conversely, equality supplies
support in both directions, so no deletion occurs and the theorem
applies to every row. Existence
still requires a row somewhere to start with. Disjoint scopes with
nonempty tables recover the finite independent case.

The projections must agree on whole rows. On two copies of $ab$,
the tables $\{00,11\}$ and $\{01,10\}$ offer both bits for each
variable separately, yet they share no row.

For a fixed tree, running intersection is also necessary for
exactness **over all tables** if every variable admits two values.
Where the occurrences of a variable fall into disconnected components,
singleton rows can fix it to different values on two components,
consistently within each, with all other variables fixed alike.
Every edge then passes although the join is empty.

Even checking every pair can miss the difficulty. On the path with
scopes $ab,bc,ac$ over bits, suppose the first two tables require
equality and the last requires inequality. Every pair projects to both bits
on its overlap, so all rows survive. Yet the first two equalities
give $a=b=c$, contradicting $a\ne c$.

### Which choice would change the Latin comparison?

In the Latin comparison, the choice of a row turns on what each
passage says about the participants in procession. Our evidence
comes from the [catalog excerpts](../../sources/catalog.json#L221-L253)
and [case notes](../../sources/13-procession/README.md). The linked
editions were not consulted.

* In [Augustine5, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
  *relative ad Spiritum Sanctum unum principium* fixes one principle
  relative to the Spirit. Since the short clause leaves the names
  unstated, $a=0$ keeps only `count(principles,one)`. The registered
  $a=1$ also accepts `jointorigin(spirit,father,word)` on the strength
  of the catalog’s contextual identification of Father and Son.
* In [Quicumque, Spirit clause following *Filius a Patre solo*](https://sourcebooks.fordham.edu/source/quicumque.asp),
  the names are present. The registered $q=0$ reads *a Patre et Filio*
  distributively, granting `proceeds(spirit,father)` and
  `proceeds(spirit,word)`. The hypothetical $q=1$ adds joint origin.
  Both trials retain the signed denial `!created(spirit)` for
  *nec creatus*, and neither supplies a count. The creed’s authorship
  remains open.

We can now put the [earlier comparison](theory.md#when-a-convention-must-travel-between-texts)
into the form required by the projection theorem. To give one
principle and joint origin the same verdict, Augustine’s table must
retain only $a=1$ (both SUPPORTED) and the creed’s only $q=0$
(both OPEN). These are the registered readings. The two digits
record different editorial acts, identifying the unnamed participants
in one passage and deciding how to read two explicit names in the
other. Equating the digits therefore needs a reason of its own.

A hypothetical policy on $aq$ forms the middle table. Suppose it
requires a uniform reading, allowing only 00 and 11. Every pair of
tables has a match, but the row 11 that fits Augustine fails at the
creed, and the row 00 that fits the creed fails at Augustine. The
middle table empties in the first round and the ends in the second,
leaving `{} — {} — {}` in path order. Admitting one further row, 10,
gives `{1} — {10} — {0}`. A policy therefore permits simultaneous
ties exactly when it contains 10. Even then no other policy row
extends.

The same reasoning explains the conflict over counts. Given one
common respect and counts limited to one or two, the middle table
must allow one principle with two contributors. Equating the counts
rules out precisely the combination we need. Both the equation and
the uniform reading policy are hypotheses outside the registered
calculus.

Uniformity has a cost even **before** we filter for ties. If we
keep the creed’s distributive reading, a uniform policy forces the
narrow reading of Augustine. We lose both the tie in Augustine and
the premise for `jointson`. Allowing 10 lets the contextual reading
stand, while the creed supplies the Son’s participation directly
either way. This trial attributes no shared convention to the
historical witnesses.

We can isolate the consequence for Augustine in a hypothetical
exchange. A begins without documents, grants or readings. With only
the numeral granted, we expect the question of procession from the
Son to remain OPEN until A grants joint origin. Then
[`jointson`](../../casaubon/corpus.py#L80) should give SUPPORTED.
The replay gives both answers in that order.

```dialogue
A + count(principles,one)
A ? proceeds(spirit,word)
A + jointorigin(spirit,father,word)
A ? proceeds(spirit,word)
```

The shorter exchange begins afresh without the count. Though we
lose the evidence for the numeral, the answers about the Son remain
OPEN and then SUPPORTED. The change turns on joint origin alone.

```dialogue
A ? proceeds(spirit,word)
A + jointorigin(spirit,father,word)
A ? proceeds(spirit,word)
```

The [offline check](../../tests/test_structure_descent.py) compares
the survivors with projections of the full join for all 256 binary
table families on the path $a,aq,q$ and all 256 on a star with
centre $a$ and leaves $a,a,b$, including empty tables. It also covers
the failed triangle, all 16 policies on the two Latin choices and
both transcripts. The general projection theorem rests on the prose
proof above. Agda covers the independent and correlated examples.

```sh
python3.12 -B -m unittest tests.test_structure_descent
```

## Does the inference travel with the quotation?

When Gregory of Nazianzus quotes John on the Spirit’s procession
from the Father, he concludes that the Spirit is no creature.
Does the same clause also exclude procession from the Son?
An editor might hesitate to supply “alone” in John yet hear
it in Gregory’s return to the Father as the source. That
change of reading would put exclusion of the Son on exactly the same
footing as denial of creaturehood in a record of verdicts.

The [Latin comparison above](#which-choice-would-change-the-latin-comparison)
already explains how two local ties can require opposite choices.
Here we have a reason to ask for consistency beyond the convenience
of a uniform policy. Gregory appeals to a Gospel saying. The
[case 13 study](../studies/13-procession.md#what-does-gregory-take-from-john-1526)
isolates the effect of adding “alone”. Comparing the citation with
the argument that follows it shows how much depends on **where we
accept Gregory’s inference**.

In [Oration 31 §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L789)
Gregory challenges an interlocutor who allows only the begotten and
the unbegotten. He attributes the words about procession to the
Saviour. The edition’s note identifies John 15:26. After the citation
Gregory resumes with *ἐκεῖθεν* (“from there”) and concludes *οὐ κτίσμα*
(“no creature”). These tentative glosses follow the printed text,
whose apparatus records that *f* omits the repeated verb of procession.
The return to the source helps explain why the Spirit escapes the
interlocutor’s division. Neither the citation nor “from there”
expressly says “alone”.

The Greek is from the local `oration-31` edition (Arthur James Mason,
1899, digital edition 2014), with XML markup omitted, via Open Greek
and Latin [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [registered John1526](../../sources/catalog.json#L206-L220) takes
*qui a Patre procedit* from the [Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html).
The local [Greek](../../sources/_texts/john-wh.txt#L681) and
[Clementine Latin](../../sources/_texts/john-clementine.txt#L681)
distinguish sending from procession. Only the latter enters our
comparison. We consulted the local files and catalog only. The
citation identifies neither Gregory’s exemplar nor a Latin source.

### What would make the two answers coincide?

We ask whether the Spirit is created (`created(spirit)`) and whether
the Spirit proceeds from the Son (`proceeds(spirit,word)`). These are
distinct questions outside the seven phrases. A tie means only that
the answers carry the same signs of evidence. We close each passage
separately, taking `proceeds(spirit,father)` as the entire Gospel
mapping and as our rendering of the cited relation in Gregory.
For the argument in §8 we also record Gregory’s own conclusion as
a signed grant, `!created(spirit)`. This second mapping is a trial.
Gregory appears here as a reader of John, with no separate registered
document for this passage.

Reading 0 leaves the relation unqualified. Reading 1 adds
`soleorigin(spirit,father)`, from which
[`solenotson`](../../casaubon/corpus.py#L86-L87) derives a denial of
the Son’s participation. Each cell gives creation first, then
procession from the Son.

| Scope | 0 · From the Father | 1 · From the Father alone |
| --- | --- | --- |
| John 15:26, relative clause | OPEN, OPEN | OPEN, OPPOSED |
| Oration 31 §8, citation and inference | OPPOSED, OPEN | OPPOSED, OPPOSED |

The two ties conceal opposite situations. In John neither claim has
evidence on the registered reading. In Gregory the editor must supply
“alone” to obtain two denials. Thus the only simultaneous tie reads
John as 0 and Gregory as 1. An editor who requires the cited relation
to keep its force must give up one tie. Keeping John at 0 then leaves
the Son’s participation OPEN even in Gregory’s argument. His denial
of creaturehood survives intact.

This is an instance of [`Correlated`](../../agda/Observations.agda).
With separate variables $j,g$ the three requirements $j=0$, $j=g$,
$g=1$ are minimally incompatible. Dropping each in turn admits 11,
01 and 00 respectively. With equality fixed, the two passages alone
form a minimal obstruction. Admitting just 01 repairs the policy,
at the cost of allowing the surrounding argument to strengthen the
quotation. Nothing in this test attributes that strengthening to Gregory.

### How far does the argument extend?

In both comparisons one sign does all the work. For Augustine and
the creed it is affirmation. The count has a fixed answer in each
passage, while joint origin receives support exactly under choice 1.
For John and Gregory it is denial. The evidence against creaturehood
stays fixed in each passage, while the Son’s participation meets
opposition exactly under choice 1. Keeping affirmations alone would
preserve the Latin obstruction and erase the one in Gregory.

Suppose in any nonempty finite collection the relevant evidence
coordinate for the first question has a fixed value $d_i$ at passage
$i$, while for the second it equals the common choice $b$ in
$\{0,1\}$. Suppose the other coordinate agrees between questions
at every passage under either choice. Then the verdicts differ
exactly where $d_i \ne b$. Choice 0 separates the questions at
all the ones, and choice 1 at all the zeros. The smaller group
therefore gives the [minimum distance](error-correction.md) between
the two lists of verdicts. Every minimal obstruction consists of
one passage from each group, since any such pair defeats both
choices and a single group admits its own value throughout.

This explains why the boundary of the quotation matters. Stopping
before Gregory’s inference gives two copies of the relation alone,
so 00 works. Conversely, suppose an editor accepts the inference
from procession from the Father to denial of creaturehood as a rule
wherever the relation occurs. Both passages now yield the denial,
so 11 works. Accepting that rule only for Gregory reproduces the
table exactly. Even complete local closures there cannot tell us
whether the editor recorded his conclusion or licensed his inference.
Applying the inference to John reveals the difference. This proposed
rule belongs only to the comparison.

### Replaying the two ties

In this hypothetical exchange R starts without documents, grants
or chosen senses. The first supposition tests exclusivity in John.
After discharge, R reuses the one relation to model the citation
and adds Gregory’s conclusion. The four pairs of answers reproduce
the table in row order. OPEN concerns only the selected fragment
and rules. A signed denial supplies evidence against a claim, distinct
from a constructive proof that no derivation of the claim exists.

```dialogue
R uses John1526
R ? created(spirit)
R ? proceeds(spirit,word)
push
R + soleorigin(spirit,father)
R ? created(spirit)
R ? proceeds(spirit,word)
pop
R - created(spirit)
R ? created(spirit)
R ? proceeds(spirit,word)
R + soleorigin(spirit,father)
R ? created(spirit)
R ? proceeds(spirit,word)
```

Deleting the supposition and the two questions immediately after
the denial leaves just the two ties. From the same empty start
we obtain OPEN twice and OPPOSED twice. The transcript permits
the switch from 0 to 1 that a uniform policy forbids.

```dialogue
R uses John1526
R ? created(spirit)
R ? proceeds(spirit,word)
R - created(spirit)
R + soleorigin(spirit,father)
R ? created(spirit)
R ? proceeds(spirit,word)
```

The [Python check](../../tests/test_grounds_assignment.py) covers
both transcripts, all four local reading pairs and the four ways
to accept the trial inference across two passages. Agda checks the
abstract obstruction. These trials add no certified contexts.

```sh
python3.12 -B -m unittest tests.test_grounds_assignment
```

## Can Gregory stand alone?

If Gregory’s return to the Father warrants adding “alone”, where
else would we accept that reading? Requiring John himself to bear
the exclusive sense settles the comparison above. But an editor
might accept **either** the Gospel clause **or** a parallel
confession as sufficient corroboration. In that case even a reader
who knows every permitted reading of every pair can miss the cost
of strengthening Gregory’s words.

In the [tree argument](#a-criterion-for-every-row) we began with
several tables and asked which readings could satisfy them all.
Here we begin with one table of permitted readings for the whole
collection. To study two passages we keep just their two entries
from each row. This shorter table is the *pair projection*. In the
[reconstruction of ordered sources](../laws/Origins.md#does-pairwise-agreement-supply-the-shape)
a single report fixes the common shape once the shapes agree in pairs.
Here two reports can agree while relying on different choices at a
third passage.

The third witness is the creed attributed to Constantinople I,
[`381`, Spirit clause](../../sources/catalog.json#L79-L94). In the
[parallel creeds, 381 column](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
the catalog places *ἐκ τοῦ πατρὸς* in the account of procession.
The Son appears with the Father in the account of worship. The
[mapping](../../sources/03-constantinople/case.json) therefore grants
procession from the Father and shared worship. Under the registered
rules the latter supplies no denial of creaturehood. The
[letter of 382](../../sources/03-constantinople/README.md) supplies
that denial in its own confession of the Trinity. The distinction
between the witnesses matters even if a reader thinks that worship
already implies as much. Only the local catalog and mappings were
consulted for the creed and letter.

In the order John, creed, Gregory, write 1 for adding the exclusive
premise and 0 for leaving it out. We keep the two questions and
the boundary of Gregory’s argument fixed as above. Closing the full
`381` fragment separately gives the same answers as John under
both readings. Consequently **001** is the only way to tie the
answers at all three passages. The last bit owes its force to
Gregory’s denial of creaturehood, which makes a second denial
necessary for a tie.

Suppose now that an exclusive reading in Gregory requires an exclusive
reading in at least one of the other two passages. This hypothetical
editorial condition excludes exactly 001. It assumes neither literary
dependence nor agreement between authors. Every pair still admits
the desired ties, even when we require a complete admissible reading
as evidence for each pair.

| Passages required to tie | Complete reading | Where the answers differ |
| --- | --- | --- |
| John and creed | 000 | Gregory |
| John and Gregory | 011 | Creed |
| Creed and Gregory | 101 | John |

The last two rows both give Gregory two denials. In each case
the passage outside the comparison bears the cost of corroboration.
Keeping John and the creed unqualified together forces Gregory back
to 0. His denial of creaturehood stands, while procession from the
Son remains OPEN. If the editor instead allows the argument of §8
alone to justify an exclusive reading, admitting 001 restores all
three ties **without changing any pair projection**.

Changing the scale of the evidence has a different effect. Adding
`382` to the creed’s context makes 011 work under the original
condition, since now the middle passage too can give two denials.
This control pools the two council fragments only. It gives no reason
to assign the letter’s premise to the creed.

### What survives restriction?

Forgetting the creed in 011 leaves 01 on John and Gregory. If we
demand corroboration afresh **within** that pair, we reject 01.
Such a test is unstable under restriction. It can disqualify part of
an admissible reading. Conversely, if the full policy requires John
specifically as corroboration, accepting all pairs passes the
restriction test but admits 01 on John and Gregory without any full
extension. Using the actual projections of this stricter policy
exposes the conflict on that pair alone.

Thus stability lets us pass from a full reading to a local permission.
In the reverse direction, given a target that passes all local tests,
each of its pairs must lift to some full reading. Actual projections
give both properties by construction, yet the three lifts in the
table still fail to give one reading.
What additional condition makes that last step sound?

**Pair reconstruction theorem.** On a finite nonempty collection
with one binary observation per excerpt, every target passing the
pair projections is attainable if and only if the attainable vectors
are closed under coordinatewise majority of three rows. A target passes
when each pair of its entries occurs together in some admissible row.
Pairs include repetitions, so a lone excerpt is tested too. Underlying
readings may differ even when every observed bit agrees.

**Proof.** Each majority bit occurs in at least two of the three rows.
Any two such groups share a row, so the majority passes every pair
test. Exact reconstruction must therefore admit it. In the table
the majority is precisely the missing 001.

Conversely, suppose majorities are attainable and the target passes.
For any list of excerpts we can match the list and one more excerpt
$i$. With the empty list the pair $i,i$ suffices. To add $j$ to the
list, take one row matching the old list and $i$, another matching
the old list and $j$, and a third matching $i,j$. Their majority
retains the old list and matches both new requirements. A list
covering the collection completes the proof.

For separately written pair tests stable under restriction, the
exact criterion is **majority closure plus lifts for the pairs of
each passing target**. Together these suffice by the theorem.
Conversely, if every passing target is attainable, its witness
supplies all the lifts. And since every projected pair passes by
stability, the majority of any three rows passes too. The qualification
about passing targets matters. If John and the creed must each agree
with Gregory, their own pair table can allow 01 with no effect.
No target containing that pair passes both comparisons with Gregory.

This explains why correlation alone need cause no loss. The two
constant rows of a uniform policy survive majority, as do all rows
of an unrestricted product. The policy allowing either parallel
fails because the supporting passage can change between comparisons.
Majority here tests a property of the editor’s choices. It gives no
historical weight to a reading by counting its advocates.

In [`Descent.Policy`](../../agda/Interpretations.agda), `necessary`
and `sufficient` prove the two directions. In `Restrictions`,
`conditions` uses stability to derive the two requirements, while
`assemble` needs only the requirements themselves for a finite
nonempty collection. `Procession` supplies `everyPair` and
`noJoint` for the three bits. The proof concerns binary reports.
It neither chooses a reading of the Greek nor identifies all four
verdicts with bits.

### Checking the additional witness

C begins with no documents, grants or readings. With the creed
alone we expect two OPEN answers. Adding exclusivity should change
only the second to OPPOSED by `solenotson`. The replay gives that
sequence.

```dialogue
C uses 381
C ? created(spirit)
C ? proceeds(spirit,word)
C + soleorigin(spirit,father)
C ? created(spirit)
C ? proceeds(spirit,word)
```

From the same start, deleting the questions about creation isolates
the change from OPEN to OPPOSED.

```dialogue
C uses 381
C ? proceeds(spirit,word)
C + soleorigin(spirit,father)
C ? proceeds(spirit,word)
```

The [executable check](../../tests/test_grounds_descent.py) also
compares reconstruction with majority closure for all 256 subsets
of the eight binary triples. Both tests accept the same 166 policies.

```sh
python3.12 -B -m unittest tests.test_grounds_descent
```

## What wording would distinguish all three readings for Vincent?

In Gregory a single denial separates two answers until the editor
supplies “alone”. In Vincent of Lérins the difficulty is to complete
an argument for one reading while keeping it distinct from its rivals. The
[Chalcedon study](../studies/05-chalcedon.md#ask-the-same-question-twice)
finds that a denial of division would complete the weak union reading
for `Vincent14`. Would that denial still suffice if we hesitated over
*non confundendo*? We want three different answers to “one nature”
whichever way we read those words.

Vincent uses the analogy of soul and flesh in *Commonitorium* XIV.
The [local excerpt](../../sources/catalog.json#L285-L301) credited to
[The Latin Library](https://thelatinlibrary.com/vicentius.html) reads
*uniendo se homini, non confundendo*. The catalog gloss gives “uniting
himself to humanity, without confusion”. All four trial mappings take
the first part to warrant `union`. They differ over two decisions
that we allow the editor to make independently.

* Does “without confusion” warrant the technical denial `!fusion`?
  The [error-correction study](error-correction.md#what-does-one-latin-clause-contribute)
  considers keeping the description while withholding that grant.
* Does *absque ulla sui conversione* warrant `!changed`? The
  [source note](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
  points out that *sui* limits the denial to the Word himself. The
  predicate has no place to record that restriction.

Keeping both grants gives the [registered mapping](../../sources/05-chalcedon/case.json#L28-L37).
Of the two decisions, only the first affects the initial answers to
“One nature”. In the order U (`united`), F (`fusion`) and N
(`count(natures,one)`), retaining `!fusion` gives OPEN, OPPOSED, OPEN.
Withholding it leaves all three OPEN. Neither sequence changes if
we vary `!changed`. OPEN describes only this fragment under the
current rules.

### What could an additional clause supply?

Chalcedon lets us consider a count and four qualifications separately.
The five candidates are exactly the grants linked to
[`chalcedon-natures`](../../sources/catalog.json#L156-L174) for `451`,
Definition, final confession, four adverbs
([Early Church Texts, Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).
The links identify the editions. For these excerpts we consulted
only the local catalog and studies.

| Label | Wording in the comparison | Hypothetical grant |
| --- | --- | --- |
| f | ἀσυγχύτως | `!fusion` |
| d | ἀδιαιρέτως | `!divided` |
| t | ἐν δύο φύσεσιν | `count(natures,two)` |
| c | ἀτρέπτως | `!changed` |
| s | ἀχωρίστως | `!separated` |

Each subset stands for additional evidence that **all four editors**
would accept on the stated terms. A grant already accepted by one
editor still costs one place in the set, though repeating it leaves
that editor’s answer unchanged. We close each mapping separately,
without importing the document `451` or pooling the editors’ grants.
The [single-target search](../completions/README.md) asks when a sign
follows. Here the verdicts must differ within every mapping, and
further evidence can erase a difference.

The [finite check](../../tests/test_foundations_target.py) covers all
32 subsets, including the empty set, across the four mappings.
Adjacent letters denote joint additions and commas separate
inclusion-minimal alternatives.

| Readings distinguished | Minimal additions | Successful subsets out of 32 |
| --- | --- | ---: |
| U–F | f | 16 |
| U–N | t, fd | 20 |
| F–N | f | 8 |
| All three | fd | 4 |

### Why are two grants necessary?

The first and third rows have the same smallest addition, f, yet
twice as many subsets distinguish U from F as distinguish F from N.
For U and F, everything turns on f. Without it, the editor who
retains only `union` leaves both readings OPEN whatever else we
offer. With it, F is OPPOSED while U is OPEN or SUPPORTED. All 16
subsets containing f therefore succeed on this comparison.

Of those 16 subsets, the eight that also include t fail on F and N.
Under the registered mapping F is already OPPOSED, so adding t
always brings N to the same verdict. Without t, N stays OPEN and
f is both necessary and sufficient to separate F from N across
the family.

For U and N alone, t suffices because U never receives a denial
here. Once we exclude t to keep F and N apart, however, N remains
OPEN and we can distinguish U from it only by supporting U. The
sole [rule for U](../../casaubon/corpus.py#L74-L75) requires `union`,
`!fusion` and `!divided`. An editor starting with `union` alone
therefore needs both f and d. Neither c nor s supplies either
missing premise.

All three differ **exactly when f and d are present and t is
absent**. The two optional qualifications account for the four
successes. The unique smallest set gives SUPPORTED, OPPOSED, OPEN
in every mapping.

For a historian the question is whether Vincent, in his own voice,
explicitly excludes both a blending of what is united and a division
of Christ in that same union. To establish the first exclusion we
need independent grounds for reading his words as a denial of fusion.
Repeating the disputed words may leave that very choice open. As for
division, a refusal of separation alone leaves the question unanswered
in this vocabulary. We assert no such additional passage here. A clear
count of two would itself be valuable evidence, even though it would
make two readings equally opposed.

### Can the distinction disappear in one move?

In this hypothetical [dialogue](../dialogues/README.md), T begins
without documents, grants or readings and uses explicit formulas for
the most cautious mapping. Even after T denies division, union in the
weak sense remains OPEN. Only when T also denies fusion do all three
verdicts differ. The comments record the answers observed in a fresh
`python3.12 -B dialogue.py` session.

```text
T + union
T - divided
T ? united                # OPEN
T - fusion
T ? united                # SUPPORTED
T ? fusion                # OPPOSED
T ? count(natures,one)    # OPEN
T + count(natures,two)
T ? fusion                # OPPOSED
T ? count(natures,one)    # OPPOSED
```

To see why that difference can disappear, we need only the questions
about F and N. Deleting moves 1–3 and 5 leaves T asking both questions
in a fresh session before and after granting the count.

```text
T - fusion
T ? fusion
T ? count(natures,one)
T + count(natures,two)
T ? fusion
T ? count(natures,one)
```

The denial of fusion persists. What changes is the verdict on N,
since the exact count of two excludes one. Both readings are now
OPPOSED.

A signed denial is one part of the evidence for that verdict. In
[Agda answer 40](../../agda/Sessions.agda#L571-L579) for `451`,
the denial of division and the constructive proof that its affirmation
cannot be derived are separate terms. Agda checks that emitted context.
The Vincent trials are Python computations, and the minimality argument
depends on the specified candidates.

At Constantinople II we lost a distinction by withholding a premise.
In Vincent we can lose one by adding evidence. Once we grant the
count of two, fusion and number are equally opposed. Before selecting
witnesses we therefore need to know both which distinctions we want
and which editorial decisions they must survive. Chalcedon can
replace Constantinople II for a reader who needs to distinguish
two readings of suffering. Its denial of
fusion, however, cannot settle whether Vincent’s own words warrant
the same inference.

```sh
python3.12 -B -m unittest tests.test_foundations_target
```

## Reproduction

```sh
python3 -B -m unittest tests.test_observations
(cd agda && agda --no-libraries Observations.agda)
```

The [implementation](../../casaubon/observations.py) adds one witness
at a time and keeps a shortest selection for each distinct union.
Any two selections with the same union yield the same distinctions
when extended by the same remaining witnesses. If the number of
states would exceed the bound, the calculation raises an error
without returning a partial result.

The observation test independently derives signed consequences in
simultaneous rounds. It enumerates subsets of the distinct nonempty
generators and checks all 400 meets. For the omission experiment it compares
every selection of size zero through three against the original
eleven comparisons, first under the baseline and then under each
of the 15 single omissions. These finite results concern this
collection alone.
