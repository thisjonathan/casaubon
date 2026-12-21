# Can the same witnesses distinguish readings when editors disagree?

[Research](README.md) · [Witness selection](witnesses.md) · [Executable check](../../tests/test_observations.py)

What allows us to say that the Word suffered in the flesh while
leaving open whether he suffered in his divinity? In our reading of
Constantinople II the distinction rests on a premise about crucifixion
in anathema 10. If an editor withholds that premise, the two readings
of suffering receive the same answer. Both pairs of witnesses that
once distinguished every reading from its rivals across seven phrases
now fail on this one comparison.

Suppose we must choose our witnesses in advance. The editor may keep the
original mapping or withhold **any one grant from the mapping of
Constantinople II**. All other fragments keep their usual readings.

**Three witnesses are necessary. There are 28 smallest selections.**
One brings together
Alexandria (`362`), Chalcedon (`451`) and Constantinople III (`681`).
Seven of the 28 still include Constantinople II (`553`). The other 21
can dispense with it. What makes the difference is how much work we
ask a single passage to do.

## The clause that changes the minimum

In the [mapping of 553](../../sources/06-one-nature/case.json),
anathema 10 supplies `crucified(word,human)` as a direct premise, or
grant. From it the rule `cross` derives suffering in the flesh, while
suffering in divinity remains OPEN. Once we withhold the grant, the
first question too is OPEN. Neither affirmation nor denial follows
for either reading from the remaining premises under these rules.

