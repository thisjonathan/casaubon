# When does an answer contain enough information to be shared?

[Research](README.md) · [Finite calculations](../../casaubon/theory.py) · [Independent checks](../../tests/test_structures.py)

In his [Twelfth Anathema](../../sources/catalog.json#L126-L139),
Cyril of Alexandria spells out what Christians must affirm about
Christ, whom he calls the Word of God. The local translation reads
“The Word of God having suffered in flesh and been crucified in flesh.”
If crucifixion entails suffering, why would a historian need to keep
the first clause?

Consider [Gregory of Nazianzus’s Letter 101](../../sources/catalog.json#L176-L189).
Gregory calls Christ “capable of suffering in flesh.” Our
[reading of the wider letter](../../sources/12-gregory/case.json)
takes him to affirm that Christ actually suffered. We can then cite
either author directly for the event. Shorten Cyril to crucifixion
and we must infer suffering from a premise absent from Gregory’s
selected passage. If we accept only what the adjective warrants,
there was no shared assertion of the event to lose.

Call each affirmation or denial an editor takes directly from a
passage a *grant*. The grants and everything that follows from them
form the **closure**. What a historian can recover from this list
depends on what happens next. When we [pool evidence](#which-distinctions-between-presentations-matter-under-which-operations)
under fixed rules, we can use an earlier conclusion wherever we
could have repeated its proof. When we [restrict the evidence](#when-is-a-particular-comparison-safe)
to grants common to two texts, the premise that made a clause seem
dispensable may disappear. **The same list of conclusions suffices
for pooling and can fail for comparison.**

The two records of Cyril yield identical lists only because the
editor infers suffering from crucifixion. Cyril supplies both clauses
without saying whether he would let one stand for the other. For a
[reader who withholds the inference](#what-if-the-inference-itself-is-in-dispute),
the shorter fragment leaves suffering open even before comparison.
Neither the affirmation nor its denial follows under those rules.

Pooling generally calls for a fresh round of inference because one
letter might supply a premise missing from another. The
[theorem on whole documents](#one-theorem-about-all-selections)
explains why we can omit that step for the 22 fragments as read here.
Every affirmation or denial a pool yields already follows from one
member. Dividing a single letter between two speakers can undo that
result without changing a word of the letter.

## Which distinctions between presentations matter under which operations?

A *presentation* records which claims we grant directly. In the
[two presentations of Cyril’s confession](agreement-topology.md#three-witnesses-three-grounds),
let $K$ mean that the Word was crucified in the flesh and $P$ that
he suffered in the flesh. In both clauses we take “in the flesh” to
mean in his humanity. The editor accepts $K\Rightarrow P$, so the
shorter record $A=\{K\}$ and the fuller $B=\{K,P\}$ have the same
closure. Write $C$ for the operation of taking closure and $X$ for
further premises. For any closure operator,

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

For comparison on common premises we intersect the direct grants
before drawing conclusions. The answer now depends on $X$. Let
$X$ be the direct grants of Gregory’s Letter 101 under the registered
reading. They include $P$ but omit $K$. Consequently
$P\in C(B\cap X)$ while $P\notin C(A\cap X)$. The shorter record
preserves the conclusion at the cost of a particular way of sharing it.

### When is a particular comparison safe?

Fix $X$ and allow **every sign** (affirmation or denial) as a
possible direct premise. Call the comparison safe if equal closures
always give equal closures after intersection with $X$. The positive
Horn rules used here require proof of each premise to infer a single
conclusion. This gives us a local test. For each rule with premises
$U$ and conclusion $q$, check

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

Eight fragments fail as the fixed witness $X$. Each listed rule
supplies the two trial records in the necessity argument above.

| Retained grants of | Failing rules |
| --- | --- |
| 381 and John 15:26 | `jointfather`, `solefather` |
| Quicumque | `jointfather`, `jointson`, `solefather` |
| 553 and 1994 | `birth` |
| 681 | `title` |
| Cyril’s XII | `passion` |
| Gregory’s Letter 101 | `passion`, `cross`, `title` |

The other fourteen fragments are safe. A failed test need not
supply two historically attested records. The more explicit reading
of Ephesus in the [Proof experiment](../visualize.md#how-the-same-answers-can-conceal-different-premises)
lies outside the lattice generated by unions and intersections of
the selected grants. Restricting the records or questions we admit
can exclude a counterexample while leaving the test sufficient.

[Presentations.agda](../../agda/Presentations.agda) proves the pooling
law for an abstract closure operator and both directions of the test
for Horn proofs. The [finite implementation](../../casaubon/theory.py)
returns the failed rules. The [tests](../../tests/test_presentations.py)
also check every program on two signs against every pair of inputs.

### Which premises may a reader enter directly?

Gregory’s row includes `cross`, the inference that cost us a shared
assertion when we shortened Cyril. Cyril’s own XII keeps **both**
$K$ and $P$. Its row turns on `passion`, a route to the same event
through a different passage. In the [second letter](../../sources/04-ephesus/README.md),
the reading indexed by `431` identifies Mary’s child with the Word
($I$) and attributes human suffering to the child ($S$). Together
these premises yield $P$, yet neither is a direct grant of
[Anathema XII](../../sources/04-ephesus/case.json). Whether this failure
matters depends on whether a reader may offer those premises in the
first place.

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

The right side depends on $A$ only through its closure, so even
inclusion of closures survives comparison. This argument applies to
any closure operator on signs with finite $V$.

We can also reduce the result to the Agda theorem. For each $q\in V$
make a rule $M\Rightarrow q$ for every minimal support except $\{q\}$,
which direct grants already cover. One round gives $C(A)\cap V$,
since every provable input sign has a minimal support in $A$.
Idempotence prevents further additions. Closing the projection in
the original calculus recovers $C(A)$ because the projection contains
$A$ and lies in $C(A)$. The earlier test with witness $X\cap V$ now
asks whether $M\cap X$ still proves $q$, equivalently whether
$M\subseteq X$ by minimality. This reduction is a paper argument.
Simply dropping rules that mention signs outside $V$ could erase
an intermediate step.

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

For Gregory’s [Letter 101](../../sources/12-gregory/case.json) the
smaller stock already suffices to expose the difficulty. Compare
παθόντα σαρκὶ in [Cyril’s confession](../../sources/catalog.json#L126-L139)
with παθητὸν σαρκί in [Gregory’s contrast of flesh and divinity](../../sources/catalog.json#L176-L189).
The local glosses distinguish having suffered from being capable of
suffering. The wider reading of Gregory used here gives us $P$
without $K$. If we withhold $P$ from `Gregory101` on the capacity
reading, none of $K,P,I$ remains among his grants. Every comparison
then starts from empty common ground and leaves the event OPEN.
The test now succeeds because both records fall silent. That success
gives us no reason to prefer the narrower reading.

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

### Can we still tell whether the witnesses share a proof of the title?

In the [closing explanation of *Theotokos* (Mother of God)](../../sources/catalog.json#L95-L109),
Cyril denies that the Word’s divinity took its beginning from Mary.
That denial alone supplies no positive argument for the title. The
[wider reading of the second letter](../studies/04-ephesus.md#431--cyrils-second-letter-to-nestorius)
under `431`, “Cyril II, union and birth”, identifies the child with
the Word ($I$), attributes human birth from Mary to the child ($H$)
and affirms the Word’s divinity ($D$). The rule `birth` lets us
attribute the child’s human birth to the Word ($W$). Combining
$W$ with $D$ by `title` then yields *Theotokos*.

An editor might reasonably record $W$ directly on the strength of
Cyril’s attribution. The [1994 Catholic–Assyrian declaration](../../sources/04-ephesus/README.md#try-an-extra-premise)
shows why the decision matters even to a reader interested only in
the title. Its [mapping](../../sources/04-ephesus/case.json) under
`1994`, “Union and Marian titles”, grants $D$, $W$ and the title
itself, but neither $I$ nor $H$. Of the trial record $\{I,H,D\}$,
only $D$ survives comparison. The declaration’s own affirmation of
the title cannot help because the editor left it to inference in
Cyril. On the common evidence the title remains OPEN.

Adding $W$ to the trial record changes none of its conclusions.
It does give the two witnesses both premises of `title`, so their
common evidence now makes the title SUPPORTED. With [Chalcedon’s
final confession](../../sources/05-chalcedon/case.json) under `451`
the same addition makes no difference. The witnesses already share
$I,H,D$ and can follow the longer argument through birth to the
title. Direct attribution of $W$ remains a hypothetical addition to
`431`. This comparison uses the local catalog and mappings. The linked
editions were not consulted.

With $V=\{I,H,D,W\}$, the preceding test reports only $W$, lost
on $\{I,H\}$. That pair of premises already exposes a difference
about birth, but neither record in that comparison can prove the
title without $D$. We need to know which differences reach a given
**signed observation** $q$, even when $q$ itself lies outside $V$.

Fix the witness’s direct grants $X$. For any $A\subseteq V$, put
$E(A)=C(A)\cap V$. This is the greatest
eligible record with the same closure as $A$, since
$A\subseteq E(A)\subseteq C(A)$ and every record with that closure
lies in $E(A)$. Consider two families of inclusion-minimal inputs.

$$
\begin{aligned}
F_q &= \min_{\subseteq}\{A\subseteq V : q\in C(A\cap X)\},\\
G_q &= \min_{\subseteq}\{A\subseteq V : q\in C(E(A)\cap X)\}.
\end{aligned}
$$

**Equal full closures give the same answer at $q$ after comparison
exactly when $F_q=G_q$.** Indeed, invariance requires agreement
between $A$ and $E(A)$ for every $A$, since every subset of $V$
is admissible. Conversely, agreement recovers the answer from
$E(A)$ alone. Both tests are monotone on a finite powerset, so their
successful inputs coincide exactly when their minimal inputs do.
The same argument works for any monotone yes-or-no observation of
the compared closure. The whole-closure theorem requires agreement
at every sign. Its failure alone cannot settle a particular one.

To compute $F_q$ we keep the minimal supports of $q$ contained in
$X$. For $G_q$ we take each such support, replace each of its grants
by any minimal support for that grant over $V$, and minimize the
resulting unions across all choices. Indeed, a grant belongs to
$E(A)$ precisely when some support for it lies in $A$. An empty
support expands to the empty union, so an unconditional conclusion
survives even on empty common ground.

Every member of $F_q$ remains minimal in $G_q$, since success
after recovery still implies $q\in C(A)$ and no proper subset of a
direct minimal support can do that. Thus **$G_q\setminus F_q$ gives
exactly the minimal losing records**. Each such $M$ fails directly
and succeeds through its partner $E(M)$. Conversely, any record
that loses against some equal-closure partner succeeds through its
greatest partner and contains a member of $G_q$. That member cannot
lie in $F_q$, or the record would already succeed directly.

For the title, $F_q$ contains only $\{W,D\}$. Recovery adds
$\{I,H,D\}$, precisely the shorter record of the letter. Divinity
itself has the same sole support $\{D\}$ in both families. Thus
the choice about recording birth affects the common argument for
the title while leaving agreement about divinity intact.

~~~python
from casaubon.corpus import DOCS
from casaubon.theory import supports

i, h = "sameperson(child,word)", "born(child,mary,human)"
d, w = "god(word)", "born(word,mary,human)"
trial = frozenset({i, h, d})
basis = supports(trial | {w})
x = DOCS["1994"].claims
assert basis.intersection_failures(x) == {w: {frozenset({i, h})}}
assert basis.query_failures(x, "theotokos(mary)") == {trial: trial | {w}}
assert basis.query_failures(x, d) == {}
~~~

The [method](../../casaubon/theory.py) returns a mapping from each
minimal losing input to its greatest partner. An empty mapping
indicates safety for that sign. A four-way verdict requires separate
checks for affirmation and denial. With $n=|V|$, each family has
at most $2^n$ members and combining two families can examine up to
$4^n$ pairs before pruning. The search is exact and can take
exponential time and space. A policy that admits only whole passages
may exclude either trial record.

### What if only one attribution may be recorded directly?

Cyril’s argument about birth has a parallel in his account of
[suffering in §2](../../sources/04-ephesus/README.md). The same
identity that lets us attribute the child’s birth to the Word lets
us attribute the child’s suffering in the flesh ($S$) to him by
`passion`. Projecting the [two passages](../../sources/04-ephesus/case.json)
of `431` onto $V=\{I,H,D,S,W,P\}$ gives $A=\{I,H,D,S\}$. Both
attributions to the Word, birth ($W$) and suffering ($P$), follow
from $A$. Cyril’s closing denial about the origin of divinity stays
fixed in the registered reading and falls outside this projection.

Suppose an editor also records **exactly one** of those attributions
directly. This hypothetical convention admits just $A\cup\{W\}$ and
$A\cup\{P\}$. Each yields the same full closure as $A$, yet each
preserves a different common argument. Only the birth record shares
enough with `1994` to prove the title. Only the suffering record
shares the event with `Gregory101`, whose grants lack the premises of
`passion`. In each comparison the other record leaves the question
OPEN. On the narrower reading of Gregory’s adjective as capacity
alone, withholding the event from his grants would erase the second
difference while leaving the first intact.

Neither record contains the other. The greatest unrestricted partner
$A\cup\{W,P\}$ violates the convention, as does the shorter losing
record $\{I,H,D\}$ for the title. Filtering the previous answer
would lose the discrepancy. Yet if birth must always be inferred
and only the recording of suffering varies, the allowed records
are $A$ and $A\cup\{P\}$. Both leave the title OPEN against `1994`.
Here the unrestricted warning would give a false alarm.

**Endpoint criterion.** Within each class of admissible records
with equal full closure, a monotone observation is constant exactly
when **all inclusion-minimal and inclusion-maximal records in that
class give one common value**. From any record, passing to a proper
subset in the class whenever possible must end at a minimal record
by finiteness. Passing to supersets likewise reaches a maximal one.
Monotonicity places the original value between theirs. The converse
follows by restriction. Agreement must
extend across incomparable endpoints, since even two isolated records
can give different answers. An empty family offers no pair to separate,
and each singleton class is automatically safe.

For a signed question the observation is membership of $q$ in
$C(R\cap X)$, monotone in the record $R$ even for a denial. In a
class with both answers, a smallest losing record by size must be
inclusion-minimal, since every smaller subset in the class also loses.
Dually a largest winner is inclusion-maximal. This supplies actual
witnesses for the zero-bit test in the conditional response bound
below, without requiring a greatest admissible record.

~~~python
from casaubon.corpus import DOCS
from casaubon.theory import supports

w, p = "born(word,mary,human)", "suffered(word,human)"
a = frozenset({"sameperson(child,word)", "born(child,mary,human)",
               "god(word)", "suffered(child,human)"})
birth, passion = a | {w}, a | {p}
records = [birth, passion]
basis = supports(birth | passion)
x, y = DOCS["1994"].claims, DOCS["Gregory101"].claims
title = "theotokos(mary)"
assert basis.admissible_query_failures(records, x, title) == {(passion, birth)}
assert basis.admissible_query_failures(records, y, p) == {(birth, passion)}
assert not basis.admissible_query_failures([a, passion], x, title)
~~~

The method returns a frozen set of (loser, winner) pairs, one per
class with both answers. It rejects records outside $V$ with
`ValueError`, while the title illustrates a query outside $V$.
The class key $E(R)$ recovers the full closure even when the key
itself is inadmissible. After deduplication the method sorts
$m\le 2^n$ supplied records by size, breaking ties by sorted sign
names. With the basis already built, each record needs at most
$(n+1)2^n$ support containment tests for the key and observation
together. At most $\lfloor m/2\rfloor$ pairs result. The search
never adds a record to the supplied family.

### How much must accompany the conclusions?

An archive that kept the whole closure of Cyril’s letter could
still lose the distinction exposed by the declaration of 1994.
It need not preserve every editorial decision to repair that loss.
What it must retain depends on the comparisons a reader can make
and on what the reader already knows.

Fix a nonempty family of admissible presentations over a finite
vocabulary $V$, a closure $C$, questions $Q$ about membership
of signs and a family of retained
sets $\mathcal X\subseteq 2^V$. The **response row** of $A$ gives
$C(A\cap X)\cap Q$ for each $X\in\mathcal X$. Each comparison starts
afresh from $A$. For each sign $q$ the reader needs only the
inclusion-minimal sets in $\mathcal X$ on which $q$ survives.
Every successful set contains a minimal success by finiteness,
and every allowed set containing one succeeds by monotonicity.
If none succeeds the list is empty. Since the row itself identifies
these minima, the lists and the row carry exactly the same information.
The minima are relative to the offered comparisons. A witness may
bring along premises that the proof never uses.

Successive restrictions require the intersections of the sets used
along the way. To see why, consider the same four premises
$A=\{S,I,H,D\}$, adding either the Word’s suffering $P$ or
his crucifixion $K$. Both presentations occur in the documentary
lattice below. Each establishes suffering, birth and title. Retaining
$\{P,K\}$ leaves suffering alone in both, since crucifixion implies
suffering. Retaining $\{P,S,I,H,D\}$ from the original records leaves
all three answers intact, since the second record attributes the child’s
suffering to the Word through $I$. Applied in succession the tests
retain only $P$. The first record supplies it directly and the
second has lost both routes to it.

**Conditional response bound.** Given a baseline report $b(A)$
available to both encoder and reader, let $r$ be the largest number
of distinct rows among presentations with any one baseline value.
The least deterministic fixed-width supplement has
$\lceil\log_2 r\rceil$ bits. Within a single group two different
rows must receive different messages, since some test separates
them. Conversely, numbering the rows afresh within each group lets
the reader recover the row from the baseline and its number. This
allows a shared decoding table of unrestricted size. The earlier
safety question for a single sign and witness is the zero-bit case
with full closure given.

For **all** retained subsets of $V$, the row
has a useful description. For each question take its minimal supports
over the whole powerset of $V$, even if some could never be offered
as presentations. The **proof profile** records which of these
supports are contained in $A$. A sign survives a test exactly when
one of its available supports lies inside the retained set. Conversely,
retaining just a minimal support $m$ and asking its own question
detects whether $m\subseteq A$, since no proper subset succeeds.
Thus rows and profiles determine one another. With fewer tests the
profile can disclose more than the row.

The [atlas](../visualize.md#what-can-another-question-distinguish)
asks about the Word’s human suffering and birth, the Marian title
and procession from the Father and from the Son separately. These
are five positive signs. The eleven distinct minimal supports use
eleven premises in all. Projecting the direct grants of the 22
fragments onto these premises and closing under union and
intersection gives 336 presentations. All 2,048 retained sets
together distinguish 216 profiles. The atlas reaches the same
partition with three comparisons. Each row below adds one comparison
to the preceding observations, retaining the union of the named
fragments’ projected grants for that test.

| Observations added | Distinct rows | Most rows given five answers | Most rows given closure |
| --- | ---: | ---: | ---: |
| Original answers | 18 | 1 | 1 |
| 431 and Quicumque | 45 | 9 | 3 |
| 553 and Augustine5 | 144 | 56 | 9 |
| Gregory101 | 216 | 96 | 18 |

The two nines measure different losses. Given only the original
answers, the first comparison can already distinguish nine rows
within a single group. A reader who knows every signed consequence
can face that much uncertainty only after the second comparison.
The successive costs are therefore 0, 4, 6 and 7 bits given the
answers, or 0, 2, 4 and 5 given closure. At the last stage the cost
also covers every other restriction, since the profile determines
the three comparisons and they separate all 216 profiles.

What if each extra bit must say whether a particular minimal support
is present? The final costs then depend on which proofs can vary
independently.

| Report already available | Most rows in one group | Extra bits | Fixed support flags |
| --- | ---: | ---: | ---: |
| Five answers | 96 | 7 | 9 |
| Full signed closure | 18 | 5 | 5 |

The 18 groups formed by the five answers include one with 96
profiles. Seven bits can name them because the numbers can be reused
in each group. A flag for a named proof must keep its meaning
throughout. To distinguish every pair of profiles within each group,
the chosen flags must include at least one difference for each pair.

The [finite check](../../tests/test_retained_profile.py) finds seven
flags that can each be the sole difference within a group. The
remaining four occur in pairs. On these presentations $W$ always
travels with $D$, so the support $\{W\}$ for birth and $\{W,D\}$
for the title have identical flags. The same holds for $\{I,H\}$
and $\{I,H,D\}$. Each pair can be the entire difference between
two profiles with equal answers. Thus seven single flags and one
from each pair are necessary and sufficient. Starting instead with
all signed consequences of the projected grants gives 116 groups.
Only four single flags and the pair involving $W$ remain as minimal
differences. Here five flags attain the coding bound.

A complete profile tells us what remains when a reader removes
premises. Whether it also predicts what a second speaker can
[contribute](#when-can-a-partner-complete-a-proof) depends on who
can supply the parts of an argument separately. Even before we pool
anything, the response bound assumes that everyone can take the
same tests. A disputed reading can break that assumption.

### What if a reader cannot accept a test?

Cyril sees [“one kindred operation”](../../sources/_reception/command-and-touch.json#L2-L9)
in the command and the touch by which Christ raises a girl to life.
In [*Opusculum* 7, PG 91, 85C–88A](../../sources/_reception/command-and-touch.json#L67-L90),
Maximus assigns touch and voice to “his essential activity”. The
divine power of the command might suggest that the activity is
divine. Yet in [*Opusculum* 8, PG 91, 109](../../sources/_reception/command-and-touch.json#L58-L63)
Maximus assigns the utterance of sound and the movement of hands
to the flesh. A reader who takes the parallel to settle the sense
of the phrase in 7 cannot try the divine reading of that same
phrase without taking something back.

In the [comparison of three readers](../history/command-and-touch.md#can-a-third-reader-vouch-for-agreement),
A reserves judgment, B adopts the bodily reading and C accepts only
the inference that identifying one life-giving power in command and
touch settles the reference of Cyril’s singular. Their baseline is
the answer to one question in each of four works. Does the singular
designate the divine activity alone? With no further permission all
three leave this open in *Opuscula* 8 and 7 and affirm it in the
reply to Pyrrhus and *Opusculum* 9. Agreement on these answers
conceals a difference in what the readers can be asked next.

Offer the divine reading of “his essential activity” as a second
test. A and C can now identify the same divine power in both acts,
but only C infers that Cyril names it. In 7 alone the answers
diverge, OPEN for A and SUPPORTED for C. **Two messages suffice**
if the recipient knows that the test is admissible. Give A and B
one message and C the other. On the second test the first message
can only come from A. B could equally well share C’s message.
That freedom explains why a code can work even where the historical
comparison rules out a partition representing every agreement.
B agrees with each of the others wherever both can answer, yet putting
all three together would lose the difference in 7.

An editor who must also say which tests were available needs
**three messages**. Recording OPEN for B in 7 would make B look like
A. For A the divine reading was admitted and neither sign of the
claim about Cyril follows in this fragment. For B the trial excludes
the combination before any such question can be evaluated. Allowing
B to retract the bodily reading would give the editor a different
experiment.

**Partial response bound.** Fix a finite family of readers and tests.
Within one baseline class let reader $i$ have a response function
$f_i$ on the admissible tests $D_i$. Each reader sends one deterministic
message before the test is named. The recipient knows the baseline,
the message and the test. Join $i$ and $j$ by an edge if some
$t\in D_i\cap D_j$ has $f_i(t)\ne f_j(t)$.

Given the promise of admissibility, the minimum alphabet size is
the **chromatic number** of this graph. The separating test forces
the ends of every edge to send different messages, so any code gives
a proper coloring. Conversely, send the color. For the named test
take the answer of any reader of that color who admits it. The
promise supplies at least one such reader and the absence of edges
within a color makes the choice immaterial.

If the recipient must detect unavailable tests, fill every missing
entry with the same marker outside the answer set. Two extended
rows differ precisely when the original domains differ or the
readers give different answers on a shared test. Either
difference forces separate messages, and numbering the distinct
$(D_i,f_i)$ suffices. When the domains coincide, every two unequal
rows are adjacent in the original graph. Taking one reader per row
forces as many colors as rows, and coloring by row attains that
number. This recovers the [conditional response bound](#how-much-must-accompany-the-conclusions).
For either task the baseline lets us reuse messages across classes,
so the largest class minimum $m$ costs $\lceil\log_2 m\rceil$ bits
at fixed width.

### What if the inference itself is in dispute?

The three readers differ over which permissions to supply to a
fixed set of rules. The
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

In the editor’s reconstruction of Cyril, a proof of *Theotokos*
first attributes the child’s human birth to the Word. Suppose every
document establishing the Word’s human birth already proves the
title. A second witness to divinity adds nothing, yet the birth itself
might first be proved by pooling evidence.

The study of [minimal supports](hidden-bridges.md) takes each
*document* to be a whole fragment as the editor reads it. To decide
whether any proof needs several such fragments we can check how the
premises are distributed at each step.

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

Read the first and fourth rows together. Both 431 and 451 identify
the child with the Word, so each can attribute the child’s human
birth to the Word unaided. The fourth row gains 553 and 1994, which
grant both the Word’s human birth and the title directly. Although
the rule requires the Word’s divinity as well, the test allows any
proof of the title.

The theorem now explains why the [177 supports](hidden-bridges.md)
are just document–sign pairs, including inferred signs. Every
successful selection contains a successful singleton. This tells us
neither whether a writer intended a self-contained argument nor how
much of the proof the witnesses share.

### When can a single grant predict every pooled and shared answer?

The [common ground study](common-ground.md) shows how witnesses
who all prove the Marian title can lose it by keeping only their
shared grants. Suppose we alternate pooling and retaining common
grants, drawing conclusions only at the end. When can we predict
the answer at a sign $q$ by using OR for pooling and AND for sharing?

For a finite collection **two tests decide every expression**. Write
$W$ for the suppliers of $q$, $L$ for their common grants and $U$
for the pooled grants of all nonsuppliers.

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

Follow the prediction through an expression. A predicted success
retains every grant in $L$, since a union needs one successful input
and an intersection needs both. Dually, a predicted failure draws
only on $U$, since a union needs two failing inputs and an
intersection needs just one. These bounds hold at the outset by
the definitions of supplier and nonsupplier, with the empty union
contained in $U$.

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

For the **65 distinct signs** reachable in this collection the
supplier theorem already settles the second test. A pool of
nonsuppliers cannot prove the sign. The only remaining question is
what the suppliers share. Their common grants suffice for 60 signs.
For 41 the sign itself occurs directly in exactly the right
documents, while for 19 a different grant predicts the answer.

The five exceptions concern the Word’s human birth, the Marian
title, the Word’s human suffering and procession from the Father
and from the Son. The title illustrates why the direction of the
inclusion matters. Every witness to the Word’s human birth proves
the title. To apply the first test we must start with **all witnesses
to the title**, including those who give us the title without that
birth. Their common grants no longer prove it.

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

The supplier theorem tells us where to look for the effect of this
rule. Suppose the old calculus satisfies 1 and the only addition is
a rule with a fresh head that no rule uses as a premise. Every proof
of the head must use the new rule, and by 1 a selection supplies
each premise exactly when it meets that premise’s set of suppliers.
The minimal coalitions are therefore the inclusion-minimal sets
meeting every one of those sets.

Here only 381 supplies shared worship, while only 382 and Quicumque
supply the denial of creation. No document proves the head, so
neither premise passes the inclusion test. The separation leaves
**all 22 individual closures unchanged** and forces every successful
pool to contain **381 with 382** or **381 with Quicumque**. Each pair
suffices. The independent check of all 231 pairs confirms these two
changes. It supplies no further evidence that a reader of the creed
would accept the inference.

The experiment leaves the registered calculus intact. Even under
its existing rules, speakers free to offer just part of a document
can divide a proof between them. How much must they disclose for
a listener to recover the pooled answer?

## The smallest report for arbitrary pooling

Suppose one speaker grants only the human birth of Mary’s child and
another only that the Word is divine. An **observation** reports
what the closure tells us about particular questions. Asking only
whether Mary is *Theotokos*, Mother of God, leaves the speakers
[indistinguishable](silent-pairs.md). Neither can establish or deny
the title. Yet a partner who identifies the child with the Word
and grants the Word’s divinity needs the first speaker’s premise
to [complete the proof](minimal-pool.md). The second can only
repeat what the partner already grants.

Asking about the child’s birth would distinguish the speakers.
Which observations coincide matters both to the choice of
[witnesses](witnesses.md) and to the choice of [questions](minimal-questions.md).
For [error correction](error-correction.md) we need the distances
between vectors of observations.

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

### When can a partner complete a proof?

The [constructed exchange](../../sources/10-premises/README.md)
divides the argument of Cyril’s second letter between two speakers
who adopt no documents. A grants only the child’s human birth $H$.
B grants the Word’s divinity $D$ and temporarily supposes the child
identical with the Word ($I$). At the start of that supposition,
before A denies the title, each speaker separately leaves it OPEN.
Together they establish both the Word’s human birth and the title.

In the atlas every record containing $H$ also contains $I$ and $D$,
even after unions and intersections. Here A can offer $H$ alone.
On the five atlas questions B’s $\{I,D\}$ looks like the empty record
under every restriction, yet replacing B with that record would leave
both birth and title OPEN for the pool.

Taking the [response row](#how-much-must-accompany-the-conclusions)
as $v$ in the preceding pooling theorem gives the smallest report
for pooling followed by the chosen comparisons. The row itself
suffices precisely when equal rows remain equal after union with
each admissible partner. For arbitrary retention the row is equivalent
to the proof profile, and we can test this condition on the supports
alone once we know which presentations are admissible.
Let the admissible presentations form a finite family $L$ of
subsets of $V$ containing $\varnothing$ and $V$ and closed under
union and intersection. All members of $L$ are allowed as partners.
The tests still range over **all** subsets of $V$, with questions
and rules held fixed. For each minimal support $m$ its **threshold**

$$
t_m=\bigcap\{A\in L:m\subseteq A\}
$$

is the least admissible presentation containing it. On $L$, testing
for $m$ amounts to testing for $t_m$. This intersection records
which grants travel together under the permitted assignments. It
makes no inference about what follows from $m$.

**Maximal join-irreducible components.** A nonempty member $j$ of
$L$ is join-irreducible if it cannot be written as the union of two
strictly smaller members. For each threshold take the maximal such
members contained in it. Two presentations give identical profiles
after every admissible pool **if and only if** they contain exactly
the same components across all thresholds.

Indeed, splitting reducible members terminates by finiteness, so
each threshold is the union of its maximal components. A component
contained in $A\cup X$ must lie in one of the two records, since
$j=(j\cap A)\cup(j\cap X)$ and both pieces belong to $L$. Thus the
partners’ component flags combine by OR, and a threshold is present
when all its components are present. Conversely, to test one
component a partner can supply the union of the other maximal
components of that threshold, using the empty record if necessary.
By the same union property and maximality, this partner lacks the
chosen component. The pooled threshold therefore detects exactly
whether the first speaker supplied it.

It follows that **the profile suffices for pooling exactly when
each component is itself a threshold**. If one is missing, compare
$j$ with the union of all its strict predecessors. That union is
strictly smaller by irreducibility, yet contains every threshold
inside $j$. The profiles agree until the partner just constructed
separates them. This criterion and the conditional bound are paper
arguments extending the scope of the Agda results cited above.

For the documentary lattice, $\{I,H\}$ for birth and $\{I,H,D\}$
for the title have the same threshold $\{I,H,D\}$. It is irreducible
because any member supplying $H$ supplies the rest. The
[calculation](../../tests/test_retained_profile.py) finds every
required component among the thresholds. The criterion therefore
lets us use the same 216 profiles for pooling before comparison.

Two changes bring out what that number measures. Recording $W$
directly in the projected letter **alongside** the registered reading
alters the comparison with 1994. The enlarged family has 432
presentations and 288 profiles, but all 288 still suffice for pooling.
Allowing a speaker to offer just $\{H\}$ instead leaves the number
of profiles at 216. Yet among the resulting 456 presentations we
now need 360 classes for pooling before comparison.

Offering $\{H\}$ alone splits the old birth threshold into $\{H\}$
and $\{I,D\}$. Neither part is a threshold for these questions.
Both $\{I,D\}$ and the empty record were already available. A’s
freedom to offer the birth alone forces us to distinguish them
without any change to the letter or the rules.

### Constructing the classes without a table of partners

When partners may offer **any subset** of the vocabulary, even a
single premise can travel alone. For a monotone sign we can describe
a class by what a partner could still supply to complete a proof.
Let $M$ be the family of minimal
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
In this example C denotes the child’s human birth (earlier $H$),
I the child’s identity with the Word, D the Word’s divinity, W his
human birth and N a denial of the title. The minimal positive supports
are CID and WD, the negative support N. The opening example of the
two speakers now reduces to a difference in what remains to be proved.
A partner offering ID completes CID for the holder of C but leaves
the holder of D without either route to the title.

| Observable questions on the 32 private states | Smallest message alphabet |
| --- | ---: |
| Title alone | 16 |
| Title and the child’s birth | 20 |
| Title, the child’s birth and identity | 28 |

For the title alone, W can replace CI in any pool. Either leaves
only D outstanding for the affirmation. Asking about C separates
these two reports and raises the number of classes from 16 to 20.
Adding a question about I brings the number to 28, still short of 32.

The opening pooling law accounts for the four remaining coincidences.
Since CI already derives W, adding W to CI preserves the full closure
in every pool. Independent choices about D and N give four such pairs,
which exhaust the difference between 32 states and 28 classes.
The three questions together thus distinguish every different closure
of the private grants.

Varying the questions took us as far as the closure. To separate
the two predictors in Augustine and Florence we had to vary the
reading itself. How [robust](observations.md) a distinction proves
to be then depends on which readings an editor may adopt together.

## When a convention must travel between texts

In the [*Disputation with Pyrrhus*, PG 91, 344A–345A](https://migne.app/pg/91/disputatio/),
Maximus answers an appeal to Cyril’s “one kindred operation through
both.” He identifies the activity with that which the Word shares
with the Father, yet finds evidence of human activity in the movement
of the hand. Could Maximus already have meant this in his earlier
defence of Cyril? [Hans van Loon](https://doi.org/10.31802/BCA.2021.10.2.004)
finds a change of gloss. On his account the early singular embraces
two activities in union, the later one designates the divine activity
alone. The persistence of human activity cannot decide between that
history and a uniform reading. Both predict it.

In [Cyril’s commentary on John 6:53, IV, pp. 418–419](https://www.ccel.org/ccel/pearse/morefathers/files/cyril_on_john_04_book4.htm),
the comparison of command and touch prepares an argument about what
the communicant receives. If a touch can give life, how much more
can the flesh itself do when received? The argument needs the efficacy
of the flesh. To conclude that the singular names only the power
responsible for that efficacy takes a further step. The later fire
analogy in [*Opusculum* 9, PG 91, 124C–125C](https://migne.app/pg/91/opuscula/)
helps explain that step. The power to burn remains the same whether
fire acts directly or through matter.

The earlier analogy in [*Opusculum* 8, PG 91, 101A–D](https://migne.app/pg/91/opuscula/)
poses a different problem. Iron burns by union with fire. This explains
how the flesh can exercise divine power, but leaves room for Maximus
to use the singular to teach union. Even the cue *δηλοῦσα τὴν ἕνωσιν*
leaves a distance between what manifests the union and what it
manifests. Van Loon’s reading gains force from the surrounding account
of both activities. Its rival would gain force if the objection to a
natural construction at 108C–109A targeted only an operation natural
to the incarnate whole. If the objection extends even to identifying
the singular with the divine activity alone, it counts directly
against the rival.

In [*Opusculum* 7, PG 91, 85C–88A](https://migne.app/pg/91/opuscula/),
taking the possessive in *οὐσιώδους αὐτοῦ ἐνεργείας* to indicate
divine power would help explain how the flesh gives life even as
touch displays humanity. Yet the adjoining reference to touch and
voice recalls the account of the flesh’s own activity in *Opusculum*
8, 109B–112A. The parallel favours a bodily reading without deciding
what gives life.

Even a divine reading of the possessive leaves the scope of
*οὐ φυσικὴν* in *Opusculum* 7, 85D–88A, unsettled. I infer that a
defence of uniform divine reference must answer the **scope question
twice**. The [pilot comparison](../history/command-and-touch.md)
lets one editorial decision govern both objections and can therefore
hide which passage still resists the defence.

This argument follows the [local dossier](../../sources/_reception/command-and-touch.json),
including its report of van Loon’s discussion around notes 50–70 and
the reply as represented in the disputation. The Greek cues are
fragments. Neither the linked editions nor the full modern study
were independently consulted here. In particular the dossier cannot
settle the syntax of the adjoining relative clause in *Opusculum* 7.

### When do shared permissions force a clash?

Pooling the clauses would let an explicit later gloss answer for
both early works. Instead we hold each work’s evidence fixed and ask
what permissions a reader would need to supply. This is the earlier
calculation of [residual supports](#constructing-the-classes-without-a-table-of-partners)
with permissions as the partner’s only contribution. The historical
claim determines how to combine the answers. Uniform reference needs
a proof in **every** work, whereas a denial in **any** work defeats
unopposed support.

Fix a finite set of permissions $V$ and, for each act $i$, separate
fixed evidence $D_i$ and a monotone signed closure $C_i$. Under
$S\subseteq V$ we observe whether $q$ and its explicit denial occur
in $C_i(D_i\cup S)$. Failure of proof supplies neither a denial nor
a constructive negation. Let $P_i,N_i$ be the inclusion-minimal choices
giving the respective signs. Equivalently, compute supports over the
local evidence and permissions, remove the fixed evidence and minimize
again. Finiteness gives a minimal witness inside every successful
choice, and monotonicity makes every extension of that witness succeed
for the same sign.

Write $\min$ for inclusion minima and form

$$
P=\min\left\{\bigcup_i p_i : p_i\in P_i\text{ for every }i\right\},
\qquad N=\min\bigcup_i N_i .
$$

**A choice works exactly when it contains some member of $P$ and
contains no member of $N$.** Indeed the separate positive witnesses
fit inside the choice precisely when their union does. A single
negative witness suffices to spoil it. An empty positive family in
one work therefore precludes agreement, while an empty support in
any negative family precludes escape from opposition.

Suppose the editor requires $L$ and allows at most $U$, with
$L\subseteq U\subseteq V$. There is a solution exactly when some
$p\in P$ has $L\cup p\subseteq U$ and no $n\in N$ lies inside
$L\cup p$. This candidate itself works. Conversely every solution
contains such a candidate, since shrinking cannot introduce a denial.
This also justifies pruning at each intermediate union. Replacing a
partial union by a smaller one still proving the same acts leaves
it smaller after every remaining addition. Although unopposed support
can be lost on extension, a larger positive route cannot rescue a
smaller one already opposed.

With arbitrary admissible assignments we must instead test whether
one of **those assignments** contains a positive minimum and avoids
all forbidden sets. The minima still describe the signs, but need
not themselves be admissible. For instance, a policy tying permission
for a gloss to acceptance of an objection could rule out the smaller
choice. Even without such a policy, if one act needs $x$ and objects
when both $x$ and $y$ are granted while another needs $y$, each has an unopposed
reading alone. Every joint proof forces a clash in the first.

### What would settle the early readings?

In the [four records](../../casaubon/reception.py), the least common
requirement for divine efficacy is to read the essential activity
in *Opusculum* 7 as divine. Reference requires that permission and
the step from power to referent. Either early restriction, read
broadly, then supplies a denial. The fourth permission, identifying
the lesson about union with the referent, supplies no such denial.
The experiment gives rival glosses separate questions and imposes
no rule of mutual exclusion.

| Question and policy | Choices | Proof in every work | Unopposed in every work |
| --- | ---: | ---: | ---: |
| Same divine power | 16 | 8 | 8 |
| Divine reference | 16 | 4 | 2 |
| Divine reference with broad exclusion required | 8 | 2 | 0 |

The last row isolates the two choices lost between the last columns
of the preceding row. Requiring broad exclusion still allows two
ways to prove divine reference throughout, but both incur a denial
in each early work. The later glosses remain unopposed. The gap
between proof and unopposed proof thus turns on how far Maximus’s
objections reach.

Keeping the clauses while reading the restriction broadly in
*Opusculum* 7 alone lets the defence succeed in 8. Reversing the
decisions moves the clash to 8, and withholding the broad reading in
both removes both clashes. For these choices the six questions give
exactly the same answers if we withdraw the corresponding restrictions
from the evidence instead of limiting their scope. A historian who
wants to tell whether a reader considered an objection and limited
its force or never saw it must keep a record of the clauses considered.

Thus resolving the possessive could close the gap in the argument
for common efficacy while leaving the history of reference disputed.
Conversely a broad objection weakens uniform reference without proving
that the early singular denotes the activities in union. That positive
reading still needs its own argument. The [finite checks](../../tests/test_reception_supports.py)
keep these permissions local to the experiment.

### Can efficacy single out the later glosses?

Fire burns through matter in [*Opusculum* 9, PG 91, 124C–125C](../../sources/_reception/command-and-touch.json#L136-L160).
Yet the iron in [*Opusculum* 8, 101A–D](../../sources/_reception/command-and-touch.json#L23-L51)
already burns by union with fire. If the constancy of the power tells
us what Cyril calls “one” in 9, why should it leave us free in 8 to
take him to mean the two activities together? The
[historical comparison](../history/command-and-touch.md#what-would-count-as-a-change-of-gloss)
shows where the inference from power goes wrong for this account of
a change of gloss. Perhaps a more demanding inference could succeed
by requiring several observations together.

Give that proposal the benefit of agreement about the miracle. Keep
all the clauses and grant that the iron and the change of medium each
establish a single divine efficacy in command and touch. For
[*Opusculum* 7, 85C–88A](../../sources/_reception/command-and-touch.json#L67-L95)
we can now allow a further [inference from cooperation](../history/command-and-touch.md#can-cooperation-establish-identity-of-power).
Even on the bodily reading of the possessive, the united flesh can
convey the very power displayed in the command. In both early works
take the lesson about union to identify what the singular names,
without extending the objections to exclude divine reference. In the
[reply to Pyrrhus, 344A–D](../../sources/_reception/command-and-touch.json#L105-L133)
grant the same efficacy even if Maximus takes up his opponent’s gloss
only for argument’s sake. We can now withhold either later identification
independently without losing the explanation of how the girl rose.

The [calculation](../../tests/test_guide_theory_routes.py) closes each
work separately under these experimental permissions. To avoid assuming
the answer, set aside divine reference and compare only questions asked
in both trials. The particular attribution of essential activity to
the flesh has no counterpart in the trial of the reply. With both
endorsements withheld, the reply and 9 each support exactly the same
three observations. Touch gives life (`life-by-touch`), the divine
power works through both means (`divine-both`), and human activity
persists (`human-activity`). Each early work supports all three and
goes further. On our reading the singular both teaches union
(`shows-union`) and names the activities together (`union-referent`).
Divine reference remains open in all four works. Restoring either
endorsement supplies it just there, so restoring both gives precisely
the later pair. None of the five observations changes. Allowing power
alone to determine reference gives all four works the divine gloss
under every choice, leaving the early joint gloss in place.

The [shared permissions criterion](#when-do-shared-permissions-force-a-clash)
tests a given stock of inferences by looking for proofs of required
signs that avoid forbidden ones. Here we can decide **whether any
uniform monotone inference on the observations could work**. Let $R$
collect the sets of positive observations where we require a new
conclusion and $F$ those where we want to withhold it. There exists
a separating predicate that stays true when observations are added
exactly when no $r\in R$ is contained in any $f\in F$, equality included.
Indeed, such an inclusion would carry the conclusion from $r$ to $f$.
Conversely, accept a set $X$ if and only if it contains some $r\in R$.
This predicate is monotone, accepts every required set and, by the
condition, accepts no forbidden set. Every possible solution must
accept at least these extensions.

Here even **one** missing later gloss defeats recovery. Its three
observations occur in each early work, so any such inference supplies
both early rivals. A reader might instead appeal to the absence of
the joint gloss in the later records. But adding evidence for union
could then undo the inference. Counting an `OPEN` answer as a positive
exclusion would manufacture a distinguishing premise from silence
in this fragment. An actual denial would be additional evidence.

What could supply a positive difference? Suppose the speech boundaries
at 344A–D put the appeal to the Father in Maximus’s own explanation
of Cyril’s wording. Recording that feature in the reply alone would
break both inclusions for the reply, leaving both intact for 9.
Suppose further that at 124C–125C Maximus explicitly introduces the
change of medium to explain the singular. If neither early passage
has either feature, the three common observations together with
**either** feature now suffice to separate the later works. Merely
mentioning the Father would be a poor test, since the objection in
8 at 108C–109A already does so. The distinction turns on the use of
the comparison or the appeal to the Father in the argument. These
are hypothetical additions to the comparison. The isolated cues
cannot establish them, and the formal possibility of separation
cannot tell us that Maximus endorsed the inference.

### Can two readings coincide in each text but differ under every common policy?

In Augustine and the Quicumque, requiring one convention across texts
changes what a reader can distinguish while leaving the local options
intact. Neither text needs to supply a denial. This time the observation
is whether two questions receive the same answer.

The [procession study](../studies/13-procession.md) distinguishes
**two propositions** easily run together in reading Augustine. One
counts a single principle relative to the Spirit. The other identifies
Father and Son together as the Spirit’s origin.

What the narrow reading withholds differs from one passage to the
other. In Augustine it keeps the count but leaves aside the
identification of the participants drawn from the surrounding
argument. In the Quicumque it takes the two complements distributively,
retaining the named contributors while leaving their joint mode open.

The collective policy admits the identification in Augustine.
In the creed it **adds** joint origin to the two relations already
granted. Even on this disputed strengthening, joint origin alone
supplies no numerical count. Comparing the two propositions under
both policies takes us beyond the seven registered phrases.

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
the case registry. A related difficulty arises when we allow the
reading to vary but want to keep the citation fixed.

### Whom can we cite alongside the Quicumque?

An editor cites John and Augustine together for procession from the
Father. Which passage could stand alone beside the creed’s *a Patre
et Filio*? If all we need is agreement on the conclusion, either
will do. Asking for a premise the two texts share makes the choice
depend on how we construe the Latin.

In the [local excerpts](../../sources/catalog.json#L206-L253),
[John 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
gives us *qui a Patre procedit*. The Nova Vulgata relative clause
supplies the relation directly, without saying “alone”.
[Augustine, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)
supplies *unum principium* relative to the Spirit. Here we hold
Augustine’s [registered reading](../../sources/13-procession/case.json)
fixed, taking Father and Son together as origin from the surrounding
argument. The inference `jointfather` licenses the step from that joint
origin to procession from the Father. The count plays no part in it.

We vary only the reading of the [Quicumque, Spirit clause after *Filius a Patre solo*](https://sourcebooks.fordham.edu/source/quicumque.asp).
On the distributive reading it gives each relation directly.
For this comparison the collective reading **replaces** both direct
relations with joint origin. Both readings retain the explicit denial
of creation. The linked editions have not been independently consulted
here, and the attribution of the creed remains open.

Since joint origin already yields each relation under the editor’s
rules, the two collective readings have the same closure. By the
opening law, no further pooling can distinguish them. Keeping the
relations as grants would, however, let an editor cite John alongside
the creed on either reading.

For these three passages we first pool the grants of `John1526` and
`Augustine5` into one record. The other record is `Quicumque`.
A group succeeds if the intersection of its direct grants proves
procession from the Father. Each record can be tested alone, and the
pair together gives the third comparison.

| Reading of the creed | Successful groups after pooling | Possible citation for the merged record |
| --- | --- | --- |
| Distributive | 3 | John1526 |
| Collective | 3 | Augustine5 |

The identical totals conceal a reversal. John shares the direct
relation with the distributive creed, while Augustine shares joint
origin with the collective creed. In each case the other passage
reaches the conclusion by a route unavailable in the intersection.
Under the replacement convention **no single citation works across
both readings**. This gives us no reason to prefer either construal
of the creed.

#### A criterion for a fixed selection

The [maximal group test](common-ground.md#a-test-on-maximal-groups)
asks, in one of its conditions, whether each successful comparison
admits representatives. It allows us to choose afresh each time.
To keep the names fixed we can apply the natural join of alternative
assignments to those comparisons. The reduction to maximal groups
is what lets us dispense with all the smaller comparisons at once.

Fix a partition of finitely many names into nonempty blocks. Each
admissible reading specifies a finite set of grants for each name and a
monotone closure under its accepted rules. For each reading and
observed sign, form all inclusion-minimal sets of direct premises
that prove the sign from the available stock. A block supplies a
support when its union of grants contains the support. The maximal
nonempty sets of blocks supplying a common support are exactly the
maximal successful groups. Indeed, a successful intersection contains
a minimal support by finiteness, and every intersection containing
one succeeds by monotonicity.

Each maximal group gives a family of rows, with one column per block
in the group. For a given minimal support, the options in a column
are the names in that block whose own grants contain the whole
support. Every combination of these options gives a row. We take
the union of the rows over all minimal supports for that sign in
that reading. A support missing a supplier in any block contributes
no rows.

**A fixed selection preserving every success exists exactly when
we can choose one row per family with matching names in all shared
columns.** Equivalently,
their natural join across all groups, signs and readings is nonempty.
If editorial restrictions govern which names may be selected together,
at least one joined row must extend to an admissible total selection.

For necessity, restrict a working selection to each maximal group.
The chosen names share a proof, so their intersection contains some
minimal support and the restriction occurs among the rows. All these
restrictions agree wherever they mention the same block. Conversely,
compatible rows unite to a function. Without further restrictions any
name will do for a block left unspecified. Every successful group
extends to a maximal one for the same reading and sign. Dropping
blocks only enlarges the intersection, so the chosen proof still
works. A failed comparison stays failed because replacing a pool by
one member can only shrink its grants. This proves the criterion.

The join fixes names alone. A hypothetical witness granting both
joint origin and the direct relation could stand beside the creed
on both readings by changing proofs. Requiring one proof throughout
would exclude that witness. At the other extreme, preservation on
**all original names** requires every expansion of a maximal group
to succeed with all members of its blocks present together. Even on
the distributive reading alone John works as a fixed choice among
the three passages, yet using the pool under Augustine’s name gives
him a shared proof he lacked.

#### Which comparisons force the choice?

Restoring the other nineteen records removes even the freedom to
choose once per reading. The [Spirit clause of `381`](../../sources/03-constantinople/case.json#L8-L18)
requires John for the direct route, while [Florence, `1439`, §1300](../../sources/catalog.json#L255-L269)
requires Augustine for joint origin. Each of the nine successful
groups on either reading has representatives separately. Two of
those groups already force incompatible choices before the creed
enters either comparison.

Among the three passages alone, withdrawing `jointfather` leaves
only the merged record successful on the collective reading. Keeping
the rule but restricting Augustine to the count leaves both records
successful separately, since the creed can still use the rule.
In neither trial does the pair succeed on that reading. John now
works throughout because the comparison that required Augustine has
disappeared. Neither withdrawal supplies a denial.

The [Marian examples](common-ground.md#when-can-an-editor-use-the-old-groups-alone)
show what happens at either limit. For the title *Theotokos* either
the [`1994` declaration, Union and Marian titles](../../sources/04-ephesus/case.json#L37-L50)
or [`681`, Exposition following the five synods](../../sources/07-wills/case.json#L4-L15)
works throughout the ten successful groups. Both grant the title
directly. By contrast, suppose two records grant the title, one
adding the child’s identity with the Word and the other adding the
child’s human birth and the Word’s divinity. A third grants just
those three additional premises. Only the pool shares the complete
argument by `birth` and `title` with the third record. Here a single
family is empty, whereas the two readings of the creed gave us two
nonempty families with no compatible choice.

The [finite checks](../../tests/test_reception_supports.py) compare
the join with direct enumeration of selections and forward closure
on every potentially successful group. In the three-passage example
two demands suffice to expose the conflict. When the editorial choice
concerns how to count, even checking every pair can miss it.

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

The prototype leaves the original count predicate intact. In
particular the creed’s two names still supply no count of principles.
Augustine’s *unum principium* does supply a count relative to the
Spirit. On the narrower reading of Augustine the denial of two
principles survives even when we withhold the identification of
Father and Son together as the Spirit’s origin. The two grants that
predicted the denial equally well in Augustine and Florence thus
have different claims to explain it. The count alone warrants the
denial under the editor’s rule. Which criterion of identity the
passage supports remains a historical question.

The same distinction governed the decision to shorten Cyril. A
historian reporting what follows under fixed rules can recover
suffering from crucifixion. A historian citing Cyril alongside
Gregory needs to preserve the clause that states the suffering and
to justify reading Gregory’s letter as an assertion of the event.
No calculation on the two lists of conclusions can supply that
justification.

**Reproduction**

The finite checks and the Agda proof check run from the repository root.

~~~sh
python3.12 -B -m unittest tests.test_structures tests.test_presentations tests.test_grounds_retained
python3.12 -B -m unittest tests.test_retained_profile
python3.12 -B -m unittest tests.test_reception tests.test_reception_supports
(cd agda && agda --no-libraries All.agda)
~~~
