# Can the same witnesses distinguish readings when editors disagree?

[Research](README.md) · [Witness selection](witnesses.md) · [Executable check](../../tests/test_observations.py)

If the Word of God was crucified in the flesh, in what sense did
he suffer? On our reading of anathema 10 of the Second Council
of Constantinople (553), the Word, or Son, suffered in his humanity.
Whether he suffered in his divinity remains open in the selected
clauses. By giving different answers to the two readings of
“God suffered,” the council serves as a *witness* to the distinction.

Suppose we want to distinguish the readings of all seven disputed
phrases in Casaubon. For each pair of meanings of the same phrase,
we need at least one document that gives them different answers.
We can turn to a different document for the next comparison, but
we keep each document’s evidence separate. In the reference edition
just two of the 22 documents suffice. Both pairs that work depend
on an editor recording the Word’s crucifixion in the flesh as a
starting premise, or *grant*.

What if we have to choose our witnesses **before** the editor decides
which grants to keep? Allow the editor to withhold any one grant
from Constantinople II (`553`) or keep them all, leaving the other
documents unchanged. We now need **three witnesses**. To see why,
consider what another council can supply if we lose the argument
from crucifixion.

## The clause that changes the minimum

The [mapping of 553](../../sources/06-one-nature/case.json) records
two grants for anathema 10. One affirms that the Word is divine.
From the other, `crucified(word,human)`, Casaubon’s rule `cross`
infers suffering in the flesh. That reading is SUPPORTED. Suffering
in divinity is OPEN because neither the claim nor its denial follows
from the selected clauses under these rules.

Withhold just the crucifixion premise. The Word’s divinity still
stands, and anathemas 2–3 give us another possible route to his
suffering. Since the mapping identifies Mary’s child with the
Word, we could attribute the child’s suffering in the flesh to
the Word. But we would first need evidence that the child suffered.
The other grant from those anathemas concerns the Word’s birth.
With neither route to suffering available, both readings now
receive OPEN. Withdrawing a grant tests our dependence on a reading
while leaving the text untouched. Some omissions are much harder
to defend historically than others.

