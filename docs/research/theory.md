# When does an answer contain enough information to be shared?

[Research](README.md) · [Finite calculations](../../casaubon/theory.py) · [Independent checks](../../tests/test_structures.py)

Whom did Mary bear? In one argument for calling her *Theotokos*,
the decisive step is to identify her child with the Word. Suppose
one speaker grants only the child’s human birth and another only
the Word’s divinity. Both leave the title open, since neither set of
grants establishes it or its denial. Yet to an interlocutor who
identifies the child with the Word and grants the Word’s divinity,
the difference matters. The first speaker supplies the missing
premise. The second can only repeat what the interlocutor already
grants.

Why, then, do the separate answers suffice when the speakers bring
**whole documents** to the discussion? In this collection, every
affirmation or denial that follows from the pooled premises already
follows from a single document in the pool. The explanation lies in
how proofs are distributed among the witnesses. That same distribution
helps explain how witnesses who agree on a conclusion can lose it
when they keep only the premises they share.

By a document we mean a fragment as read here. The premises an editor
grants on the strength of the selected passages, together with all
their signed consequences, form its **closure**. The studies of
[minimal supports](hidden-bridges.md) and [pooling](minimal-pool.md)
ask which inputs suffice to bring a conclusion into that closure.

How much of the closure we see depends on what we ask. An
**observation** confined to the title leaves our two speakers
[indistinguishable](silent-pairs.md), whereas a question about the
child’s birth tells them apart. Which observations coincide matters
both to the choice of [witnesses](witnesses.md) and to the choice of
[questions](minimal-questions.md). For [error correction](error-correction.md)
we need the distances between vectors of observations.

Even with the questions fixed, an editor can change the answers by
changing the **assignment** of a reading to a passage. How
[robust](observations.md) a distinction proves to be depends on which
assignments we admit together. In Augustine and the Quicumque, for
instance, requiring one convention across texts changes what a reader
can distinguish while leaving the local options intact.

## Which distinctions between presentations matter under which operations?

