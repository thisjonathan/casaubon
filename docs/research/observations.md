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
we first ask what another council can supply if we lose the argument
from crucifixion. We can then ask how much of each council’s answer
we need to keep and what happens when an editor insists on reading
different passages by the same standard.

## The clause that changes the minimum

Both pairs of documents that distinguish the readings of all seven
phrases include Constantinople II (`553`). What does this council
supply that we cannot afford to lose? The
[mapping of 553](../../sources/06-one-nature/case.json) records two
premises, or grants, for anathema 10. One affirms that the Word
is divine.
From the other, `crucified(word,human)`, Casaubon’s rule `cross`
infers suffering in the flesh. That reading is SUPPORTED. Suffering
in divinity is OPEN because neither the claim nor its denial follows
from the selected clauses under these rules.

Suppose we withhold just the crucifixion premise. The Word’s
divinity still stands, and anathemas 2–3 suggest another route to his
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
*hypostasis*. Does the speaker count the divine essence shared by
Father, Son, and Spirit or the persons who share it? With one place
left, we need a single document that distinguishes those senses
**and** the two readings of suffering. Only `553` did both. Once
it ceases to distinguish the readings of suffering, no pair can work.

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

The same three readings are at issue in *one nature* and *one
incarnate nature*. Chalcedon and Constantinople III together separate
them even if we lose a premise about union at `553`.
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

Chalcedon can replace Constantinople II (`553`) if we want to
**distinguish** suffering in the flesh from suffering in divinity.
Could we also cite Chalcedon as positive evidence of suffering in
the flesh? Its selected clauses leave that question open. They
distinguish the readings by denying suffering in divinity.

For each document we apply the rules to its premises until no further
affirmation or denial follows. This gives its *closure*. For each
reading we observe just two things in that closure. Affirmation
alone gives SUPPORTED, denial alone OPPOSED, both together BOTH,
and neither OPEN. Two readings tie if their verdicts agree, even
when the arguments behind them differ.

We compare readings **within** a phrase. Both *one nature* and
*one incarnate nature* admit three readings, so each gives us
three pairs. The two phrases about hypostasis, the two about
will, and the one about suffering give one pair apiece.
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

Can we isolate the distinctions two selections have in common?
We compare Chalcedon ($X=B(451)$), Ephesus ($Y=B(431)$), and
Vincent of Lérins together with Constantinople III
($Z=B(\{\mathrm{Vincent14},681\})$). We use a single document key
for a selection of one. For both *one nature* and *one incarnate
nature*, U stands for union without fusion or division, F for
fusion, and N for an exact count of one.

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
together.

### Does keeping less evidence simplify the lattice?

Each selection of documents distinguishes a set of pairs of readings.
Those sets, ordered by inclusion, form the lattice. We count how
many different sets we can obtain from the 22 documents when we
record both affirmations and denials, then repeat the count with
just one sign of evidence at a time.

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
distinguish essence from person in both *one hypostasis* and
*three hypostases*. Alexandria affirms one essence and three persons,
so both distinctions survive on affirmations alone. Our excerpt
from Tertullian affirms one essence and so rules out three essences.
Once we omit that denial, the record is silent about three essences
and three persons alike. Only the readings of “one hypostasis”
remain distinct for Tertullian.

Across the collection only nine pairs
remain distinguishable. The 30 sets realizable with affirmations
alone are closed under intersection as well as union, so this
lattice is distributive.

Even with both signs, nine documents make no distinctions on these
questions. Augustine’s account of the Spirit’s origin (`Augustine5`)
is one of them. None of the seven phrases asks about that origin.
Once we do, the editor’s choice of excerpt matters.

## A family of mappings for Augustine

