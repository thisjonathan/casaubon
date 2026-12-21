# When does an answer contain enough information to be shared?

[Research](README.md) · [Finite calculations](../../casaubon/theory.py) · [Independent checks](../../tests/test_structures.py)

Whom did Mary bear? The argument for calling her *Theotokos* turns
on identifying her child with the Word. A speaker who grants only
the child’s human birth and one who grants only the Word’s divinity
both leave the title open. Suppose their interlocutor identifies
the child with the Word and grants the Word’s divinity. The first
speaker can supply what the argument still needs. The second can
only repeat what the interlocutor already grants.

Yet when the speakers bring **whole documents** to the discussion,
their separate answers suffice to compute every pooled answer in
this collection. Each affirmation or denial that follows from the
combined premises already follows from a single member of the pool.
The distribution of proofs among the witnesses explains why. It also
helps us see how witnesses can agree on a conclusion and still lack
the means to prove it from the premises they share.

By a document we mean a fragment as read here. It contributes the
premises an editor grants on the strength of selected passages.
Its **closure** comprises those grants and all their signed consequences.
In studying [minimal supports](hidden-bridges.md) and
[pooling](minimal-pool.md) we ask which inputs suffice to put a
conclusion in that closure.

An **observation** records only what the reader asks of the closure.
The speakers who give the same answer about the title would answer
differently about the child’s birth. Equality of observations thus
governs [indistinguishability](silent-pairs.md), the choice of
[witnesses](witnesses.md) and the choice of [questions](minimal-questions.md).
Distances between vectors of observations govern
[error correction](error-correction.md).

Behind each answer lies an **assignment** of a reading to a passage.
The [robustness](observations.md) of a distinction depends on which
combinations of readings we admit. As we shall see with Augustine and
the creed, requiring one convention across texts can change what a
reader can distinguish even when the local options stay the same.

## One theorem about all selections

Suppose every document that establishes the Word’s human birth also
proves the Marian title. A pool that draws the birth from one of these
documents gains nothing further for the title by drawing the Word’s
divinity from another. But the birth may itself be inferred. To follow
the argument back to the direct grants, we need a test that works at
every step.

Let $D_d$ be the direct grants of document $d$ and $C$ the least closure
under finitary positive Horn rules on signed atoms. Each rule takes a
list of premises to a conclusion, its head. An explicit denial is an
atom in its own right. Failure to prove an affirmation supplies no
denial. Write $W(p)$ for the set of documents that prove $p$ individually,
whether by direct grant or by inference. For a finite corpus the
following are equivalent.

1. For every selection $S$, even the empty one,
   $C(\bigcup_{d\in S}D_d)=\bigcup_{d\in S}C(D_d)$.
2. Every rule with head $q$ has a premise $p$ with $W(p)\subseteq W(q)$.
3. For every signed query each party can report one bit, whether its
   own selection proves the sign. The pooled bit is their disjunction
   and the empty selection reports zero.

For **2 ⇒ 1**, suppose all the premises of a rule occur in the union
of the individual closures. Some document in the selection supplies
the premise singled out by 2, so that very document supplies the head.
The union is therefore closed. Since it contains the pooled grants,
it contains their least closure, and monotonicity gives the reverse
inclusion.

For **1 ⇒ 2**, failure of the inclusion test tells us how to assemble
a counterexample. For each premise we can choose a supplier outside
$W(q)$. Together they prove $q$, although none does so individually.
An unconditional rule already gives a counterexample with the empty
pool. Neither argument uses acyclicity.

Regrouping the union by speaker gives **1 ⇒ 3**. Conversely, starting
with the empty selection and adding one document at a time gives
**3 ⇒ 1**. For the full verdict we apply OR to each of the two signs
separately. A pool can therefore answer BOTH when one party affirms
and the other denies. Each sign still has its own individual witness.

[Closure.agda](../../agda/Closure.agda) proves the implications between
1 and 2 for finite rule bodies and arbitrary selections. Necessity
requires a test that either proves an inclusion or exhibits a document
that violates it. Finite decidable tables provide such a test. The proof
assumes no correspondence with the Python interpreter, so the question
of which premises satisfy 2 in this collection falls to a separate
calculation.

### What explains the 177 singleton supports?

The [audit](../../casaubon/theory.py) indexes suppliers from the 22
individual closures. Of 61 rules, **36** pass because some premise
has no supplier at all. Gregory’s conditional, for instance, requires
a denial of mind. An empty set of suppliers is included in every
$W(q)$. Another **20** rules have a single, witnessed premise, so each
supplier can apply the rule unaided. That leaves **five** rules for
which the distribution of the premises might make a difference.

