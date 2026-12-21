# When does an answer contain enough information to be shared?

[Research](README.md) · [Finite calculations](../../casaubon/theory.py) · [Independent checks](../../tests/test_structures.py)

A speaker who grants only the child’s birth and one who grants only
the Word’s divinity both leave Mary’s title open. Their replies conceal
what each can contribute. Yet when the inputs are **whole documents**,
the two signs of each reply suffice to compute every pooled reply in
this collection. What makes the difference?

Three mathematical objects recur across the studies.

* A **closure** takes grants to signed consequences. It governs
  [minimal supports](hidden-bridges.md) and [pooling](minimal-pool.md).
* An **observation** selects what a reader learns from a closure.
  Equality of observations governs [indistinguishability](silent-pairs.md),
  [witness selection](witnesses.md) and [questions](minimal-questions.md).
  Distances between observation vectors govern [error correction](error-correction.md).
* An **assignment** chooses how a passage enters the calculation.
  Admissible combinations govern [robustness](observations.md).
  Requiring one convention across passages can change the answer
  even when the local options stay the same.

## One theorem about all selections

Let $C$ be least closure under finitary positive Horn rules on signed
atoms. A denial acts as another atom. Document $d$ supplies $D_d$.
Write $W(p)$ for the documents that prove $p$ individually. The
following are equivalent for a finite corpus.

1. For every selection $S$, even the empty one,
   $C(\bigcup_{d\in S}D_d)=\bigcup_{d\in S}C(D_d)$.
2. Every rule with head $q$ has a premise $p$ with $W(p)\subseteq W(q)$.
3. For every signed query each party can report one bit, whether its
   own selection proves the sign. The pooled bit is their disjunction
   and the empty selection reports zero.

For **2 ⇒ 1**, consider a rule enabled in a union of individual closures.
One of those closures supplies the indicated premise, so it supplies the
head too. The union is closed and contains the grants. Monotonicity gives
the reverse inclusion. For **1 ⇒ 2**, suppose a rule fails the test.
For each premise choose a supplier outside $W(q)$. Their pool proves
the head and no individual supplier does. An unconditional rule fails
with the empty pool. Neither argument uses acyclicity.

**1 ⇒ 3** follows by regrouping the union. **3 ⇒ 1** follows by adding
one document at a time. For two signs the operation is coordinatewise
OR. Combining an affirmation with a denial can still produce BOTH.

[Closure.agda](../../agda/Closure.agda) proves the first two directions
for finite rule bodies and arbitrary selections. Necessity takes a test
that either proves an inclusion or exhibits a counterexample document.
Finite decidable tables give exactly that test. The proof assumes no
correspondence with the Python interpreter.

### What explains the 177 singleton supports?

The [audit](../../casaubon/theory.py) computes 22 closures, indexes
suppliers and checks inclusions. Of 61 rules, **36** have an unwitnessed
premise, including Gregory’s conditional with a denial of mind.
Another **20** are applicable unary rules. Only **five** require
a substantive check of joint availability.

| Rule | A premise whose every supplier establishes the head | Suppliers |
| --- | --- | --- |
| Birth | The child’s human birth | 431, 451 |
| Passion | The child’s human suffering | 431 |
| Union | Denial of division | 451, 553, 2014 |
| Marian title | The Word’s human birth | 431, 451, 553, 1994 |
| Honour | Representation of the Word | 787 |

That premise need not entail the head by itself. A document can supply
other premises or have an independent proof of the head. The test
concerns the **distribution** of proofs. The [177 supports](hidden-bridges.md)
count document–sign pairs, including inferred signs. The theorem explains
why there is no larger minimal support. It cannot decide whether a writer
intended a self-contained argument.

### When can a single grant predict every pooled and shared answer?

The [common ground study](common-ground.md) asks what happens when
two speakers retain only their shared premises. Suppose we alternate
that operation with pooling as often as we like. For a fixed sign $q$,
can we compute the answer by applying AND and OR to the individual
documents’ answers, without replaying any proofs?

For a finite collection, **two tests decide every expression**. Let
$W$ contain the documents whose closures include $q$. Form

$$
L=\bigcap_{d\in W} D_d,\qquad U=\bigcup_{d\notin W}D_d.
$$

1. If $W$ is nonempty, $L$ must prove $q$.
2. $U$ must fail to prove $q$.