Cyril’s [Twelfth Anathema](agreement-topology.md#three-witnesses-three-grounds)
offers a small test. Let $K$ mean that the Word was crucified in the
flesh and $P$ that he suffered in the flesh. The editor accepts
$K\Rightarrow P$. A record $A=\{K\}$ and the fuller record
$B=\{K,P\}$ therefore yield exactly the same consequences. Could an
archive store just those consequences and retain everything a later
reader needs?

For pooling, **yes**. For any closure operator $C$ and any further
premises $X$,

$$
C(A\cup X)=C(C(A)\cup X).
$$

The inclusion from left to right follows from $A\subseteq C(A)$.
In the other direction, $C(A\cup X)$ already contains both $C(A)$
and $X$, and applying closure again changes nothing. Hence replacing
$A$ by any $B$ with $C(A)=C(B)$ preserves every answer after pooling.
This says that we can close the pooled summaries. Whether we can
dispense with that last closure is the separate
[supplier question](#one-theorem-about-all-selections).

For comparison on common premises the answer depends on $X$. Let
$X$ be the direct grants of Gregory’s Letter 101 under the registered
reading. They include $P$ but omit $K$. Consequently
$P\in C(B\cap X)$ while $P\notin C(A\cap X)$. The shorter record
preserves the conclusion at the cost of a particular way of sharing it.

### When is a particular comparison safe?

Fix $X$ and allow **every sign** as a possible direct premise.
Call the comparison safe if equal closures always give equal
closures after intersection with $X$. For the positive Horn rules
used here there is a local test. For each rule with premises $U$
and conclusion $q$, check

$$
q\in X \quad\Longrightarrow\quad q\in C(U\cap X).
$$

**Necessity.** If a rule fails the test, compare $U$ with
$U\cup\{q\}$. They have the same closure. Only the second record
establishes $q$ after intersection. The failed rule thus supplies
an explicit counterexample.

**Sufficiency.** Suppose $q\in C(A)\cap X$. We can recover $q$ from
$A\cap X$ by induction on its proof. A directly granted $q$ survives
the intersection. At a rule step the test gives a proof of $q$ from
$U\cap X$. For each of those retained premises the original proof
has a smaller derivation. By induction each is recoverable from
$A\cap X$. Substituting their proofs gives the result, even when
the test found a different final rule. Closing both sides now yields
$C(C(A)\cap X)=C(A\cap X)$. The middle presentation depends only on
$C(A)$, as required.

Eight fragments fail as the fixed comparison $X$. Each entry names
a rule whose body gives the smaller of the two hypothetical records.

| Retained grants of | Failing rules |
| --- | --- |
| 381 and John 15:26 | `jointfather`, `solefather` |
| Quicumque | `jointfather`, `jointson`, `solefather` |
| 553 and 1994 | `birth` |
| 681 | `title` |
| Cyril’s XII | `passion` |
| Gregory’s Letter 101 | `passion`, `cross`, `title` |

The other fourteen are safe under this test. A failure need not
supply two historically attested records. Ephesus made more explicit
in the [Proof experiment](../visualize.md#how-the-same-answers-can-conceal-different-premises)
is precisely such a departure from the generated lattice. If only
certain records or questions are admissible, the same test remains
sufficient but a counterexample may fall outside that smaller class.

[Presentations.agda](../../agda/Presentations.agda) proves the pooling
law for an abstract closure operator and both directions of the test
for Horn proofs. The [finite implementation](../../casaubon/theory.py)
returns the failed rules. The [tests](../../tests/test_presentations.py)
also check every program on two signs against every pair of inputs.

### Which premises may a reader enter directly?

Why does Cyril’s XII appear among the unsafe witnesses when it
preserves **both** ways of recording his confession, $K$ alone and
$K$ with $P$? The troublesome rule in that row is `passion`.
It belongs to a different argument. In the [second letter](../../sources/04-ephesus/README.md),
the reading indexed by `431` identifies Mary’s child with the
Word ($I$) and attributes human suffering to the child ($S$).
Together these premises yield $P$. Neither is a direct grant of
[Anathema XII](../../sources/04-ephesus/case.json). The unrestricted
test presumes that a reader can offer that entire argument to XII.

Let $V$ be the finite stock of signs available as direct premises.
Readers may enter **any subset** of $V$, and proofs may still pass
through signs outside it. For each sign $q$, a minimal support is a
set $M\subseteq V$ with $q\in C(M)$ and no proper subset proving $q$.
For a fixed witness with grants $X$, equal full closures remain equal
after comparison **if and only if**

$$
\text{for every } q\in V\cap X,\quad
\text{every minimal support of } q \text{ lies inside } X.
$$

Indeed, if a minimal support $M$ contains a sign outside $X$,
then $M$ and $M\cup\{q\}$ are legal records with equal closure.
By minimality the proper subset $M\cap X$ cannot prove $q$,
whereas the second record retains $q$ directly. This explains why
the test examines only heads in $V\cap X$. A conclusion outside
$V$ could never be added in this way.

Conversely, take any $A\subseteq V$. Each sign in $C(A)\cap V\cap X$
has a minimal support inside $A$, by finiteness. Under the test that
support lies in $A\cap X$, so its conclusion survives comparison.
Since $A\cap X$ itself lies in $C(A)\cap V\cap X$, monotonicity and
idempotence give the reconstruction formula

$$
C(A\cap X)=C(C(A)\cap V\cap X).
$$

The right side depends on $A$ only through its closure. Thus even
inclusion of closures survives comparison, and the argument works
for any closure operator on signs with finite $V$.

There is also a reduction to the Agda theorem once we change the
program. For each $q\in V$ the induced program has a rule
$M\Rightarrow q$ for every minimal support other than $\{q\}$.
Direct grants already cover that case. One round yields exactly
$C(A)\cap V$, since every provable input sign has a minimal
support in $A$. Further rounds add nothing by idempotence.
Closing this projection in the original calculus recovers $C(A)$,
since the projection contains $A$ and lies in $C(A)$. The old rule
test on this induced program with witness $X\cap V$ now asks whether
$M\cap X$ still proves $q$, which by minimality means $M\subseteq X$.
This reduction is a paper argument. Simply dropping the original
rules that mention signs outside $V$ could erase an intermediate
step of a proof.

The [least support theorem](common-ground.md) asks for agreement to
survive between **any two suppliers** of one sign. Here several
minimal supports can coexist, provided the fixed witness keeps
every one for each eligible sign it grants.

For example, let $V=\{K,P,I\}$ and take `Cyril12` as $X$.
The two minimal supports of $P$ are $\{P\}$ and $\{K\}$, and $K$
requires itself. Both routes to suffering survive, even though the
unrestricted test rejects `passion`. Admitting just $S$ as well
makes $\{I,S\}$ a third support. Now $\{I,S\}$ and $\{I,S,P\}$
agree before comparison, yet the first leaves suffering OPEN on
common premises and the second supports it. These are trial records
assembled from two passages. The second letter supplies the grounds
for the inference without granting its conclusion directly.

For Gregory’s [Letter 101](../../sources/12-gregory/case.json),
the smaller stock already poses a difficulty. Where the catalog
has παθόντα σαρκὶ in [Cyril’s confession](../../sources/catalog.json#L126-L139),
it records παθητὸν σαρκί in [Gregory’s contrast of flesh and
divinity](../../sources/catalog.json#L176-L189). The local glosses
distinguish having suffered from being capable of suffering.
The registered reading of the letter goes beyond the adjective
and grants the event $P$. Since Gregory’s fragment lacks $K$, the
reader who abbreviates Cyril to $K$ loses their common assertion.
If we withhold $P$ from `Gregory101` on the capacity reading,
none of $K,P,I$ remains in the letter’s grants. Every comparison
then starts from empty common ground and leaves the event OPEN.
Safety here coexists with silence. The test cannot decide which
reading the letter warrants.

~~~python
from casaubon.corpus import DOCS
from casaubon.theory import intersection_failures, supports

xii = set(DOCS["Cyril12"].claims)
gregory = set(DOCS["Gregory101"].claims)
k, p = "crucified(word,human)", "suffered(word,human)"
i, s = "sameperson(child,word)", "suffered(child,human)"
basis = supports(xii | {i})
assert set(intersection_failures(xii)) == {"passion"}
assert basis.intersection_failures(xii) == {}
assert supports(xii | {i, s}).intersection_failures(xii) == {p: {frozenset({i, s})}}
assert basis.intersection_failures(gregory) == {p: {frozenset({k})}}
assert basis.intersection_failures(gregory - {p}) == {}
~~~

The [calculation](../../casaubon/theory.py) groups all offending
supports by sign. Building the basis can take exponential space.
The [checks](../../tests/test_grounds_retained.py) vary both the
stock and the witness while keeping the rules fixed within each
comparison. If editorial choices must travel together, the two
records witnessing failure may no longer both be admissible.

### What if the inference itself is in dispute?

All these results fix the consequence relation. The
[Passage experiment](../visualize.md#from-the-passage-to-a-comparison)
lets two constructed readers accept the very same grants while
disagreeing over `cross`. A accepts the rule, B withholds it. The
editor’s verdict uses the full calculus on the common premises.
Each reader uses their own grants and accepted rules. The last
column uses only the grants **and** the rules both accept.

| Direct record of XII | Editor | A | B | Common grounds |
| --- | --- | --- | --- | --- |
| Suffering and crucifixion | Supported | Supported | Supported | Supported |
| Crucifixion alone | Supported | Supported | Open | Open |

Withholding a rule gives no argument against its conclusion. Under
B’s rules even the premise that the editor called redundant is
indispensable. The disagreement concerns permission to infer and
implies nothing about which inferences Cyril or Gregory endorsed.

```python
from casaubon.corpus import RULES
from casaubon.standpoints import Reader, compare, grounds

K, P = "crucified(word,human)", "suffered(word,human)"
a = Reader({K}, RULES)
b = Reader({K}, RULES.keys() - {"cross"})
assert compare(a, b, P)["shared"] == "open"
assert grounds({K, P}, {"cross"}, P) == {
    Reader({P}, set()), Reader({K}, {"cross"})
}
```

The [bounded comparison](../../casaubon/standpoints.py) computes verdicts
by restricting the named rules. To find minimal grounds it also
represents each disputed rule by an auxiliary permission required at
that step. The two routes above are the direct assertion and the pair
consisting of crucifixion and permission to use `cross`. Undisputed
rules remain available. Permissions belong only to this experiment.
They never enter the historical grants or the dialogue certificates.

## One theorem about all selections

Suppose every document that establishes the Word’s human birth also
proves the Marian title. Once a pool includes such a document, a second
witness to the Word’s divinity adds nothing to the case for the title.
But what if the pool itself first enables us to attribute the birth
to the Word? To trace the argument back to the direct grants we need
a test that applies at every step.

Let $D_d$ be the direct grants of document $d$ and $C$ the least closure
under finitary positive Horn rules on signed atoms. Each rule takes a
list of premises to a conclusion, its head. An explicit denial is an
atom in its own right, so failure to prove an affirmation supplies no
denial. Write $W(p)$ for the set of documents that individually prove
$p$, whether by direct grant or by inference. We call these documents
the suppliers of $p$. For a finite corpus the following are equivalent.

1. For every selection $S$, even the empty one,
   $C(\bigcup_{d\in S}D_d)=\bigcup_{d\in S}C(D_d)$.
2. Every rule with head $q$ has a premise $p$ with $W(p)\subseteq W(q)$.
3. For every signed query each party can report one bit, whether its
   own selection proves the sign. The pooled bit is their disjunction
   and the empty selection reports zero.

For **2 ⇒ 1**, suppose all the premises of a rule occur in the union
of the individual closures. Whichever document supplies the premise
singled out by 2 also supplies the head. The union is therefore
closed and, since it contains the pooled grants, contains their least
closure. Monotonicity gives the reverse inclusion.

For **1 ⇒ 2**, suppose the inclusion fails for every premise of a
rule with head $q$. We can then choose a supplier of each premise
outside $W(q)$. Together these documents prove $q$, though none
does so individually. An unconditional rule gives a counterexample
even with the empty pool. Neither argument uses acyclicity.

Regrouping the union by speaker gives **1 ⇒ 3**. Conversely, starting
with the empty selection and adding one document at a time gives
**3 ⇒ 1**. To recover the full verdict we apply OR separately to the
two signs. When one party affirms and the other denies, the pool
answers BOTH even though each sign has its own individual witness.

[Closure.agda](../../agda/Closure.agda) proves the implications between
1 and 2 for finite rule bodies and arbitrary selections. The proof of
necessity requires a test that either proves an inclusion or exhibits
a document that violates it. Finite decidable tables provide such a
test. Since the proof assumes no correspondence with the Python
interpreter, we still have to calculate which premises satisfy 2 in
this collection.

### What explains the 177 singleton supports?

The [audit](../../casaubon/theory.py) identifies the suppliers of each
sign from the 22 individual closures. Of 61 rules, **36** pass the
inclusion test because some premise has no supplier. Gregory’s
conditional, for instance, requires a denial of mind, and the empty
set of witnesses to that denial is included in every $W(q)$. Another
**20** rules have a single, witnessed premise. Any supplier can apply
such a rule unaided. Only **five** rules remain for which it might
matter how the premises are distributed.

| Rule | A premise whose every supplier establishes the head | Suppliers |
| --- | --- | --- |
| Birth | The child’s human birth | 431, 451 |
| Passion | The child’s human suffering | 431 |
| Union | Denial of division | 451, 553, 2014 |
| Marian title | The Word’s human birth | 431, 451, 553, 1994 |
| Honour | Representation of the Word | 787 |

The first and fourth rows trace successive steps in the argument for
the title. Both 431 and 451 establish the child’s human birth and
identify the child with the Word. Each can therefore attribute that
birth to the Word. The fourth row includes 553 and 1994 as well,
since these two fragments grant the Word’s human birth directly.
Indeed, they grant the title itself.

All four witnesses to the Word’s human birth thus establish the title,
although the rule for the title requires a further premise, the Word’s
divinity. What matters is the **distribution** of proofs. A supplier
may have the other premises or even an independent proof of the head.

The [177 supports](hidden-bridges.md) count document–sign pairs,
including inferred signs. By the theorem, every successful selection
contains a successful singleton, so no larger support can be minimal.
Whether a writer intended a self-contained argument remains undecided.
Nor does the table tell us how much of the argument the witnesses
to the title share.

### When can a single grant predict every pooled and shared answer?

If we compare conclusions, we retain the Marian title wherever both
documents prove it. In the [common ground study](common-ground.md)
we reverse the order. We keep only the direct grants the speakers
share and ask what follows. Where the proofs depend on different
premises, the title itself may disappear.

Suppose we alternate pooling and retaining shared grants as often as
we like. For a fixed sign $q$, can we predict the result from the
individual answers by using OR for pooling and AND for sharing?
In a finite collection, **two tests decide every expression**. Let
$W$ consist of the documents that prove $q$. We compare the grants
common to all suppliers of $q$ with the pooled grants of all the
remaining documents.

$$
L=\bigcap_{d\in W} D_d,\qquad U=\bigcup_{d\notin W}D_d.
$$

1. If $W$ is nonempty, $L$ must prove $q$.
2. $U$ must fail to prove $q$.

Each test gives its own counterexample if it fails. AND predicts
success for the intersection of all suppliers whenever there are any,
since we allow only nonempty intersections. OR predicts failure for
the pool of all nonsuppliers, even when that pool is empty. For an
affirmative $q$, silence and denial alone both put a document outside
$W$, whereas a document that both affirms and denies belongs to $W$.
The denial has its own test.

To see why the two extremes suffice, we can follow a prediction
through the expression. Every supplier starts with all the grants in
$L$. For a union, a prediction of success on either side suffices
to retain them all. For an intersection we need success on both
sides, so again we retain every grant in $L$.

In the other direction, every nonsupplier starts with grants drawn
entirely from $U$. A union predicted to fail draws both its inputs
from within $U$. For an intersection, a prediction of failure on one
side suffices to keep the result within $U$.

Monotonicity now carries success up from $L$ and failure down from $U$.
The Agda development proves the bounds and, in
[Agreement.exact](../../agda/Closure.agda), sufficiency given decidable
individual answers, a proof from $L$ and failure at $U$.
If there are no suppliers, every expression lies within $U$ and only
the second test matters. The argument works for
**any monotone query**, even if other signs fail the union test.

When a sign occurs and passes both tests, the proof from $L$ tells
us something more. Were $L$ contained in $U$, that proof would carry
over to $U$. Some grant must therefore belong to $L$ and lie outside
$U$. Such a grant occurs directly in exactly the documents that prove
$q$. Since membership follows OR under union and AND under intersection,
the presence of **any one** of these grants predicts the answer on
every expression. It need not entail $q$ on its own.

Of the **65 distinct signs** reachable in the pooled collection, 60
pass both tests. For 41 the sign itself occurs as a direct grant in
exactly the right documents, while for 19 a different grant does the
work. The five exceptions all pass the union test but fail on common
ground. They concern the Word’s human birth, the Marian title, the
Word’s human suffering and procession from the Father and from the
Son. We can now see the limit of the fourth row above. Every witness
to the Word’s human birth proves the title, yet the grants common to
all witnesses to the title do not suffice to prove it.

Even where prediction succeeds, it can conceal a difference in the
grounds of proof. In [Augustine and Florence](../studies/13-procession.md)
the count of one principle and the joint origin of the Spirit each
predict the denial of two principles. No sequence of unions and
intersections of the 22 fragments before closure separates the two
predictors. Yet the count alone yields the denial, while joint origin
alone leaves the question open. The narrower reading of Augustine
below keeps the count and withholds joint origin. A change of reading
can separate what every recombination of the documents leaves together.

The [finite test](../../casaubon/theory.py) finds the candidate grants
in $L\setminus U$ for each supplied sign. An
[independent check](../../tests/test_structures.py) took small
collections of pairs, each consisting of an input set and an answer
bit, and closed them under both operations until no new values
appeared. Both calculations hold the rules fixed. How much could we
tell about a change of rule from the individual closures alone?

### A rule invisible on every individual document

The [Spirit clause](../studies/03-constantinople.md) of 381 associates
the Spirit with Father and Son in worship. The mapping of the letter
of 382 denies that the Spirit is created, and the
[Quicumque](../studies/13-procession.md) likewise says *nec creatus*.
A reader might argue that an uncreated recipient of the worship
shared with the Father belongs to the same divine essence. On that
reading we could adopt the following **experimental editorial rule**.

~~~text
coworship(spirit), !created(spirit)  →  sameessence(spirit,father)
~~~

Another reader might accept both the liturgical description and the
denial of creaturehood while asking for a further premise about the
unity of divine essence. None of the three fragments supplies the rule
as a quotation.

In the experiment **all 22 individual closures stay exactly the same**.
Only 381 supplies the first premise, while only 382 and Quicumque
supply the second. No document proves the head.
The very separation that hides the rule from us makes it decisive
in a pool. Neither premise passes the inclusion test, and the only
minimal coalitions are **381 with 382** and **381 with Quicumque**.
An independent check of all 231 pairs confirms the two changes.

Every larger successful selection must contain one of those pairs.
To see why, suppose more generally that the old calculus satisfies 1
and that a single added rule has a fresh, unused head. Any proof of
the head must use the new rule. By 1 each old premise is available
exactly when the selection meets its supplier set. The minimal
coalitions are therefore the inclusion-minimal sets meeting every
premise’s supplier set.

The experiment leaves the registered calculus intact. Under its
existing rules the speakers at the outset can already divide the
premises of a proof between them, since each is free to grant just
part of what a document supplies. How much must they disclose for a
listener to recover the pooled answer?

## The smallest report for arbitrary pooling

A full account of each speaker’s private grants would suffice, but
some differences between accounts can never affect the answer,
whatever a partner contributes. Let $v$ return the verdict or vector
of verdicts of interest. Two private sets of grants $A$ and $B$ are
equivalent when every possible partner $X$ gets the same result
from either.

$$
A \sim B \quad\Longleftrightarrow\quad
\forall X,\;v(A\cup X)=v(B\cup X).
$$

With $X$ empty we recover the present verdict. Replacing $X$ by
$Y\cup X$ shows that adding $Y$ to both states preserves equivalence.
By commutativity we can replace either partner by an equivalent
one, so the classes have a well-defined join
$[A]\vee[B]=[A\cup B]$. Each speaker need report only a class.

Could a speaker say less? In a deterministic protocol with one
simultaneous message per speaker, the decoder sees the same pair of
messages for $A$ and $B$ whenever the speaker reports them alike
and the partner’s state stays fixed. For the decoder to be correct,
the two rows of answers must therefore agree in every column as the
partner ranges over all possible states. Each speaker’s partition
refines the partition into classes, even if the two voices use
different encoders. [Agda](../../agda/Contextual.agda) checks
equivalence, replacement and this lower bound using laws on
observations. Interaction and restricted partner choices change
the problem.

### Constructing the classes without a table of partners

For a monotone sign we can describe a class by what a partner could
still supply to complete a proof. Let $M$ be the family of minimal
grant sets that prove the sign. No member properly contains another,
so they form an antichain. Removing the grants already in $A$ from
each member may leave some requests larger than necessary. We keep
only the minimal ones.

$$
R(A)=\min_{\subseteq}\{m\setminus A:m\in M\}.
$$

A partner succeeds precisely when its grants contain one of the
remaining requests. Conversely, the minimal elements of the upward-closed
set of successful partners recover the requests themselves. Hence two
different antichains must disagree about some partner. Equality of
the residual antichains, one per observed sign, is exactly contextual
equivalence.

An empty family means no partner can succeed, whereas a family
containing the empty set means the sign is already established.
Since subtraction preserves inclusion, we can update a report by
removing further grants from the requests and minimizing again.

[The implementation](../../casaubon/theory.py) propagates minimal
supports to a fixed point. Even with cycles the upward closures grow
monotonically in a finite powerset, so the calculation terminates,
though the antichains can be exponentially large. The independent
test compares the resulting classes with all rows of the actual
verdict table.

For the [Marian title](minimal-pool.md) we allow five private grants.
C stands for the child’s human birth and I for the identity of the
child with the Word. D and W stand for the Word’s divinity and human
birth respectively, and N for a denial of the title. The minimal
positive supports are CID and WD, the negative support N.

Our opening speakers hold C and D respectively. A partner offering
ID completes CID for the first but leaves the second without either
route to the title. How many such distinctions must a report preserve
if the examiner can also ask about the premises?

| Observable questions on the 32 private states | Smallest message alphabet |
| --- | ---: |
| Title alone | 16 |
| Title and the child’s birth | 20 |
| Title, the child’s birth and identity | 28 |

For the title alone, W can replace CI in any pool. Either leaves
only D outstanding for the affirmation. Asking about C separates
these two reports and raises the number of classes from 16 to 20.
Adding a question about I brings the number to 28, still short of 32.

The four remaining coincidences have a single explanation. Since CI
already derives W, adding W to CI can make no difference even with
all three questions. The four choices of whether to include D and
whether to include N give four such pairs. The 28 classes distinguish
every different closure of the private grants.

Here we have changed what the examiner asks while keeping the
interpretation of each grant fixed. With Augustine and Florence the
difficulty lay further back. To separate the two predictors of the
denial of two principles we had to reconsider what the passage
supplied in the first place.

## When a convention must travel between texts

The [procession study](../studies/13-procession.md) distinguishes
**two propositions** easily run together in reading Augustine. One
counts a single principle relative to the Spirit. The other identifies
Father and Son together as the Spirit’s origin.

What the narrow reading withholds differs from one passage to the
other. In Augustine it keeps the count but leaves aside the
identification of the participants drawn from the surrounding
argument. In the Quicumque it takes the two complements distributively,
retaining the named contributors while leaving their joint mode open.

The collective reading admits the identification in Augustine and
takes the creed’s pair of contributors as a joint source. Even if we
accept this disputed strengthening of the creed, joint origin by
itself supplies no numerical count. Comparing the two propositions
under both policies takes us beyond the seven registered phrases.

| Passage | Narrow policy | Collective policy |
| --- | --- | --- |
| Augustine, *unum principium* | Count supported, joint origin open | Both supported |
| Quicumque, *a Patre et Filio* | Both open | Joint origin supported, count open |

Each row permits a tie, but the ties have opposite grounds. Augustine
supports both propositions on the collective reading, whereas the
creed leaves both open on the narrow reading. An editor free to
switch policies between texts can thus make the propositions
indistinguishable on each text. No column permits both ties. If we
read both passages under the narrow policy, Augustine distinguishes
the propositions. Under the collective policy the creed does.

Requiring one policy is itself an editorial hypothesis. The passages
need share neither author nor genre. The comparison instantiates the
[abstract example](../../agda/Observations.agda) without changing
the case registry. Here two passages suffice to expose the cost of
a common convention. Once we add a constraint on how to count, the
difficulty can escape every comparison in pairs.

### An obstruction that every pair misses

Suppose we count contributors and principles in the same respect
of procession, allowing only one or two for each count. The creed
names two contributors and Augustine supplies one principle. The two
passages are compatible until an editor requires us to count as
many principles as contributors.

With the creed alone the editor can meet this requirement by counting
two principles. With Augustine alone the editor can meet it by counting
one contributor. Each pair of constraints admits an answer precisely
because the editor can choose differently in the two comparisons.

Formally, each local choice is a row assigning values to some of
the named variables. Restriction forgets variables, and rows that
agree on their overlaps glue by union. The difficulty arises with
**families** of possible rows. A row chosen from one family to meet
a second may fail to meet a third. Here neither of the editor’s rows
satisfies both texts. The [natural join and deletion test](../../casaubon/theory.py)
return the three constraints as an inclusion-minimal obstruction.

Allowing two contributors to constitute one principle restores
compatibility. The conflict thus depends both on counting in a common
respect and on the editor’s criterion of identity. To assess that
criterion we need to say what makes two eligible bearers count as one.

## What does the numeral count?

In both proposed counts the eligible bearers are Father and Son.
We count principles relative to the Spirit in eternal procession.
Together these choices fix a [count frame](../../casaubon/counting.py),
which specifies a finite set of eligible bearers of a common sort,
the axis of the count, the person relative to whom the claim is made
and the respect in which it holds.

What varies is the partition of the domain. Distinguishing the persons
gives two classes, while a stipulated common operation gives one.
Neither partition follows merely from the presence of two names.

~~~python
from casaubon.counting import Count, CountFrame
from casaubon.terms import Term

f, s, h = map(Term, ("father", "word", "spirit"))
frame = CountFrame(Term("principles"), h, "eternal procession", {f, s})
persons = Count(frame, [{f}, {s}])
operation = Count(frame, [{f, s}])
assert persons.refines(operation)
assert persons.certifies([f, s]) and operation.certifies([s])
~~~

The Son alone can represent the single class under the criterion of
common operation. Under the personal criterion the same choice leaves
the Father unrepresented. A certificate must cover the eligible domain
and distinguish its representatives pairwise.

On a fixed frame a refinement induces an injection from coarse classes
into fine classes. For each coarse representative,
[Counting.agda](../../agda/Counting.agda) uses coverage to find the
fine class that contains it, constructing the injection without a
quotient type. A change from eternal procession to temporal mission
would change the frame itself, so the Python comparison rejects it.

The prototype leaves the original count predicate intact. The two
names in the creed still supply no count of principles on their own.

Of the two speakers who left the Marian title open, only one could
supply the premise their interlocutor lacked. With whole documents
the separate answers sufficed to predict the pooled verdict, yet
even witnesses who agreed on the title could lose it by keeping
only the grants they shared.

In Augustine and Florence the shared grants still leave us with two
equally good predictors of the denial of two principles. The narrower
reading of Augustine lets us see which premise does the work. Even
when we withhold the identification of Father and Son together as
the Spirit’s origin, the denial survives. The count alone warrants
it. Which criterion of identity the passage supports remains a
historical question.

**Reproduction**

The finite checks and the Agda proof check run from the repository root.

~~~sh
python3.12 -B -m unittest tests.test_structures tests.test_presentations tests.test_grounds_retained
(cd agda && agda --no-libraries All.agda)
~~~