| Rule | A premise whose every supplier establishes the head | Suppliers |
| --- | --- | --- |
| Birth | The child’s human birth | 431, 451 |
| Passion | The child’s human suffering | 431 |
| Union | Denial of division | 451, 553, 2014 |
| Marian title | The Word’s human birth | 431, 451, 553, 1994 |
| Honour | Representation of the Word | 787 |

The first and fourth rows trace successive steps in the argument for
the title. Both 431 and 451 establish the child’s human birth, and
each can also attribute that birth to the Word. At the next step the
circle of witnesses widens. All four documents that establish the Word’s
human birth prove the title, including 553 and 1994. The birth alone
would still leave the argument short of a premise. What matters is the
**distribution** of proofs. A supplier may have the other premises or
even an independent proof of the head.

The [177 supports](hidden-bridges.md) count document–sign pairs,
including inferred signs. By the theorem, any successful selection
already contains a successful singleton, so no larger support can be
minimal. Whether a writer intended a self-contained argument remains
undecided. Indeed, the table records who can reach each conclusion
without saying how much of the argument the witnesses have in common.

### When can a single grant predict every pooled and shared answer?

A comparison of conclusions retains the Marian title wherever both
documents prove it. The [common ground study](common-ground.md) asks
what survives if we first discard every direct premise the speakers
do not share. Since proofs of the same conclusion may depend on
different premises, the order of these operations matters.

Suppose we alternate pooling and retaining shared grants as often as
we like. For a fixed sign $q$, when do OR for pooling and AND for
sharing give the right answer from the individual answers alone?
For a finite collection, **two tests decide every expression**.
Writing $W$ for the documents whose closures include $q$, we take the
grants common to all its suppliers and pool the grants of all the
remaining documents.

$$
L=\bigcap_{d\in W} D_d,\qquad U=\bigcup_{d\notin W}D_d.
$$

1. If $W$ is nonempty, $L$ must prove $q$.
2. $U$ must fail to prove $q$.

If either test fails, the expression in that test is itself a
counterexample. AND predicts success for the intersection of all
suppliers, provided there are any. OR predicts failure for the pool
of all nonsuppliers, even when that pool is empty. We allow only
nonempty intersections. For an affirmative $q$, silence and denial
alone both put a document outside $W$. A document that also affirms
$q$ belongs to $W$. The denial has its own test.

Why do these extremes suffice? Wherever the initial answer is true,
every grant in $L$ is present. Union preserves that implication because
one true input suffices, and intersection preserves it because both
inputs must be true. Dually, wherever the answer is false, the grants
lie within $U$. For a union to give a false prediction both inputs must
do so, while an intersection with a false prediction lies inside
at least one input with a false prediction. Thus the grants
of any expression with a true prediction contain $L$, and those of
any expression with a false prediction lie within $U$.

Monotonicity now carries success up from $L$ and failure down from $U$.
If there are no suppliers, every expression lies within $U$ and only
the second test matters. The argument works for **any monotone query**,
even if other signs fail the union test.
[Agreement.exact](../../agda/Closure.agda) proves the bounds and
sufficiency given decidable individual answers and both extremal tests.

For a sign that occurs and passes both tests, we can say more.
If $L$ were contained in $U$, the proof from $L$ would carry over to
$U$. Hence some grant belongs to $L$ and lies outside $U$. Every such
grant occurs directly in exactly the documents that prove $q$. Since
membership itself follows OR and AND under union and intersection,
the presence of **any one** of these grants predicts the answer on
every expression. It need not entail $q$ on its own.

Of the **65 distinct signs** reachable in the pooled collection, 60
pass both tests. For 41 the sign itself serves as a direct grant with
the required distribution. For 19 a different grant does the work.
The five exceptions all pass the union test but fail on common ground.
They concern the Word’s human birth, the Marian title, human suffering,
procession from the Father and procession from the Son. Although every
witness to the Word’s human birth proves the title, the direct grants
common to all witnesses to the title do not suffice to prove it.

The distinction between prediction and proof comes into sharpest focus
in [Augustine and Florence](../studies/13-procession.md). Both the
count of one principle and the joint origin of the Spirit predict the
denial of two principles. No union or intersection of the 22 fragments,
however often we combine the operations before taking closure, separates
the two predictors. Yet the count alone derives the denial, while joint
origin alone leaves the question open. The narrower reading of Augustine
below withholds joint origin and keeps the count. An editorial choice
can separate what every recombination of the documents leaves together.

The [finite test](../../casaubon/theory.py) identifies the candidate
grants in $L\setminus U$ for each supplied sign. As an
[independent check](../../tests/test_structures.py), small collections
of pairs of input sets and answer bits were closed under both operations
until no new values appeared. These comparisons hold the rules fixed.
Changing an inference raises a further difficulty even if we know
every consequence of each individual document.

### A rule invisible on every individual document