Each failed test gives a counterexample expression. We allow the empty
pool and only nonempty intersections. The tests use direct grants
throughout. Silence and explicit denial of $q$ both put a document
outside $W$ for this one sign. The opposite sign has its own test.

For sufficiency, take any expression of unions and intersections of
the grant sets. If its Boolean answer is true, the resulting grants
contain $L$. Every grant common to the suppliers starts present wherever
the answer starts true, and both operations preserve this implication.
If the answer is false, the resulting grants are contained in $U$.
Every grant absent from $U$ starts present only where the answer starts
true. Monotonicity of consequence now gives the correct verdict in
both cases. If there are no suppliers every expression is bounded
above by $U$. The proof works for **any monotone query**, even when
the surrounding calculus fails the union test on other signs.
[Agreement.exact](../../agda/Closure.agda) proves the two bounds and
sufficiency for a query with decidable individual answers and both
extremal tests satisfied.

There is a stronger consequence for a sign that occurs. Since $L$
proves it and $U$ does not, some grant belongs to $L$ and lies outside
$U$. Every such grant has exactly the supplier pattern of $q$. Membership
of **any one** of them gives the right answer on every expression.
The grant need not entail the conclusion on its own.

Of the **65 distinct signs** reachable in the pooled collection, 60
pass both tests. For 41 the sign itself is a matching direct grant.
For 19 the prediction uses a different grant. Five fail on common
ground, the Word’s human birth, the Marian title, human suffering and
procession from the Father and from the Son. All five pass the union
test. Those are precisely the places where a general theory of pooled
answers needs a further qualification for shared premises in this corpus.

In [Augustine and Florence](../studies/13-procession.md), both the
one-principle count and joint origin predict the denial of two principles.
Even closing **every** union and intersection of these 22 fragments
cannot distinguish the two predictors. Yet the count alone derives
the denial and joint origin alone leaves it open. The narrow reading
of Augustine below separates them by withholding joint origin. Varying
the editorial mapping can reveal something that no recombination of
the original documents can show.

The [finite test](../../casaubon/theory.py) returns the grants in
$L\setminus U$ for each supplied sign. The [independent check](../../tests/test_structures.py)
also closes small collections of input sets and answer bits under both
operations until no new expression values occur.

### A rule invisible on every individual document

The [Spirit clause](../studies/03-constantinople.md) associates the Spirit
with Father and Son in worship. The mapping of 382 denies that the Spirit
is created. The [Quicumque](../studies/13-procession.md) also says
*nec creatus*. Consider this **experimental editorial rule**.

~~~text
coworship(spirit), !created(spirit)  →  sameessence(spirit,father)
~~~

A rationale is that an uncreated recipient of the worship shared with
the Father belongs to the same divine essence. A rival reader can accept
the liturgical description and the denial of creaturehood while asking
for a further premise about the unity of divine essence. None of these
three fragments supplies this rule as a quotation.

In the experiment **all 22 individual closures stay exactly the same**.
The first premise has one supplier, 381. The second has two, 382 and
Quicumque. No document proves the head. The only minimal coalitions
for it are therefore **381 with 382** and **381 with Quicumque**.
Every larger successful selection contains one of those pairs. The
test independently checks all 231 pairs. The registered calculus stays
fixed. An editorial inference alone can produce the interaction the
earlier survey failed to find.

More generally, if the old calculus satisfies 1 and the new head is
fresh and unused, the minimal coalitions for one added rule are exactly
the inclusion-minimal sets meeting every premise’s supplier set. The
only proof of the head must use the new rule, and the old premises
are available exactly when the selection meets those sets.

## The smallest report for arbitrary pooling

Let $v$ return the verdict or vector of verdicts of interest. Two
private states are equivalent when

$$
A \sim B \quad\Longleftrightarrow\quad
\forall X,\;v(A\cup X)=v(B\cup X).
$$

The empty context recovers the present verdict. Replacing $X$ by
$Y\cup X$ proves stability under adding $Y$. Commutativity gives
stability in both arguments. The classes have a well-defined join
$[A]\vee[B]=[A\cup B]$. Sending a class suffices. Conversely, if a
deterministic encoder gives $A$ and $B$ the same message, holding each
possible partner fixed forces equal answers in every column. Its
partition refines this one, even with different encoders at the two
voices. [Agda](../../agda/Contextual.agda) checks equivalence,
replacement and the lower bound using laws on observations.
This bound assumes one simultaneous message per speaker. Interaction
and restricted partner choices change the problem.