The [two smallest pairs](witnesses.md#why-two-become-five)
both depend on `553` for this distinction. Its companion, `681` or `2014`,
can distinguish the readings of will but has no way to distinguish
the readings of suffering. Thus the same omission defeats both pairs.
Since the editor may also leave the mapping intact, any pair we choose
must already succeed on that original reading. There is no third pair
to try.

The three witnesses we chose above divide the work differently.
Alexandria distinguishes the two senses of hypostasis, Chalcedon
the two respects in which the Word might be said to suffer, and
Constantinople III the two senses of will. Between them the last
two witnesses also distinguish all three readings of nature.
Whatever the editor decides about `553`, these distinctions stand.

If we knew the decision in advance, we could still choose a pair
in 15 of the 16 assignments comprising the original mapping and
each of 15 single omissions. Only withholding the crucifixion
premise raises the minimum to three. The historian who wishes to
retain the smaller selection can therefore see which inference
needs defending. Some omissions are much harder to defend historically
than others. Withdrawing a premise tests our dependence on a reading
while leaving the text untouched.

## What does a collection let us observe?

Chalcedon can take the place of `553` on suffering even though the
two fragments answer different parts of the question. Where `553`
supports suffering in the flesh, Chalcedon denies suffering in divinity.
What counts for our purpose is that within each fragment the verdict
changes when we change the reading.

Let $P$ consist of the eleven unordered comparisons **within** the
seven phrases. For a document $d$, let $B_d$ be the set of comparisons
on which its two verdicts differ. Since a difference at any one
witness suffices, a selection $S$ separates precisely

$$
B(S) = \bigcup_{d\in S} B_d.
$$

For a given phrase, two readings are equivalent if they give the same
verdict at every selected document. The empty selection therefore ties
all readings of each phrase. As we add witnesses, further distinctions
refine the partition. We never compare a reading of *will* to one of
*nature*, and we never pool the grants of different documents.

There is an asymmetry between putting two selections together and
asking what they have in common. Their union realizes every distinction
made by either selection and no others. Yet a witness to a distinction
they share may bring with it others they do not share. The realizable
separation sets form a finite lattice under inclusion in which the join
is union and the meet of two sets $X,Y$ is

$$
X\wedge Y = \bigcup_{d\, :\, B_d\subseteq X\cap Y} B_d.
$$

Only documents whose distinctions all lie in the intersection can
contribute to a realizable lower bound. Each such document contributes
a set below both $X$ and $Y$, so taking their union gives the greatest
lower bound even when no selection realizes the intersection itself.

The [Agda proof](../../agda/Observations.agda) establishes these bounds
for arbitrary documents and comparisons. In `Family`, a document fits
a profile if every pair it distinguishes belongs to that profile.
The two directions `restrict` and `extend` show that a selection stays
within a profile exactly when every selected document fits it. This is
what lets us reason about a bound on a whole selection one document at
a time. The proofs `greatest` and `least` give the bounds for meet and
join respectively. Which distinctions actually occur together, and
how often, requires a separate finite check.

### An obstruction to distributivity

Chalcedon illustrates the difficulty. Let $X=B(451)$, $Y=B(431)$
and $Z=B(\{\mathrm{Vincent14},681\})$, using single keys for singleton
selections. Here U, F and N stand for union, fusion and number.
Each comparison of nature readings applies to both phrasings.

| Selection | Nature comparisons separated | Other distinctions |
| --- | --- | --- |
| X | U–F, U–N | Suffering |
| Y | None | Suffering |
| Z | U–F, U–N, F–N | Both will phrases |

Both $X$ and $Z$ distinguish union from each of its rivals. Yet no
document makes even one of those distinctions without adding something
outside their intersection. No nonempty subset of the common distinctions
is realizable, so $X\wedge Z$ is empty. The one distinction in $X$
missing from $Z$ is suffering, which $Y$ supplies on its own.
Thus $Y\subsetneq X\subseteq Y\cup Z$
and $X\wedge(Y\vee Z)=X$, while $(X\wedge Y)\vee(X\wedge Z)=Y$.
Distributivity fails because of the way distinctions travel together
in this corpus.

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

With negative evidence alone the collection still distinguishes all
eleven pairs. Yet the selections now realize 44 different sets of
distinctions where the full verdicts gave only 20. Discarding a sign
can never separate a previously tied pair on a **fixed** selection.
It can, however, erase a distinction at one witness while leaving it
intact at another. Two selections that once gave the same partition
can then give different ones.

The same effect appears with affirmative evidence alone. With the full
verdicts, `362` and `Tert25` each distinguish the readings of both
hypostasis phrases. With affirmations alone, `362` still distinguishes
both pairs, whereas `Tert25` separates the readings of “one hypostasis”
alone. Its opposition to three essences now looks just like silence
about three personal subsistences. Across the collection only nine pairs remain
distinguishable. The 30 positive-only states are closed under intersection
as well as union, so this lattice is distributive.

Even with both signs available, nine keys contribute no distinctions.
One of them is `Augustine5`. Its apparent redundancy tells us something
about our choice of questions. None of the seven phrases asks about
the Spirit's origin.

## A family of mappings for Augustine

In *unum principium* we have a count. Do we also have grounds for
saying that the Spirit proceeds from the Son? The
[case 13 study](../studies/13-procession.md#augustine5--augustine-de-trinitate)
distinguishes what the numeral supplies from the identification of
the participants in context. The [source notes](../../sources/13-procession/README.md)
suggest two readings of Augustine. One grants only the count, while
the other also takes Father and Son together as the origin. Each
assignment supplies the complete list of grants for its own trial.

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

Since the count of one excludes two principles, the numeral alone
accounts for the first two rows. Withholding the contextual premise
costs us the inference to the Son’s participation, though neither
reading opposes it. On the question of creation, by contrast, both
readings leave us without evidence in either direction. The verdict
is OPEN throughout.

A claim is robust if every mapping supplies affirmative evidence and
possible if any does. For it to be contested, one mapping must supply
affirmative evidence and a **different** one opposing evidence. Since
BOTH contributes to each sign, even a robust conclusion can be
contested. Underdetermined means OPEN throughout. The API retains
the individual verdicts and the labels of supporters and opponents.
Which assignments a scholar ought to admit remains a question for
the reader of the passage.

## A limit on the equivalence relation

For Augustine we followed a single claim across different mappings.
When we follow a distinction instead, even the identity of the
readings that tie can change. In `553` as mapped, F and N tie at
OPPOSED. Withholding `!fusion` removes both the denial of F and a
premise of the rule for U. Now U and F tie at OPEN, while U and N
remain distinguishable in both versions.

If we grouped F with N on the first reading and U with F on the
second, transitivity would erase the very distinction that survives
both. Thus “can tie under some mapping” fails transitivity. Each
editorial choice gives a partition, but in general no one partition
represents all possible ties. A guarantee concerns the **same** pair
across every admitted choice.

### When do local ties combine?

For a fixed pair, a selection fails to distinguish the readings if
they tie at every witness under a single admissible assignment.
Suppose we can produce a mapping that ties them at each document
taken separately. When the choices are independent, collecting
those mappings gives just the assignment we need. This is
[`Independent.combine`](../../agda/Observations.agda).

The answer changes if one convention governs two passages and the
first ties the readings only under convention A, the second only
under B. Although each passage admits a tie, together they always
distinguish the pair under a uniform convention. The `Correlated`
example checks this counterexample in Agda. Allowing the convention
to vary silently between passages would cost us a guaranteed
distinction.

## Which local choices extend?

The freedom to choose each mapping separately in
[`Independent.combine`](../../agda/Observations.agda) disappears as
soon as two passages must agree on a decision. In the
[procession example](theory.md#an-obstruction-that-every-pair-misses)
the creed names two contributors, while Augustine counts one principle.
Suppose an editor equates the counts. The equation can accommodate
the creed’s number or Augustine’s, but it needs a different row in
the table of allowed counts for each. Every pair of constraints
admits a match, though all three together admit none.

The constraints form a path, with the equation in the middle. We need
to know which rows in the middle can be used at both ends. The same
question arises at every vertex when the path branches.

### A criterion for every row

Each vertex $i$ of a finite nonempty tree carries a finite table $R_i$.
A row assigns values to exactly the variables in a local set $X_i$,
the scope of the table. Wherever a variable recurs it keeps its meaning
and domain. An assignment on the union of the scopes belongs to the
natural join $J$ if its restriction to each scope belongs to the
corresponding table.

For the editorial problem, the rows record choices about passages.
We first take the closure of each mapping separately to find the
signs it supplies. An observation, such as equality of two verdicts,
then determines which mappings to retain. A further table can specify
which combinations of the surviving choices are admissible. The
agreement we seek is between choices. No grants are pooled.

A row has support across an edge if some row at the other end agrees
with it on **all** shared variables at once. Even an empty overlap
requires a row at the other end. Since a supporting row can itself lose
support elsewhere, we proceed in rounds. At both ends of every edge
we discard rows that lacked support across that edge in the previous
round. At most $\sum_i |R_i|$ rounds can delete rows. Write $S_i$ for
the tables at stability.

**Projection theorem.** Suppose the vertices containing each variable
form a connected subtree (running intersection). Then at every vertex

$$
S_i = \pi_{X_i}(J).
$$

More generally, any agreeing choice of surviving rows on a nonempty
connected subtree extends to the whole tree.

**Proof.** A global assignment protects all its restrictions in every
round because they support one another. Conversely, suppose we have
chosen agreeing survivors on a nonempty connected subtree. A neighbouring
vertex outside it has a unique edge into the subtree. At stability the
chosen row at the old endpoint has a supporting row across that edge.
By running intersection, every variable the new vertex shares with
any earlier vertex occurs at the old endpoint. Agreement there therefore
ensures agreement with the entire assignment so far. Induction extends
the choice to a global assignment. Starting with a single survivor
proves the reverse inclusion.

One nonempty final table therefore suffices for existence. To ask
that **every original row** extend is to ask for equality of the
projections of the two original tables onto their overlap on each
edge. Necessity follows by restricting an extension of each row.
Conversely, equality supplies support in both directions, so no
deletion occurs and the theorem applies to every row. Existence
still requires a row somewhere to start with. Disjoint scopes with
nonempty tables recover the finite independent case.

Two qualifications matter here. First, equality concerns whole rows
on the overlap. On two copies of $ab$, the tables $\{00,11\}$ and
$\{01,10\}$ offer both bits for each variable separately, yet they
share no row.

Second, for a fixed tree, running intersection is necessary for
exactness **over all tables** if every variable admits two values.
If the occurrences of a variable fall into disconnected components,
singleton rows can fix it to different values on two components,
consistently within each, with all other variables fixed alike.
Every edge then passes although the join is empty.

Even checking every pair can miss the difficulty. On the path with
scopes $ab,bc,ac$ over bits, suppose the first two tables require
equality and the last requires inequality. Every pair projects to
both bits on its overlap, so all rows survive. Yet the first two
equalities give $a=b=c$, contradicting $a\ne c$.

### Which choice would change the Latin comparison?

In the Latin comparison we can see exactly which row an editor
would have to admit. The [catalog excerpts](../../sources/catalog.json#L221-L253)
and [case notes](../../sources/13-procession/README.md) supply the
local evidence. The linked editions were not consulted.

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

The [earlier comparison](theory.md#when-a-convention-must-travel-between-texts)
asks when one principle and joint origin receive the same verdict
within a passage. The registered readings both give ties, for opposite
reasons. Augustine needs the contextual identification ($a=1$) to
support joint origin along with the count. The creed needs the
distributive reading alone ($q=0$) to leave joint origin as open as
the count. Thus only 1 gives the tie in Augustine (both SUPPORTED)
and only 0 gives it in the creed (both OPEN in this fragment).

A hypothetical policy on $aq$ sits between those two tables. If it
permits only 00 and 11, every pair of tables has a match. But the
row 11 that fits Augustine fails at the creed, and the row 00 that
fits the creed fails at Augustine. The middle table empties in the
first round and the ends in the second, leaving `{} — {} — {}` in
path order. Admitting one further row, 10, gives `{1} — {10} — {0}`.
A policy therefore permits simultaneous ties exactly when it contains
10. Even then no other policy row extends.

The count example has the same form. Given one common respect and
counts limited to one or two, the middle table must allow one
principle with two contributors. Equating the counts excludes
precisely the combination we need. Both the equation and the uniform
reading policy are hypotheses outside the registered calculus.

We can also see the cost of uniformity **before** filtering for ties.
If we keep the creed’s distributive reading, uniformity forces the
narrow reading of Augustine. Along with the tie we lose Augustine’s
premise for `jointson`. Allowing 10 lets the contextual reading stand,
while the creed supplies the Son’s participation directly either way.
This trial attributes no shared convention to the historical witnesses.

A hypothetical exchange isolates the consequence for Augustine.
A begins without documents, grants or readings. With only
the numeral granted, the expected answer about procession from the
Son is OPEN. Once A grants joint origin, we expect SUPPORTED through
[`jointson`](../../casaubon/corpus.py#L80). The replay gives both
answers in that order.

```dialogue
A + count(principles,one)
A ? proceeds(spirit,word)
A + jointorigin(spirit,father,word)
A ? proceeds(spirit,word)
```

If we delete the count and begin afresh, we lose the evidence for
the numeral but preserve both answers about the Son. The shorter
exchange isolates the premise responsible for the change.

```dialogue
A ? proceeds(spirit,word)
A + jointorigin(spirit,father,word)
A ? proceeds(spirit,word)
```

The [offline check](../../tests/test_structure_descent.py) compares
the survivors with projections of the full join for all 256 binary
table families on the path $a,aq,q$ and all 256 on a star with
centre $a$ and leaves $a,a,b$, including empty tables. It also checks
the failed triangle, all 16 policies on the two Latin choices and
both transcripts. The projection theorem has a prose proof here.
Agda covers the independent and correlated examples above.

```sh
python3.12 -B -m unittest tests.test_structure_descent
```

## What wording would distinguish all three readings for Vincent?

Granting joint origin in Augustine completes the inference to the
Son’s participation. It also gives joint origin the same verdict as
the count. In Vincent of Lérins the difficulty is to complete an
argument for one reading while keeping it distinct from its rivals.
The [Chalcedon study](../studies/05-chalcedon.md#ask-the-same-question-twice)
finds that a denial of division would complete the weak union reading
for `Vincent14`. How much of that argument survives hesitation over
*non confundendo*, and what would it take to get three different
answers to “one nature”?

In Vincent of Lérins, *Commonitorium* XIV, analogy of soul and flesh,
the [local excerpt](../../sources/catalog.json#L285-L301) credited to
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
Only one decision affects the initial answers to our trial question
“One nature”. In the order U (`united`), F (`fusion`) and N
(`count(natures,one)`), retaining `!fusion` gives OPEN, OPPOSED, OPEN.
Withholding it gives OPEN, OPEN, OPEN. Either way the decision about
`!changed` leaves all three answers intact. OPEN describes only this
fragment under the current rules.

### What could an additional clause supply?

Chalcedon offers a comparison in which we can consider the count
and each qualification separately. The five candidates are exactly
the grants linked to [`chalcedon-natures`](../../sources/catalog.json#L156-L174),
`451`, Definition, final confession, four adverbs
([Early Church Texts, Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).
Only the local catalog and studies were consulted for these excerpts.
The links identify the editions.

| Label | Wording in the comparison | Hypothetical grant |
| --- | --- | --- |
| f | ἀσυγχύτως | `!fusion` |
| d | ἀδιαιρέτως | `!divided` |
| t | ἐν δύο φύσεσιν | `count(natures,two)` |
| c | ἀτρέπτως | `!changed` |
| s | ἀχωρίστως | `!separated` |

Each subset stands for additional evidence that **all four editors**
would accept on the stated terms. Even a grant that an editor already
accepts costs one place in the proposed set, though repeating it leaves
that editor’s answer unchanged. We close each mapping separately,
without importing the document `451` or pooling the editors' grants.
Where the [single-target search](../completions/README.md) asks when
a sign follows, here we need the verdicts to differ within every
mapping. Further evidence can erase a difference.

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

The first and third rows give the same smallest addition, f. Why
does it succeed in only half as many sets in the third row? Without
f, the editor who retains only `union` leaves U and F tied at OPEN
whatever else we offer. With f, F is OPPOSED while U is OPEN or
SUPPORTED. No further candidate can undo that distinction.

For F and N the count makes all the difference. Adding t always
leaves both OPPOSED under the registered mapping. Without t,
N stays OPEN, so f is then necessary and sufficient to separate F
from N across the family.

For U and N alone, t suffices because U never receives a denial
here. But once we exclude t to preserve the distinction between
F and N, the only way to separate U from N is to support U. The
sole [rule for U](../../casaubon/corpus.py#L74-L75) requires `union`,
`!fusion` and `!divided`. The editor starting with `union` alone
therefore needs both f and d, and neither c nor s supplies either
premise.

All three differ **exactly when f and d are present and t is
absent**. The two optional qualifications account for the four
successes. The unique smallest set gives SUPPORTED, OPPOSED, OPEN
in every mapping.

For a historian the question is whether Vincent, in his own voice,
explicitly excludes both a blending of what is united and a division
of Christ in that same union. A refusal of separation alone leaves
the second question unanswered in this vocabulary. The first calls
for independent grounds for reading the exclusion as a denial of
fusion. Repeating the disputed words may leave that very choice open.
We assert no such additional passage here. A clear count of two
would itself be valuable evidence, even though it would make two
readings equally opposed.

### Can the distinction disappear in one move?

In this hypothetical [dialogue](../dialogues/README.md), T begins
without documents, grants or readings and uses explicit formulas for
the most cautious mapping. The denial of division leaves union in
the weak sense OPEN until T also denies fusion. At that point all
three verdicts differ. The comments record the answers observed in
a fresh `python3.12 -B dialogue.py` session.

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

Deleting moves 1–3 and 5 leaves just what we need to see how the
count erases the F–N distinction. In a fresh session T still asks
both questions before and after granting the count.

```text
T - fusion
T ? fusion
T ? count(natures,one)
T + count(natures,two)
T ? fusion
T ? count(natures,one)
```

The denial of fusion persists throughout the comparison. Exact-count
exclusion adds a denial of one nature, bringing N level with F.
The force of a signed denial is particularly clear in
[Agda answer 40](../../agda/Sessions.agda#L571-L579) for `451`.
The denial of division and the constructive proof that its affirmation
cannot be derived are separate terms. Agda checks that emitted context.
The Vincent trials are Python computations, and the minimality argument
depends on the specified candidates.

At Constantinople II we lost a distinction by withholding a premise.
In the trial for Vincent we lose one by adding a count. The choice
of witnesses depends on which differences in the answers we want to
preserve and which editorial decisions we ask them to survive. We
can say exactly how much turns on reading Vincent’s words as a denial
of fusion without deciding his intended sense.

```sh
python3.12 -B -m unittest tests.test_foundations_target
```

## Reproduction

```sh
python3 -B -m unittest tests.test_observations
(cd agda && agda --no-libraries Observations.agda)
```

The [implementation](../../casaubon/observations.py) accumulates distinct
unions one witness at a time. Since two selections with the same union
give the same distinctions under every later extension, only a shortest
representative need be kept. Exceeding the bound on the number of states
raises an error before any incomplete result can be returned.

The test independently derives signed consequences in simultaneous
rounds, enumerates subsets of the distinct nonempty generators and
checks all 400 meets. For the omission experiment it compares every
selection of size zero through three against the original eleven
comparisons under the baseline and each of the 15 single omissions.
These finite results concern this collection alone.