The [Spirit clause](../studies/03-constantinople.md) of 381 associates
the Spirit with Father and Son in worship. The mapping of the letter
of 382 denies that the Spirit is created, and the
[Quicumque](../studies/13-procession.md) also says *nec creatus*.
A reader might argue that an uncreated recipient of the worship
shared with the Father belongs to the same divine essence. The
argument would license this **experimental editorial rule**.

~~~text
coworship(spirit), !created(spirit)  →  sameessence(spirit,father)
~~~

Another reader might accept both the liturgical description and the
denial of creaturehood while asking for a further premise about the
unity of divine essence. None of the three fragments supplies the rule
as a quotation. How far would comparing their consequences take us
towards detecting which inference an editor allowed?

In the experiment **all 22 individual closures stay exactly the same**.
Only 381 supplies the first premise, while only 382 and Quicumque supply
the second. No document proves the head. Precisely the separation that
hides the rule from a reader of individual documents makes it decisive
in a pool. Neither premise passes the inclusion test, and the only
minimal coalitions are **381 with 382** and **381 with Quicumque**.
An independent check of all 231 pairs confirms the two changes.

Every larger successful selection must contain one of those pairs.
More generally, suppose the old calculus satisfies 1 and the head of
a single added rule is fresh and unused. Any proof of the head must
use the new rule. By 1 each old premise is available exactly when
the selection meets its supplier set. The minimal coalitions are
therefore the inclusion-minimal sets meeting every premise’s supplier
set. The experiment leaves the registered calculus fixed. It shows
how an editorial inference alone could make the separate answers
insufficient.

The speakers at the outset present the same difficulty under the
existing rules. They are free to grant just part of what a document
supplies. To say how much they must disclose we need to know what a
partner could do with the part each has kept.

## The smallest report for arbitrary pooling

A speaker might report every private grant. Some differences between
reports, however, can never affect the answer, whatever the other
speaker contributes. Let $v$ return the verdict or vector of verdicts
of interest. Two private sets of grants $A$ and $B$ are equivalent
when every possible partner $X$ gets the same result from either.

$$
A \sim B \quad\Longleftrightarrow\quad
\forall X,\;v(A\cup X)=v(B\cup X).
$$

Taking $X$ empty recovers the present verdict. The force of the
definition lies in the other contexts. Replacing $X$ by $Y\cup X$
shows that adding $Y$ to both states preserves equivalence. By
commutativity we can replace either partner by an equivalent one,
so the classes have a well-defined join $[A]\vee[B]=[A\cup B]$.
Each speaker can simply report a class.

A correct deterministic protocol cannot merge two different classes.
If a speaker reports the same message for $A$ and $B$, the decoder
must give the same answer whenever the partner’s state is held fixed.
As the partner ranges over all possible states, the answers must
agree in every column of the table. Thus each speaker’s
partition refines the partition into classes, even when the two voices
use different encoders. [Agda](../../agda/Contextual.agda) checks
equivalence, replacement and the lower bound using laws on observations.
The bound assumes one simultaneous message per speaker. Interaction
and restricted partner choices change the problem.

### Constructing the classes without a table of partners

For a monotone sign, it suffices to record what a partner could still
supply to complete a proof. Let $M$ be the family of minimal grant sets
that prove the sign. These form an antichain, since no member properly
contains another. After receiving $A$ we can strike out what we have
already received and keep only the minimal outstanding requests.

$$
R(A)=\min_{\subseteq}\{m\setminus A:m\in M\}.
$$

A partner succeeds precisely when its grants contain one of those
requests. The successful partners form an upward-closed set whose
minimal elements recover the requests themselves. Different antichains
therefore distinguish some partner, and equality of the residual
antichains, one per observed sign, is exactly contextual equivalence.
An empty family means success is impossible. A family containing the
empty set means the sign is already established. As subtraction
preserves inclusion, we can update a report by removing further grants
from the requests and minimizing again.

[The implementation](../../casaubon/theory.py) propagates minimal
supports to a fixed point. Even with cycles this terminates because
the upward closures grow monotonically in a finite powerset, though
the antichains can be exponentially large. The independent test
compares the resulting classes with all rows of the actual verdict
table.

For the [Marian title](minimal-pool.md), C is the child’s human birth,
I the identity of the child with the Word, D the Word’s divinity,
W the Word’s human birth and N a denial of the title. The positive
supports are CID and WD, and the negative support is N. The opening
speakers hold C and D respectively. A partner offering ID completes CID for
the first and leaves the second without either route to the title.
The table shows how much more the speakers must disclose as the
examiner asks about the premises too.

| Observable questions on the 32 private states | Smallest message alphabet |
| --- | ---: |
| Title alone | 16 |
| Title and the child’s birth | 20 |
| Title, the child’s birth and identity | 28 |