In *De Trinitate* V.14.15, Augustine’s *unum principium* gives us
one principle, a single source of the Holy Spirit. Does that tell
us that the Spirit proceeds from the Son, that is, that the Son
participates in the Spirit’s origin? The [case 13 study](../studies/13-procession.md#augustine5--augustine-de-trinitate)
distinguishes what the numeral supplies from what we learn by
identifying the participants in context.

Each *mapping* records the premises an editor takes the passage
to warrant. An editor who confines the evidence to the count can
rule out two principles while leaving the participants unnamed.
An editor who also accepts the identification in the [source notes](../../sources/13-procession/README.md)
takes Father and Son together as the origin. Only then can the rule
`jointson` infer the Son’s participation. The comparison below uses
the count alone in the first trial and the full set of premises
recorded for Augustine in the second. In the formula, `word`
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
visitors ask Rabbi Samlai whether “let us make” (Genesis 1:26)
implies several gods. Samlai points to the singular verb and
possessive in 1:27. We take that reply to answer the objection.
It still leaves us wondering why God spoke in the plural, since
“he created” would follow “I will make” just as naturally.

After the visitors leave, Samlai’s students ask what he would
tell them. He distinguishes the formation of Adam and Eve from
later births, in which the divine presence takes part alongside
a man and a woman. The students’ precise question is uncertain.
If they want to know why God used the plural, the three participants
explain it **only if the proposal in 1:26 looks ahead
to descendants**. If God meant the first pair alone, Samlai has
placed the three participants in the very births the proposal
excludes. An explicit application of the verse to descendants would
favour the anticipatory reading.

The [trial rules](../../casaubon/plurals.py) credit a citation of the
singular verb with rebuttal and require both parts of the contrast for
the explanation by generation on the anticipatory reading. We score
each reply separately, giving it a 1 for each task it performs.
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

We can treat each row as a case, with the pair of rebuttal scores
as our record and the pair of explanation scores as the answer we
want. In general, let $R(x)$ be the record for case $x$ and $E(x)$
the answer. One procedure $h$ can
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

Whether Rabbi Samlai’s two replies in *Genesis Rabbah* 8.9 tie
as explanations of the plural depends on whom we take Genesis
1:26 to include. A similar difficulty arises when we group readings
of a phrase by the verdicts a document gives them. With the premises
fixed, readings **tie** if their verdicts agree. Can we still form
such groups if we count a tie whenever *some* choice of premises
gives the same verdict?

The three readings of *one nature* at Constantinople II let us see
how a tie can move from one pair to another. We keep anathema 10
intact and vary just one premise from anathemas 7–8. The exclamation
mark in `!fusion` records a denial that does two jobs. It rules out
fusion (F) and, with the affirmation of union and denial of division
in anathemas 4–5, establishes union without fusion or division (U).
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

Suppose that at each of several passages an editor can give **one
pair of claims** the same verdict. Can we choose readings that
produce all these ties at once? The verdicts can differ from one
witness to the next. A collection distinguishes the claims under
every permitted reading only if no such combination is allowed.

Consider the claims that there is one principle of the Holy Spirit
and that Father and Son together are the Spirit’s origin. In
*De Trinitate* V.14.15, Augustine’s *unum principium* gives us the
count even if we leave the participants unnamed. To get a tie we
must take the names from the surrounding argument and grant joint
origin, so that both claims are SUPPORTED.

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
Cyril and Chalcedon agree on the child’s human birth. Each shares
a different conclusion with
[Constantinople II, `553`](../../sources/06-one-nature/case.json).
Cyril identifies the suffering child with the Word, while the
council gives us the crucifixion in Anathema 10. Both thus affirm
the Word’s human suffering. Chalcedon and the council (Anathemas
4–5) affirm the human mind. These agreements form a loop with an
empty centre because none of the three claims is common to all
three witnesses. Pooling the premises would hide who supplies
each side.

Suppose both descriptions of the soul are in scope. Write 1 for
granting the mind on that evidence and 0 for withholding it, keeping
every other grant fixed. No rule concludes either sign of `mind(word)`,
so 0 leaves the question OPEN in these fragments and 1 gives SUPPORTED.
In the order `431`, `451`, the independent choice **01** alone preserves
both registered answers. Reversing them to 10 preserves the number
of affirmations but loses Chalcedon’s agreement with `553`.

Requiring the same decision at both passages is the editor’s step.
It gives an instance of correlated choices (`Correlated`) and of the
[three-constraint test](theory.md#an-obstruction-that-every-pair-misses).
Preserve Cyril’s answer, preserve Chalcedon’s answer, and equate the
two choices. All three requirements together are impossible. Dropping
each in turn admits 11, 00, and 01 respectively, proving minimality.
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

In this trial R starts with no documents, grants, or readings.
The command `uses` selects a document, `?` asks a question, and
`+` reports the current verdict before adding a premise. Between
`push` and `pop`, R grants the mind for Cyril alone. Discharging
that supposition before changing documents keeps the answers
independent.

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

The addition therefore repeats OPEN before the next question
returns SUPPORTED.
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

If we decide independently whether a rational soul warrants a
human mind, we can preserve both verdicts on Christ’s mind, OPEN
for Cyril’s Second Letter and SUPPORTED for Chalcedon. This is the same
step as in [`Independent.combine`](../../agda/Observations.agda).
If the editor must grant the mind in both passages or in neither,
we can still preserve **either** verdict on its own. How can we tell
when a choice that works for one passage extends to the whole collection?

In the [procession example](theory.md#an-obstruction-that-every-pair-misses)
we keep just one count from each passage about the Holy Spirit’s
origin. The Latin creed known as the Quicumque names two
contributors, Father and Son, while Augustine’s *unum principium*
gives us one principle. These claims can stand together if two
contributors can constitute one principle. Suppose instead that
an editor equates the counts, allowing one or two of each in the
same respect. The editor’s table now has two rows, one of each
or two of each.

Each passage supplies a table with a single row recording its
count. The three tables form a line, with Augustine at one end,
the creed at the other, and the editor’s table between them. To match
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

We want to know which choices at a single passage can form part
of a reading of the whole collection. For each passage we make a
table of the choices that give us the observation we want, such as
a tie between two verdicts. Other tables record which combinations
the editor permits. We compare choices across tables while keeping
the evidence for each verdict in its own passage.

Think of a tree as a network with exactly one path between any
two points. Each point, or vertex $i$, of our finite nonempty
tree carries a finite table $R_i$. Its columns name the variables
in its scope $X_i$. A row assigns a value to each of these variables
and no others. A variable keeps its meaning and range of values
wherever it recurs.

For example, Augustine counts principles of the Spirit’s procession
and the creed called the Quicumque names contributors. If we put
the editor’s table of permitted pairs of counts between the two
passages, each count occurs in two neighbouring tables. In a larger
tree we likewise require every table on the path between two
occurrences of a variable to mention it too. Otherwise a count
could change along the way without any two neighbours disagreeing.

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
Once no more rows disappear, we write $S_i$ for the rows left at
vertex $i$. To compare them with the complete assignments, we write
$\pi_{X_i}(J)$ for the rows obtained by keeping only the columns
$X_i$ of the join.

**Projection theorem.** Suppose the vertices containing each variable
form a connected subtree (running intersection). Then at every vertex

$$
S_i = \pi_{X_i}(J).
$$

Thus every surviving row belongs to a complete assignment.
More generally, any agreeing choice of surviving rows on a
nonempty connected subtree extends to the whole tree.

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

Augustine counts one principle of the Holy Spirit’s procession.
The Latin creed known as the Quicumque names Father and Son.
We hold the evidence for the count fixed in each passage and vary
whether we take Father and Son **together** as the Spirit’s origin.
Can the claim of one principle and the claim of joint origin receive
the same verdict in each passage?

We write 1 for granting joint origin and 0 for withholding it.
The letters $a$ and $q$ record these decisions for Augustine and
the Quicumque respectively. The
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
gives the creed two OPEN answers. To see whether we can have both
ties at once, we put these two choices at the ends of a line of
three tables. The middle table records
[which combinations the editor permits](theory.md#when-a-convention-must-travel-between-texts).
Each variable occurs in the middle and at its own end, so the
projection theorem applies.

Suppose the editor must grant joint origin in both passages or
withhold it in both. This binds a decision about supplying names
from context to a decision about how to read two explicit names.
The middle table on $aq$ then allows only 00 and 11. The row
11 fits Augustine but fails at the creed, while 00 fits the creed
but fails at Augustine. When we discard rows with no match in a
neighbouring table, the first round empties the middle table and
the second empties the ends, leaving `{} — {} — {}`. Admitting
10 gives `{1} — {10} — {0}`. Whatever else the editor allows, 10
is necessary and sufficient for simultaneous ties and is the only
row that extends.

The earlier question about counts required us to allow two
contributors to constitute one principle. Here we must allow
the editor to grant joint origin in Augustine alone. Neither
the equation of counts nor the uniform reading of joint origin
belongs to the registered rules. We attribute neither convention
to the authors.

Even **without** requiring ties, uniformity affects whom we can
cite for the Son’s participation. If we keep the creed’s distributive
reading, a uniform policy obliges us to withhold joint origin in
Augustine too. His numeral alone cannot supply the premise for
`jointson`. Allowing 10 restores that premise, while the creed
supplies the Son’s participation directly either way.

In this hypothetical exchange A starts without documents, grants,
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
the failed triangle, all 16 policies on the two Latin choices, and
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

We put two questions to John 15:26 and Gregory’s reading of it.
Both fall outside the seven phrases. Is the Holy Spirit created
(`created(spirit)`)? Does the Spirit proceed from the Son
(`proceeds(spirit,word)`)? A tie means only that the answers
carry the same signs of evidence.

The Gospel mapping consists solely of `proceeds(spirit,father)`.
We use it again for the relation Gregory cites, adding his conclusion
`!created(spirit)` for the argument in §8. We close the two passages
separately. Gregory appears here as a reader of John in a trial
mapping, with no separate registered document for this passage.

Reading 0 leaves procession from the Father unqualified. Reading 1
makes the Father the sole source by adding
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
in Gregory. His denial of creaturehood survives intact.

This is an instance of [`Correlated`](../../agda/Observations.agda).
With $j$ for the editor’s choice in John and $g$ for the choice
in Gregory, the three requirements $j=0$, $j=g$, and $g=1$ are
minimally incompatible. Dropping each in turn admits 11, 01,
and 00 respectively. With equality fixed, the two passages alone
form a minimal obstruction. Admitting just 01 repairs the policy,
at the cost of allowing the surrounding argument to strengthen the
quotation. Nothing in this test attributes that strengthening to Gregory.

### How far does the argument extend?

Why does a uniform reading prevent simultaneous ties in both
comparisons? In Augustine and the Quicumque the evidence for one
principle stays fixed at each passage. Only the collective reading
(1) supplies **affirmation** of joint origin. In John and Gregory
the evidence against creaturehood stays fixed. Only the exclusive
reading (1) supplies **denial** of the Son’s participation.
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

In Gregory’s case we have to decide how much of his argument
to include. If we stop before his inference, both passages say only
that the Spirit proceeds from the Father. Neither rules out
creaturehood. Leaving the source unqualified in both (00) then
gives two ties. At the other extreme, an editor might infer denial
of creaturehood wherever procession from the Father occurs. Both
passages would then yield the denial, so 11 works.

Licensing that inference only in Gregory reproduces the table
exactly. Even his full closure cannot tell us whether the editor
recorded his conclusion or accepted a rule of inference. Applying
the rule to John reveals the difference. The rule is hypothetical
throughout.

### Replaying the two ties

R asks whether the Spirit is created and whether the Spirit
proceeds from the Son. In this hypothetical exchange R starts
without documents, grants, or chosen senses. The first supposition
tests whether the Father is the sole source in John 15:26.
After discharge, R reuses the relation John reports to model
Gregory’s citation and adds Gregory’s denial of creaturehood
with `-`. The four pairs of answers reproduce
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
both transcripts, all four local reading pairs, and the four ways
to accept the trial inference across two passages. Agda checks the
abstract obstruction. These trials add no certified contexts.

```sh
python3.12 -B -m unittest tests.test_grounds_assignment
```

## Can Gregory stand alone?

In *Oration* 31 §8, Gregory of Nazianzus quotes John 15:26 on
the Spirit’s procession from the Father. Suppose an editor will
add “alone” in Gregory only if another passage bears the same
exclusive reading. Requiring John himself to corroborate Gregory
costs us one of the two ties between the verdicts on creation
and procession from the Son. What if **either** John **or** a
parallel confession will do?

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

We keep Gregory’s inference that the Spirit is no creature. In the
order John, creed, Gregory, we write 1 for adding “alone” and 0
for leaving it out. Closing the full `381` fragment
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

In the reading 011, the editor takes the Father to be the sole
source in the creed and in Gregory but leaves John’s wording
unqualified. The creed thus corroborates Gregory. Omitting it
leaves 01 on John and Gregory. A reader who demands fresh
corroboration **within** that pair rejects 01 even though the
full reading was allowed. A test is *stable under restriction*
if it never disqualifies part of a permitted reading this way.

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

C begins with no documents, grants, or readings and puts two
questions to the creed of 381. Is the Spirit created? Does the
Spirit proceed from the Son? We expect two OPEN answers. Making
the Father the sole source should change only the second to
OPPOSED by `solenotson`. The replay gives that sequence.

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

Can **one witness** distinguish three readings of “one nature”
whatever an editor decides about a disputed clause? The alternatives
are union without fusion or division, fusion, and an exact count
of one nature. The [Chalcedon study](../studies/05-chalcedon.md#ask-the-same-question-twice)
considers Vincent of Lérins (`Vincent14`). In *Commonitorium* XIV
he compares the union of divinity and humanity with that of soul
and flesh.
The [local excerpt](../../sources/catalog.json#L285-L301) credited to
[The Latin Library](https://thelatinlibrary.com/vicentius.html) reads
*uniendo se homini, non confundendo*. The catalog gloss gives “uniting
himself to humanity, without confusion”.

The study finds that a denial of division would complete the weak
union reading if we already take *non confundendo* to exclude
fusion. Would that addition still suffice if we hesitated over the
force of Vincent’s words?

We want to choose the additional evidence before we know how
the editor will read the passage. All four trial mappings take
*uniendo se homini* to warrant `union`. They differ over two
decisions that we allow the editor to make independently.

* Does “without confusion” warrant the technical denial `!fusion`?
  The [error-correction study](error-correction.md#what-does-one-latin-clause-contribute)
  considers keeping the description while withholding that grant.
* Does *absque ulla sui conversione* warrant `!changed`? The
  [source note](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
  points out that *sui* limits the denial to the Word himself. The
  predicate has no place to record that restriction.

Keeping both grants gives the [registered mapping](../../sources/05-chalcedon/case.json#L28-L37).
Of the two decisions, only the first affects the initial answers to
“One nature”. We write U for union without fusion or division
(`united`), F for fusion (`fusion`), and N for the count of one
(`count(natures,one)`). In that order, retaining `!fusion` gives
OPEN, OPPOSED, OPEN.
Withholding it leaves all three OPEN. Neither sequence changes if
we vary `!changed`. OPEN describes only this fragment under the
current rules.

### What could an additional clause supply?

What further evidence might we look for in Vincent? Chalcedon
lets us consider a count and four qualifications separately.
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

We seek one set of additions that **all four editors** would accept.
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

A denial of fusion (f) is the smallest addition in both the first
and third rows. Yet twice as many subsets distinguish union (U)
from fusion (F) as distinguish fusion from a count of one nature (N).
For U and F, everything turns on f. Without it, the editor who
retains only `union` leaves both readings OPEN whatever else we
offer. With it, F is OPPOSED while U is OPEN or SUPPORTED. All 16
subsets containing f therefore succeed on this comparison.

Of those 16 subsets, the eight that also include a count of two
natures (t) fail on F and N.
Under the registered mapping F is already OPPOSED, so adding t
always brings N to the same verdict. Without t, N stays OPEN and
f is both necessary and sufficient to separate F from N across
the family.

For U and N alone, t suffices because U never receives a denial
here. Once we exclude t to keep F and N apart, however, N remains
OPEN and we can distinguish U from it only by supporting U. The
sole [rule for U](../../casaubon/corpus.py#L74-L75) requires `union`,
`!fusion`, and `!divided`. An editor starting with `union` alone
therefore needs both f and the denial of division (d). Neither
the denial of change (c) nor the denial of separation (s) supplies
either missing premise.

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
without documents, grants, or readings and adopts the most cautious
reading of Vincent, granting only `union`. Even after T denies
division, union without fusion or division (`united`) remains OPEN.
Only when T also denies fusion do all three verdicts differ. The
comments record the answers observed in a fresh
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
about fusion (F) and the count of one nature (N). Deleting moves
1–3 and 5 leaves T asking both questions in a fresh session before
and after granting the count of two.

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

The following checks cover the selection of witnesses and the
Agda proofs about observations.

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