Could we replace `553` in either of the [original pairs](witnesses.md#why-two-become-five)?
One place must go to Constantinople III (`681`) or the Cairo agreement
of 2014 (`2014`). Only they distinguish the capacities for willing
that belong to Christ’s natures from the will of the person who acts.
Neither helps with suffering or distinguishes the two senses of
*hypostasis*, the divine essence shared by Father, Son and Spirit
and the persons who share it. With one place left, we need
a single document that distinguishes those senses **and** the two
readings of suffering. Only `553` appeared on both lists of witnesses.
Once it drops off the second list, no pair can work.

A reader who chose `553` and `681` can keep them and add Chalcedon
(`451`) for suffering. Why is it safe to rely on `553` for
*hypostasis* before we know which grant the editor will withhold?
Anathema 1 supplies two counts, one essence and three persons.
If we lose the count of persons, “one hypostasis” remains SUPPORTED
on the essence reading and becomes OPEN on the personal reading.
If we lose the count of essences instead, the three persons still
rule out one person while the number of essences is OPEN. Either
surviving count distinguishes the readings of “three hypostases”
as well.

Chalcedon and Constantinople III together separate the three senses
of *one nature* even if we lose a premise about union at `553`.
Chalcedon supports a union that keeps humanity and divinity
distinct without dividing Christ. It opposes both a fusion that
blends them and an exact count of one nature.
Constantinople III breaks that tie by ruling out one nature while
leaving fusion open in the reference mapping.

That leaves only the two questions about *hypostasis* to `553`.
Alexandria (`362`) supplies the same two counts, so we can even
replace `553` altogether. Of the 28 triples that work throughout,
seven retain `553` and the other 21 do without it.

If we can wait for the editor’s decision, a pair suffices in 15
of the 16 cases. Among the original mapping and the 15 single
omissions, only the loss of the crucifixion premise raises the
minimum to three. A historian who wishes to retain a pair thus
knows which premise needs defending.

## What does a collection let us observe?

Chalcedon can replace `553` for a reader who wants to **distinguish**
the two readings of suffering. Could we also cite it as positive
evidence of suffering in the flesh? Its selected clauses leave
that question open. They distinguish the readings by denying
suffering in divinity.

For each document we apply the rules to its grants until no further
affirmation or denial follows. This gives its *closure*. For each
reading we observe just two things in that closure. Affirmation
alone gives SUPPORTED, denial alone OPPOSED, both together BOTH
and neither OPEN. Two readings tie if their verdicts agree, even
when the arguments behind them differ.

We compare readings **within** a phrase. Each of the two phrasings
about nature gives three pairs. The two phrases about hypostasis,
the two about will and the one about suffering give one pair apiece.
Let $P$ be these eleven unordered pairs and $B_d$ the pairs that
document $d$ distinguishes. Since a difference at any one witness
suffices, the pairs distinguished by a selection $S$ are

$$
B(S) = \bigcup_{d\in S} B_d.
$$

With no witnesses all readings of a phrase tie. As we add witnesses,
the readings fall into groups according to their lists of verdicts.
These groups form a *partition*, with each reading in exactly one
group. A new answer can split a group. It can never undo a difference
already on record, because we keep each document’s answers separate
and never pool the grants.

Combining two selections therefore keeps every distinction made by
either and adds no others. Can we also find witnesses for **just**
the distinctions they share? A document that makes one of those
distinctions may bring others with it.

Order the sets of distinctions we can realize by inclusion. They
form a finite *lattice*. Any two sets $X,Y$ have a least upper bound
(their *join*) and a greatest lower bound (their *meet*). The join
is their union. To find the meet, take every document whose
distinctions lie entirely in the intersection and combine them.

$$
X\wedge Y = \bigcup_{d\, :\, B_d\subseteq X\cap Y} B_d.
$$

Any selection that stays within both sets must draw from these
documents. Taking them all therefore gives the largest attainable
part of the intersection, even when the intersection itself is
unattainable.

The [proof checked by Agda](../../agda/Observations.agda) works for
arbitrary documents and comparisons. In `Family`, a document fits a
profile if every pair it distinguishes belongs to that profile.
Together `restrict` and `extend` say that a selection stays within
a profile exactly when every selected document fits it. The proofs
`greatest` and `least` give the bounds for meet and join respectively.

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

Now add $Y$ to $Z$ before comparing it with $X$. Ephesus supplies
suffering, the one distinction in $X$ missing from $Z$. We can
therefore recover all of $X$. If we take the two meets first,
we recover only the suffering distinction from $Y$ and nothing
from $Z$. In symbols, $Y\subsetneq X\subseteq Y\cup Z$, so
$X\wedge(Y\vee Z)=X$, whereas $(X\wedge Y)\vee(X\wedge Z)=Y$.
This failure of distributivity depends on which distinctions travel
together. We can change that by keeping the same documents and
recording less of each answer.

### Does keeping less evidence simplify the lattice?

| Observation at each document | Realizable sets of distinctions | Pairs distinguished by all documents taken together |
| --- | ---: | ---: |
| Both evidence coordinates | 20 | 11 |
| Affirmative evidence only | 30 | 9 |
| Negative evidence only | 44 | 11 |

Denials alone distinguish all eleven pairs across the collection,
just as full verdicts do. How can we then realize 44 sets of
distinctions where we had only 20? A **fixed** selection can only
lose distinctions when we discard one sign. But two selections
that once distinguished exactly the same pairs can lose different
ones.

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

Even with both signs, nine documents make no distinctions on these
questions. Consider one of them, `Augustine5`. None of our seven
phrases asks about the Spirit’s origin. Once we ask about it, we
can see how much turns on the editor’s choice of excerpt.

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

The last two questions tie at OPEN on the count alone. Only the
question about creation remains open when we restore the context.

A claim is *robust* if every mapping supplies affirmative evidence
and *possible* if any does. It is *underdetermined* if it remains
OPEN throughout. To call it *contested* we need support from one
mapping and opposition from a **different** one. Even a robust
claim can be contested, since BOTH contributes to each sign.
Casaubon records which mappings supply each sign alongside the
verdicts. The reader decides which mappings to admit.

## Does a rebuttal explain the plural?

Two editors can keep the same words and disagree about what they
explain. In the [local paraphrase of *Genesis Rabbah* 8.9](../history/divine-plurals.md#what-did-the-visitors-hear),
visitors hear several gods in “let us make” (Genesis 1:26).
Rabbi Samlai counters their inference by pointing to the singular
verb and possessive in 1:27. Yet “he created” would follow
“I will make” just as naturally.

After the visitors leave, Samlai tells his students how the formation
of Adam and Eve differs from later births, in which the divine presence
takes part alongside a man and a woman. The students’ precise question
is uncertain. If they want to know why God used the plural, the three
participants explain it **only if the proposal in 1:26 looks ahead
to descendants**. If God meant the first pair alone, Samlai has
placed the three participants in the very births the proposal
excludes. An explicit application of the verse to descendants would
favour the anticipatory reading.

The [trial rules](../../casaubon/plurals.py) credit a citation of the
singular verb with rebuttal and require both parts of the contrast for
the explanation by generation. We apply them separately to each reply.
A zero means that the material fails to supply that answer under the
chosen test. It says nothing about denial or the audience’s satisfaction.

| Scope of the proposal | Rebuttal (visitors, students) | Explanation (visitors, students) |
| --- | --- | --- |
| First pair alone | (1, 0) | (0, 0) |
| Includes descendants | (1, 0) | (0, 1) |

Could we recover the explanation scores from a record of rebuttals?
Within either row the rebuttal score identifies the reply. If the
proposal concerns the first pair alone, the explanation score is
always zero. If it includes descendants, we reverse the rebuttal
score. Neither reply does both jobs on either reading.

Suppose we know **who received the rebuttal** but lack the editor’s
reading. The same zero for the students must now yield zero for
explanation on one reading and one on the other. No single procedure
can recover both answers from that record.

This gives a general test. Let $R(x)$ be the record we see for
case $x$ and $E(x)$ the answer we want. One procedure $h$ can
recover the answer from the record alone ($E=h\circ R$) exactly when

$$
R(x)=R(y) \quad\Longrightarrow\quad E(x)=E(y).
$$

Equal records must give equal answers. Conversely, if the condition
holds, any case $x$ giving the record $r=R(x)$ supplies the same
answer $E(x)$. This fixes $h$ uniquely on the records that occur
(the image of $R$) and requires nothing elsewhere. Editors who can
each recover the answers separately can share a procedure exactly
when they agree wherever their records overlap.

[`OnImage.criterion`](../../agda/Observations.agda) specializes the
[reception theorem](../../agda/Manifestation.agda) to one record per
case with no editorial label disclosed. `TwoAudiences.obstruction`
uses the two rows as cases. The proof would still work if we
mistakenly credited the students alone with the rebuttal in both
rows. The [check on the attribution of the replies](../../tests/test_warrant_explanation.py)
therefore derives the scores for each reply and compares both columns
in visitor–student order with the Agda definitions. Agda verifies the
two resulting equalities, `first-pair` and `descendants`.

Imagine that the visitors also heard the account of generation.
On the anticipatory reading both versions of the reply rebut the
objection, but only the extended reply explains the wording.
Attributing that combined answer to Samlai would misrepresent
the reported exchange.

In the independent account in *Sanhedrin* 38b the appeal to 1:27 also
meets the objection. Consultation with the heavenly household explains
plural speech on the occasion itself, whether or not the proposal looks
ahead. Both readings therefore give the second row’s scores for the
objection and the subsequent question. These are two turns without
an attested change of audience. Neither consultation nor the comparison
assigns the advisers a share in making humanity. For both discussions
we rely on the linked local paraphrases. The editions were not consulted.

## A limit on the equivalence relation

Whether Samlai’s replies **tie** on explanation depends on how
we read the proposal. With three readings of a phrase, an editor’s
choice can move a tie from one pair to another.

Consider *one nature* at Constantinople II. Keep anathema 10 intact
and vary just one premise from anathemas 7–8. The exclamation mark
in `!fusion` records a denial that does two jobs. It rules out
fusion (F) and helps establish union without fusion or division (U).
The council’s count of two natures independently rules out an
exact count of one (N).

With the denial, F and N tie at OPPOSED while U is SUPPORTED.
Withhold it and U loses its support just as F loses its opposition.
U and F now tie at OPEN, while N remains OPPOSED.

Grouping readings that “can tie under some mapping” would put F
with N and U with F. All three would then belong together, although
U and N differ on **both** mappings. This is where transitivity
fails. Each mapping gives a partition, but the two ties depend on
incompatible decisions about the same premise.

### When do local ties combine?

When we chose witnesses in advance, only the grants at Constantinople
II were in doubt. Suppose the editor can vary the grants at several
witnesses. To defeat our choice of witnesses for **one pair of
claims**, the editor must make the claims tie at every selected
witness under a single permitted reading of the collection. The
verdicts can differ from one witness to the next. Can the editor
make the decisions that produce those ties independently?

Consider the claims that there is one principle of the Holy Spirit
and that Father and Son together are the Spirit’s origin. Augustine
gives us the count on either reading. To get a tie we must take
the names from the surrounding argument and grant joint origin,
so that both claims are SUPPORTED.

The Latin creed known as the Quicumque names Father and Son but
gives no count of principles. Here the tie requires the opposite
decision. We can read the creed as saying that the Spirit proceeds
from each while leaving their joint mode of origin undecided. Both
claims are then OPEN. Reading the two names collectively would
support joint origin while still leaving the count OPEN.

If the choices are **independent**, every combination is allowed.
We can take the contextual reading in Augustine and the narrower
reading in the creed. The proof in
[`Independent.combine`](../../agda/Observations.agda) assembles
local ties this way for any fixed pair of claims.

Suppose instead that the editor must grant joint origin in both
passages or in neither. Grant it twice and the creed distinguishes
the claims. Withhold it twice and Augustine does. **The two witnesses
together guarantee a distinction even though neither can guarantee
it alone.** Agda checks this pattern of **correlated** choices in
`Correlated`. Whether a common standard really calls for identical
decisions depends on which words each editor has included.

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
We consulted the local quotation, gloss, and mappings only. Neither
linked edition was checked.

Why keep track of **which** witness affirms the mind? In the
[triangle of shared conclusions](agreement-topology.md#when-one-triangle-replaces-another),
Cyril and Chalcedon agree on the child’s human birth. Cyril and
[Constantinople II, `553`](../../sources/06-one-nature/case.json)
agree on the Word’s human suffering. Cyril identifies the suffering
child with the Word, while the council gives us the crucifixion
in Anathema 10.
Chalcedon’s agreement with `553` (Anathemas 4–5) on the human mind
closes the triangle. Its centre stays empty because none of these
claims is common to all three witnesses.
Pooling the premises would hide who supplies each side.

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

Both uniform readings destroy the loop. Under 00 Chalcedon loses
its side with `553`. Under 11 all three affirm the mind, filling
the triangle. With the other answers fixed, only 01 closes the
circuit while leaving it unfilled. Even the wider collection
cannot fill it under 01. Of the 22 witnesses only `431` and `451`
affirm the child’s birth, their sole shared affirmation on these
questions. No triangle through another witness can cover that side.

But did both editors include the description of the soul? Consider
just the [four adverbs of the final confession](../../sources/catalog.json#L156-L174).
As the [counterpositions study](../studies/11-counterpositions.md#index-by-signed-objection)
observes, this shorter excerpt of `451` still excludes fusion but
leaves the mind OPEN. A reader can affirm the mind on the wider
confession without changing her understanding of a rational soul.

Now keep the wider confession at Chalcedon and suppose Cyril’s
excerpt stops before the description of the soul. A reader who
always grants the mind on that wording recovers the original loop,
since the standard has no occasion to apply at `431`. To infer
that the editors disagreed about the wording we would need evidence
that both included it and one declined its force. Still less can
we infer from an omission that Cyril himself rejected the inference.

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

With independent choices we can preserve both verdicts on the human
mind, OPEN for Cyril and SUPPORTED for Chalcedon. This is the same
step as in [`Independent.combine`](../../agda/Observations.agda).
If the editor must grant the mind in both passages or in neither,
we can still preserve **either** verdict on its own. How can we tell
when a choice that works for one passage extends to the whole collection?

In the [procession example](theory.md#an-obstruction-that-every-pair-misses)
we keep just one count from each passage. The Quicumque names two
contributors, Father and Son, while Augustine’s *unum principium*
gives us one principle. These claims can stand together if two
contributors can constitute one principle. Suppose instead that
an editor equates the counts, allowing one or two of each in the
same respect. The editor’s table now has two rows, one of each
or two of each.

Picture three tables in a line, with Augustine at one end, the
creed at the other and the editor’s table between them. To match
Augustine’s count the editor can choose the row with one contributor.
The row with two principles fits the creed’s two contributors.
The passages themselves constrain different counts,
so they too are compatible. Every pair of tables admits a match.

The difficulty is that we used a different row of the middle
table each time. Augustine rules out the row with two principles
and the creed rules out the row with one contributor. Once we
strike out both rows, even the count we started with at each end
has lost its last possible match. If the line branches into a
tree, when can we trust that every row left after such deletions
belongs to a complete reading?

### A criterion for every row

We build the tables in two steps. First we keep the mappings that
give the desired observation at each passage, such as a tie between
two verdicts. Then we add tables for the editor’s conditions on
which choices may coexist. We compare choices across tables while
keeping the evidence for each verdict in its own passage.

Think of a tree as a network with exactly one path between any
two points. Each point, or vertex $i$, of our finite nonempty
tree carries a finite table $R_i$. Its columns name the variables
in its scope $X_i$. A row assigns a value to each of these variables
and no others. A variable keeps its meaning and range of values
wherever it recurs.

In our line of three tables, the number of principles occurs at
Augustine’s end and in the middle, and the number of contributors
occurs in the middle and at the creed’s end. In a larger tree we
likewise require every table on the path between two occurrences
of a variable to mention it too. Otherwise a count could change
along the way without any two neighbouring tables disagreeing.

A complete assignment gives a value to every variable in the tree.
To check it against a table, read just the columns of that table.
The assignments that give an allowed row at every vertex form the
*natural join* $J$.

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
we would see there if we listed every assignment in the join and
kept only the columns at that vertex. More generally, any agreeing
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

A single surviving row anywhere therefore guarantees a complete
assignment. What if we want **every original row** to extend?
On each edge the two original tables must show exactly the same
rows when reduced to their shared columns. These are their
*projections* onto the overlap. The condition is necessary because
an extension of each row supplies a match across the edge. It also
suffices since no deletion occurs and the theorem applies to every
row. Existence still requires a row somewhere to start with.
Disjoint scopes with nonempty tables recover the finite independent
case.

Checking the shared columns one at a time would miss a conflict.
Two tables on the same columns $ab$, one allowing $\{00,11\}$ and
the other $\{01,10\}$, offer both bits in each column yet share
no row.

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

In the Latin example we asked whether two contributors could count
as one principle. Now we hold the evidence for the count fixed.
When does the claim that there is one principle of the Spirit receive
the same verdict as the claim that Father and Son together are the
Spirit’s origin?

To recover a tie at each passage, we need to know whether the editor
can grant **joint origin** in one and withhold it in the other.
We record each decision as 1 for granting and 0 for withholding. The
[catalog excerpts](../../sources/catalog.json#L221-L253) and
[case notes](../../sources/13-procession/README.md) show why an
editor might decide differently in the two passages. The linked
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

Only $a=1$ gives Augustine two SUPPORTED answers, and only $q=0$
gives the creed two OPEN answers. Each end table therefore contains
just the registered reading. The middle table records
[which combinations the editor permits](theory.md#when-a-convention-must-travel-between-texts).
Each variable occurs in the middle and at its own end, so the
projection theorem applies.

Suppose the editor must grant joint origin in both passages or
withhold it in both. This binds a decision about supplying names
from context to a decision about how to read two explicit names.
The middle table on $aq$ then allows only 00 and 11. The row
11 fits Augustine but fails at the creed, while 00 fits the creed
but fails at Augustine. The first round empties the middle table
and the second empties the ends, leaving `{} — {} — {}`. Admitting
10 gives `{1} — {10} — {0}`. Whatever else the editor allows, 10
is necessary and sufficient for simultaneous ties and is the only
row that extends.

In the earlier dispute over counts, the indispensable row allowed
one principle with two contributors. Neither the equation of counts
nor the uniform reading of joint origin belongs to the registered
rules. We attribute neither convention to the authors.

Even **without** requiring ties, uniformity affects whom we can
cite for the Son’s participation. If we keep the creed’s distributive
reading, a uniform policy obliges us to withhold joint origin in
Augustine too. His numeral alone cannot supply the premise for
`jointson`. Allowing 10 restores that premise, while the creed
supplies the Son’s participation directly either way.

In this hypothetical exchange A starts without documents, grants
or readings. We expect OPEN on procession from the Son until A
grants joint origin, when [`jointson`](../../casaubon/corpus.py#L80)
should give SUPPORTED. The replay gives both in order.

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

Why require a common reading across two passages at all? Gregory
of Nazianzus gives us a reason that the
[Latin comparison](#which-choice-would-change-the-latin-comparison)
lacked. He quotes John on the Spirit’s procession from the Father
and argues from the quotation that the Spirit is no creature.

Does the same clause exclude procession from the Son? An editor
might hesitate to supply “alone” in John yet hear it in Gregory’s
return to the Father as the source. The
[case 13 study](../studies/13-procession.md#what-does-gregory-take-from-john-1526)
isolates the effect of adding “alone”. To see whether the two
denials would then stand together, we also need to decide **where
we accept Gregory’s inference**.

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

Keep two questions fixed, both outside the seven phrases. Is the
Spirit created (`created(spirit)`)? Does the Spirit proceed from
the Son (`proceeds(spirit,word)`)? A tie means only that the answers
carry the same signs of evidence.

The Gospel mapping consists solely of `proceeds(spirit,father)`.
We use it again for the relation Gregory cites, adding his conclusion
`!created(spirit)` for the argument in §8. We close the two passages
separately. Gregory appears here as a reader of John in a trial
mapping, with no separate registered document for this passage.

Reading 0 leaves the relation unqualified. Reading 1 adds
`soleorigin(spirit,father)`, from which
[`solenotson`](../../casaubon/corpus.py#L86-L87) derives a denial of
the Son’s participation. Each cell gives creation first, then
procession from the Son.

| Scope | 0 · From the Father | 1 · From the Father alone |
| --- | --- | --- |
| John 15:26, relative clause | OPEN, OPEN | OPEN, OPPOSED |
| Oration 31 §8, citation and inference | OPPOSED, OPEN | OPPOSED, OPPOSED |

Read down either column and one passage always distinguishes the
questions. To get both ties we must switch columns, taking 0 in
John for two OPEN answers and adding “alone” in Gregory (1) for
two denials. If the citation must keep the force it has in John on
the registered reading, procession from the Son stays OPEN even
in Gregory.
His denial of creaturehood survives intact.

This is an instance of [`Correlated`](../../agda/Observations.agda).
With separate variables $j,g$ the three requirements $j=0$, $j=g$,
$g=1$ are minimally incompatible. Dropping each in turn admits 11,
01 and 00 respectively. With equality fixed, the two passages alone
form a minimal obstruction. Admitting just 01 repairs the policy,
at the cost of allowing the surrounding argument to strengthen the
quotation. Nothing in this test attributes that strengthening to Gregory.

### How far does the argument extend?

The Latin and Greek comparisons differ in which sign carries the
argument. In Augustine and the creed the count is fixed at each
passage and choice 1 alone supplies **affirmation** of joint origin.
In John and Gregory the evidence against creaturehood stays fixed
and choice 1 alone supplies **denial** of the Son’s participation.
A record of affirmations alone would preserve the Latin obstruction
and erase the one in Gregory.

In any nonempty finite collection, write 1 when the relevant sign
is present and 0 when it is absent. Suppose the first question
has a fixed value $d_i$ at passage $i$, while the second takes
the editor’s common choice $b$ in $\{0,1\}$. The other sign must
agree between questions at every passage under either choice.

Then the verdicts differ exactly where $d_i \ne b$. Choice 0
separates the questions at all the ones, choice 1 at all the zeros.
The size of the smaller group is therefore the
[minimum distance](error-correction.md) between the lists of verdicts,
the fewest places where they must differ. Every minimal obstruction
consists of one passage from each group. Such a pair defeats both
choices, while a single group admits its own value throughout.

Where we stop quoting Gregory determines which group he belongs
to. Stop before his inference and we have two copies of the relation
alone, so 00 works. At the other extreme, an editor might infer
denial of creaturehood wherever procession from the Father occurs.
Both passages would then yield the denial, so 11 works.

Licensing that inference only in Gregory reproduces the table
exactly. Even his full closure cannot tell us whether the editor
recorded his conclusion or accepted a rule of inference. Applying
the rule to John reveals the difference. The rule is hypothetical
throughout.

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

Suppose an editor will add “alone” in Gregory only if another
passage bears the same exclusive reading. Requiring John himself
to corroborate Gregory costs us one of the two ties. What if
**either** John **or** a parallel confession will do?

The [tree argument](#a-criterion-for-every-row) began with local
tables and asked which choices could coexist. Now we start with
one table of permitted readings of the whole collection. For any
two passages we can keep just their columns. Can we reconstruct
the original permissions from these shorter tables, the *pair
projections*?

In the [reconstruction of ordered sources](../laws/Origins.md#does-pairwise-agreement-supply-the-shape)
one report fixes the common shape once the shapes agree in pairs.
Here we have to watch which passage supplies the corroboration.
It can change from one comparison to the next.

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

Keep the two questions and the boundary of Gregory’s argument
fixed. In the order John, creed, Gregory, write 1 for adding
“alone” and 0 for leaving it out. Closing the full `381` fragment
separately gives the same answers as John under both readings.
Both need 0 for two OPEN answers. Gregory needs 1 because only
a second denial can match his denial of creaturehood.

The only reading that gives all three ties is therefore **001**,
the very one the corroboration condition excludes. This hypothetical
condition permits every other row and assumes neither literary
dependence nor agreement between authors. Yet for any two passages
we can exhibit a complete permitted reading that gives both ties.

| Passages required to tie | Complete reading | Where the answers differ |
| --- | --- | --- |
| John and creed | 000 | Gregory |
| John and Gregory | 011 | Creed |
| Creed and Gregory | 101 | John |

The last two rows both give Gregory two denials. In each, the
passage **outside** the comparison supplies the corroboration.
Leave John and the creed unqualified together, as in the first
row, and Gregory must revert to 0. His denial of creaturehood
stands while procession from the Son remains OPEN.

An editor who finds §8 sufficient on its own can admit 001.
All three ties return **without changing any pair projection**.
Every pair of entries in the new row was already available in
one of the three rows above.

Changing the scale of the evidence has a different effect. Adding
`382` to the creed’s context makes 011 work under the original
condition, since now the middle passage too can give two denials.
This control pools the two council fragments only. It gives no reason
to assign the letter’s premise to the creed.

### What survives restriction?

Forgetting the creed in 011 leaves 01 on John and Gregory. A reader
who demands fresh corroboration **within** that pair rejects 01
even though the full reading was allowed. A test is *stable under
restriction* if it never disqualifies part of a permitted reading
this way.

The reverse problem is to *lift* a pair to a full reading. Suppose
John specifically must corroborate Gregory. A local test accepting
all pairs is stable but admits 01 on John and Gregory, which now
has no full extension. The actual projections of this stricter
policy expose the conflict on that pair alone.

Actual projections always give us stability and a lift for each
pair. Yet in the table the three lifts fail to give one reading.
We need a way to tell when evidence from different rows can be
combined. Look at the choice that occurs at least twice in each
column.

**Pair reconstruction theorem.** Suppose a finite nonempty collection
gives one binary observation per excerpt. Write the observations
from one admissible reading in a row. Different readings can give
the same row. A proposed row (the target) passes if each pair of
its entries occurs together in some attainable row. Pairs include
repetitions so a lone excerpt is tested too.

Every passing target is attainable if and only if the attainable
rows are closed under *coordinatewise majority*. That is, take any
three rows and choose the majority bit in each column. The resulting
row must itself be attainable.

**Proof.** Each majority bit occurs in at least two of the three rows.
Any two such groups share a row, so the majority passes every pair
test. Exact reconstruction must therefore admit it. In the table
the majority is precisely the missing 001.

Conversely, suppose majorities are attainable and the target passes.
We show by induction that we can match the target on any list of
excerpts plus any one further excerpt $i$. For the empty list the
pair $i,i$ suffices. To add $j$ to the list, take one row matching
the old list and $i$, another matching the old list and $j$, and
a third matching $i,j$. The first two rows secure the old list.
The third gives each new entry its second vote. Their majority
therefore matches the enlarged list and $i$. A list covering the
collection completes the proof.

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

At Constantinople II we chose witnesses before learning which
premise an editor might withhold. Now keep **one witness** and
choose in advance what additional evidence would distinguish all
three readings of “one nature”. Vincent of Lérins makes the choice
difficult. The [Chalcedon study](../studies/05-chalcedon.md#ask-the-same-question-twice)
finds that a denial of division would complete the weak union
reading for `Vincent14`. Would that still suffice if we hesitated
over *non confundendo*?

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

Choose one set of additions that **all four editors** would accept.
A grant costs one place even if some editors already accept it.
For them repetition leaves the verdict unchanged. We close each
mapping separately without importing `451` or pooling the editors’
grants.

The [single-target search](../completions/README.md) asks when a
sign follows. Here the verdicts must differ within every mapping,
and further evidence can erase a difference. The
[finite check](../../tests/test_foundations_target.py) covers all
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

At Constantinople II we lost a distinction by withholding a premise.
Here we lose one by adding evidence. The denial of fusion persists,
but the count of two now excludes one, so both readings are OPPOSED.

A signed denial is one part of the evidence for that verdict. In
[Agda answer 40](../../agda/Sessions.agda#L571-L579) for `451`,
the denial of division and the constructive proof that its affirmation
cannot be derived are separate terms. Agda checks that emitted context.
The Vincent trials are Python computations, and the minimality argument
depends on the specified candidates.

Chalcedon could stand in for Constantinople II on suffering because
we asked only for a difference between answers. With Vincent we
want to know what one author’s words can sustain across rival
readings. Chalcedon helps us specify the evidence to look for,
but its denial of fusion cannot settle the force of Vincent’s
*non confundendo*.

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