For the title alone, W can replace CI in any pool. Either leaves
only D to be supplied for the affirmation. A question about C
separates these reports and raises the number of classes from 16
to 20. Adding a question about I brings the number to 28, still
short of 32. Even with all three questions, adding W to CI can
never matter because CI already derives W. The four choices of D
and N give four such pairs. The 28 classes distinguish every
different closure of the private grants.

Here we have varied the questions while keeping the interpretation
of each grant fixed. In the example of Augustine and Florence we
encountered a different limit. To tell the two predictors apart we
had to reconsider what the passage supplied in the first place.

## When a convention must travel between texts

The [procession study](../studies/13-procession.md) distinguishes
**two propositions** easily run together in reading Augustine. One
counts a single principle relative to the Spirit. The other identifies
Father and Son together as the Spirit’s origin.

The narrow reading of Augustine keeps the count while withholding
the identification of the participants drawn from the surrounding
argument. In the Quicumque the narrow reading takes the two
complements distributively, retaining the named contributors while
leaving their joint mode open.

A collective reading admits the identification in Augustine and takes
the creed’s pair of contributors as a joint source. This last step is
a disputed strengthening. Even if admitted, it supplies no numerical
count by itself. Comparing the two propositions under both policies
takes us beyond the seven registered phrases.

| Passage | Narrow policy | Collective policy |
| --- | --- | --- |
| Augustine, *unum principium* | Count supported, joint origin open | Both supported |
| Quicumque, *a Patre et Filio* | Both open | Joint origin supported, count open |

Each row permits a tie, but the ties have opposite grounds. In
Augustine the collective reading supports both propositions. In the
creed the narrow reading leaves both open. A reader free to change
policy between texts can thus make the two propositions indistinguishable
on each text. No column permits both ties. Requiring one policy makes
the distinction visible whichever policy we choose.

That requirement is itself an editorial hypothesis. The passages need
share neither author nor genre. The comparison instantiates the
[abstract example](../../agda/Observations.agda) without changing
the case registry. Here two passages suffice to expose the cost of
a common convention. With more constraints the difficulty can escape
every comparison in pairs.

### An obstruction that every pair misses

Suppose we count contributors and principles in the same respect
of procession, allowing only one or two for each count. The creed
names two contributors, Augustine supplies one principle, and an
editor proposes to count as many principles as contributors. The passages
taken together allow two contributors and one principle. Paired with
the creed alone, the editor’s criterion yields two principles. Paired
with Augustine alone, it yields one contributor. Each pair admits an
answer because the editor can use a different count in the two
comparisons.

Formally, a local choice is a partial assignment of values to named
variables. Restriction forgets variables, and rows agreeing on their
overlaps glue by union. With **families** of possible rows, however,
the row chosen from one family to meet a second may fail to meet a
third. Here no single row of the editor’s family satisfies both texts.
The [natural join and deletion test](../../casaubon/theory.py) return
these three constraints as an inclusion-minimal obstruction.

Allowing two contributors to constitute one principle restores
compatibility. The conflict therefore depends on the common respect
and on the editor’s criterion of identity. To assess the latter we
need to specify what makes two eligible bearers count as one.

## What does the numeral count?

Father and Son remain the eligible bearers in both proposed counts.
A [count frame](../../casaubon/counting.py) specifies a finite set of
eligible bearers of a common sort, the axis of the count, the person
relative to whom the claim is made and the respect in which it holds.
Here we count principles relative to the Spirit in eternal procession.
What varies is the partition of that domain. Distinguishing the
persons gives two classes, while a stipulated common operation gives one.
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

The Son alone can represent the single class under the criterion
of common operation. Under the personal criterion that choice leaves
the Father unrepresented. A certificate must cover the eligible
domain and distinguish its representatives pairwise. On the same
frame, a refinement induces an injection from coarse classes into
fine classes. [Counting.agda](../../agda/Counting.agda) constructs
the injection using coverage, without constructing a quotient type.
A change from eternal procession to temporal mission would change
the frame itself, and the Python comparison rejects that move.

The prototype leaves the original count predicate intact. The two
names in the creed still supply no count of principles on their own.
With the Marian title we could predict what the witnesses would
prove together and still lose their conclusion by retaining only
shared grants. With Augustine and Florence even the shared grants
leave us with two equally good predictors of the denial of two
principles. Only when we consider the premises separately do we see
why the denial survives the narrower reading of Augustine. The count
alone warrants it. Which criterion of identity the passage supports
remains a historical question.

**Reproduction**

The finite checks and the Agda proof check run from the repository root.

~~~sh
python3.12 -B -m unittest tests.test_structures
(cd agda && agda --no-libraries All.agda)
~~~