### Constructing the classes without a table of partners

For a monotone sign let $M$ be the antichain of minimal grant sets
that prove it. After receiving $A$, the remaining requests are

$$
R(A)=\min_{\subseteq}\{m\setminus A:m\in M\}.
$$

An additional context succeeds precisely when it contains one of those
requests. Two different antichains define different upward-closed sets
because each is the set of minimal elements of its upward closure.
Thus equality of residual antichains, one per observed sign, is
exactly contextual equivalence. An empty family means impossible.
A family containing the empty set means already established. Removing
more grants from the requests and minimizing again computes the next
state, since subtraction preserves inclusion.

[The implementation](../../casaubon/theory.py) propagates minimal
supports to a fixed point, allowing cycles. The upward closures grow
monotonically in a finite powerset. Antichains can still be exponentially
large. The independent test compares equivalence classes directly
against all rows of the actual verdict table.

For the [Marian title](minimal-pool.md), C is the child’s birth, I the
identity, D divinity, W the Word’s birth and N a denial of the title.
The positive supports are CID and WD. The negative support is N.
What remains invisible when the examiner asks about a premise too?

| Observable questions on the 32 private states | Smallest message alphabet |
| --- | ---: |
| Title alone | 16 |
| Title and the child’s birth | 20 |
| Title, the child’s birth and identity | 28 |

W alone can replace CI for the title. Asking about C distinguishes
those reports. Even with all three questions, adding W to CI can never
matter. CI already derives W. The four choices of D and N give four
such pairs. These 28 classes already distinguish every different
closure of the private grants.

## When a convention must travel between texts

The [procession study](../studies/13-procession.md) separates a count
of one principle from joint origin. Compare these **two propositions**
on each text. This extends beyond the seven registered phrases.

| Passage | Narrow policy | Collective policy |
| --- | --- | --- |
| Augustine, *unum principium* | Count supported, joint origin open | Both supported |
| Quicumque, *a Patre et Filio* | Both open | Joint origin supported, count open |

The narrow policy keeps the count in Augustine and the named contributors
in the creed. The collective policy admits the editorial identification
of the participants in Augustine and treats the creed’s pair of
contributors as a joint source. The latter is a disputed strengthening.
It supplies no numerical count by itself. Requiring a single policy is
also an editorial hypothesis. The passages need not share an author or genre.

Each row permits a tie. No column permits both ties. A reader free to
change policy between texts can make the readings indistinguishable.
A reader committed to either uniform policy cannot. This instantiates
the [abstract example](../../agda/Observations.agda) without changing
the case registry.

### An obstruction that every pair misses

A local choice is a partial assignment of values to named variables.
Restriction forgets variables. Compatible rows agree on overlaps and
glue by union. With **families** of possible rows, every pair of families
can admit compatible choices while the total family admits none.
Pairwise checks may use different rows of the very same family.

Take a common respect of procession and restrict both counts to one
or two. The creed names two contributors. Augustine supplies one
principle. An editor identifies the number of principles with the number
of contributors. Any two constraints are satisfiable. The three together
are impossible. Allowing two contributors to constitute one principle
restores compatibility. The [natural join and deletion test](../../casaubon/theory.py)
return an inclusion-minimal obstruction. The conflict depends on the
editor’s identity criterion and the assumption of a common respect.

## What does the numeral count?

A [count frame](../../casaubon/counting.py) specifies the axis, the
person relative to whom the claim is made, a respect, and the finite
set of eligible bearers of a common sort. A partition specifies when
two eligible bearers count as one. The personal partition of Father
and Son has two classes. A stipulated common operation has one. Neither
partition is inferred merely from the presence of two names.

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

A certificate chooses representatives, covers the eligible domain and
distinguishes the representatives pairwise. A refinement on the same
frame induces an injection from coarse classes into fine classes.
[Counting.agda](../../agda/Counting.agda) constructs it using coverage,
without constructing a quotient type. Changing the respect to temporal
mission changes the frame. The Python comparison rejects that move.
The prototype leaves the original count predicate intact. The evidence
for selecting a partition remains a historical question.

~~~sh
python3.12 -B -m unittest tests.test_structures
(cd agda && agda --no-libraries All.agda)
~~~
