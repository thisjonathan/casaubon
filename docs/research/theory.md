# When does an answer contain enough information to be shared?

[Research](README.md) · [Finite calculations](../../casaubon/theory.py) · [Independent checks](../../tests/test_structures.py)

In his [Twelfth Anathema](../../sources/catalog.json#L126-L139),
Cyril of Alexandria asks his readers to confess two things about
the Word of God. The local gloss of the Early Church Texts excerpt
reads “The Word of God having suffered in flesh and been crucified in flesh.”
If crucifixion implies suffering, what would we lose by omitting
the first clause?

Suppose we want to cite Cyril alongside [Gregory of Nazianzus’s Letter 101](../../sources/catalog.json#L176-L189).
In the Early Church Texts extract Gregory calls Christ “capable of
suffering in flesh.” The adjective alone gives us no second witness
to the event. Our [reading of the wider letter](../../sources/12-gregory/case.json)
takes Gregory to affirm that Christ **did** suffer. Even on that
reading, our record of Gregory’s passage gives us no premise about
crucifixion. If we omit Cyril’s first clause and
[compare the authors’ grounds](#when-is-a-particular-comparison-safe),
we lose the only premise they share for Christ’s suffering.

If we [pool the evidence](#which-distinctions-between-presentations-matter-under-which-operations),
we can use a premise from either author. Under the editor’s rules
the cut costs us no conclusion. We can infer suffering from
crucifixion even before adding Gregory. Cyril gives both clauses,
leaving it to the editor to supply that inference.
For a [reader who withholds the inference](#what-if-the-inference-itself-is-in-dispute),
the shorter record alone leaves suffering OPEN. Neither affirmation
nor denial follows from this fragment under that reader’s rules.

To tell whether the pooled evidence establishes suffering under
the editor’s rules, we need only ask whether either author supports
the claim on his own. The [theorem on whole documents](#one-theorem-about-all-selections)
explains why that shortcut works for every affirmation and denial
across the 22 fragments in the reference edition. It depends on
which premises come together in a fragment. Divide a letter between
two speakers and two inconclusive answers can conceal a complete proof.
We will ask what each speaker must report if we are to recognize
such a proof. Where the speakers’ premises depend on how we read
a phrase, we will also ask whether one reading works across texts.

## Which distinctions between presentations matter under which operations?

An editor’s *presentation* lists the affirmations and denials taken
directly from a passage, its *grants*. The **closure** keeps those
grants and adds everything the rules let us infer. A reader may
save just the answers to selected questions about that closure.
These are the reader’s *observations*.

In the [two presentations of Cyril’s Twelfth Anathema](agreement-topology.md#three-witnesses-three-grounds),
$K$ says the Word, God’s Son, was crucified and $P$ that he suffered,
both “in the flesh,” understood here as in his humanity. Since the
editor accepts $K\Rightarrow P$, the short record $A=\{K\}$ and the
full record $B=\{K,P\}$ have the same closure.

**Pooling** takes the union ($\cup$) of the grants. On our wider
reading of Gregory of Nazianzus’s Letter 101, Gregory affirms the
event of suffering ($P$) without granting crucifixion ($K$).
Pooling with him restores the omitted clause directly. But even a partner who
says nothing about suffering cannot expose the cut by pooling.
For any partner’s grants $X$ and closure $C$ we have

$$
C(A\cup X)=C(C(A)\cup X).
$$

Because closure keeps every grant, $C(A)\cup X$ contains $A\cup X$.
It also lies inside $C(A\cup X)$, since adding evidence preserves
earlier proofs (*monotonicity*). Closing these bounds gives the
same result at both ends, since closing twice adds nothing
(*idempotence*). We can therefore substitute any $B$ with
$C(A)=C(B)$ in any pool.

The outer $C$ on the right matters. Applying the same law to $X$
lets us start with $C(A)\cup C(X)$ and **reason again**. To stop
at the union itself we must know that no rule can add a conclusion
there. That is the [supplier question](#one-theorem-about-all-selections).

**Comparing grounds** keeps only grants that both records supply
directly, then draws conclusions. This first step, intersection
($\cap$), removes crucifixion because Gregory’s selected passage
lacks it. With Gregory’s grants as $X$, the full record of Cyril
still shares the event with him, written $P\in C(B\cap X)$. Shorten
Cyril and the comparison loses the event, $P\notin C(A\cap X)$,
although both witnesses separately support it.

### When is a particular comparison safe?

Suppose we saved all the conclusions of a passage but forgot
which of them we took directly from it. Can we still tell what
the passage and a second witness establish on common grounds?

Write $C(A)$ for the closure of a record $A$, its direct premises
or *grants* together with everything we can infer from them.
We fix the second witness’s grants $X$ and reason from the grants
the two share. The comparison is *safe* if records with equal
closures still give equal closures after we intersect each with $X$.

If any affirmation or denial (either *sign*) can be a grant, we
can test one rule at a time. A positive Horn rule licenses one
conclusion $q$ once all its premises $U$ are proved. Whenever the
witness grants $q$, the premises it shares with the rule must
suffice to recover $q$.

$$
q\in X \quad\Longrightarrow\quad q\in C(U\cap X).
$$

**Why the test is necessary.** If a rule fails, compare its premises
$U$ with the fuller record $U\cup\{q\}$. The rule makes their
closures equal, yet only the fuller record proves $q$ after
intersection. For example, the editor infers suffering from
crucifixion. Gregory’s Letter 101, as we read it, grants suffering
but omits crucifixion. Only the fuller record of Cyril’s Twelfth
Anathema retains suffering when we compare it with Gregory’s letter.

**Why it suffices.** Suppose the editor can prove a sign that the
witness grants, so $q\in C(A)\cap X$. Can we rebuild the proof
from $A\cap X$? A direct grant survives immediately. For a conclusion
reached by a rule, the test supplies a proof from $U\cap X$, possibly
by a different rule. Each retained premise had a shorter proof in
the original argument. By induction we can rebuild each of those
proofs from $A\cap X$ and substitute them to recover $q$. Closing
the result gives $C(C(A)\cap X)=C(A\cap X)$. The left side uses only
the saved closure and the witness’s grants.

Of the 22 fragments in the reference edition, eight fail the test
as the fixed witness $X$. Each listed rule supplies a pair of
records that the witness distinguishes.

| Retained grants of | Failing rules |
| --- | --- |
| 381 and John 15:26 | `jointfather`, `solefather` |
| Quicumque | `jointfather`, `jointson`, `solefather` |
| 553 and 1994 | `birth` |
| 681 | `title` |
| Cyril’s XII | `passion` |
| Gregory’s Letter 101 | `passion`, `cross`, `title` |

The other fourteen fragments are safe. A failure tells us what a
witness could distinguish if we let an editor enter any premises.
The two records need not both be historically attested. For instance,
no series of unions and intersections of the selected grants produces
the more explicit reading of Ephesus in the [Proof experiment](../visualize.md#how-the-same-answers-can-conceal-different-premises).
Restricting records or questions can exclude a counterexample.
Passing the test still guarantees safety.

[Presentations.agda](../../agda/Presentations.agda) proves the pooling
law for an abstract closure operator and both directions of the test
for Horn proofs. The [finite implementation](../../casaubon/theory.py)
returns the failed rules. The [tests](../../tests/test_presentations.py)
also check every program on two signs against every pair of inputs.

### Which premises may a reader enter directly?

Cyril’s Twelfth Anathema gives us both the Word’s crucifixion ($K$)
and his suffering ($P$) in the flesh. So if a reader infers suffering
from crucifixion by the rule `cross`, Cyril shares the reader’s
premise. How could a record of the reader’s conclusions still leave
us unsure whether the two share grounds for suffering?

A reader might have an entirely different proof. In [Cyril’s Second Letter to Nestorius](../../sources/04-ephesus/README.md),
our reading under `431` identifies Mary’s child with the Word ($I$)
and attributes human suffering to the child ($S$). Together they
yield $P$ by the rule `passion`, yet [Anathema XII](../../sources/04-ephesus/case.json)
grants neither premise. A reader who supplies only $I$ and $S$
therefore shares no proof of $P$ with the anathema. A reader who
also grants $P$ directly shares a proof, even though the two readers
reach all the same conclusions. This example depends on which
premises a reader may offer.

Suppose readers may enter **any subset** of a finite stock $V$,
though proofs may pass through other affirmations or denials
(*signs*). Write $C(A)$ for all the signs that follow from $A$,
including the grants themselves, and $X$ for the fixed witness’s
grants. We strip each proof down to the grants it needs. A
*minimal support* for $q$ is a set $M\subseteq V$ with $q\in C(M)$
and no proper subset proving $q$. Equal full closures remain equal
after comparison with $X$ **if and only if**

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

Conversely, suppose a record $A\subseteq V$ proves a sign that
we may enter directly and that the witness grants. Discard premises
from $A$ until no further deletion preserves that sign. Finiteness
ensures we reach a minimal support. The test puts it inside $X$,
so every sign in $C(A)\cap V\cap X$ follows from $A\cap X$. Since
$A\cap X$ itself lies in $C(A)\cap V\cap X$, monotonicity and
idempotence give the reconstruction formula

$$
C(A\cap X)=C(C(A)\cap V\cap X).
$$

The right side depends on $A$ only through its closure, so even
inclusion of closures survives comparison. This argument applies to
any closure operator on signs with finite $V$.

This is also an instance of the Agda theorem if we first rewrite
the rules in the smaller vocabulary. Simply dropping rules that
mention other signs could erase an intermediate step. Instead,
for each $q\in V$ use a rule $M\Rightarrow q$ for every minimal
support except $\{q\}$, already covered by direct grants. One round
gives $C(A)\cap V$ because every provable input sign has a minimal
support in $A$. Idempotence prevents further additions. Closing
this shorter list under the original rules recovers $C(A)$ because
it contains $A$ and lies in $C(A)$. With witness $X\cap V$ the
earlier test now asks whether $M\cap X$ proves $q$, equivalent by
minimality to $M\subseteq X$. This reduction is a paper argument.

The [least support theorem](common-ground.md) asks for agreement to
survive between **any two suppliers** of one sign. Here several
minimal supports can coexist, provided the fixed witness keeps
every one for each eligible sign it grants.

With $V=\{K,P,I\}$ and `Cyril12` as $X$, the two minimal supports $\{P\}$
and $\{K\}$ for $P$ survive, and $K$ requires itself. Admitting
just $S$ makes $\{I,S\}$ a third support by `passion`, but Cyril’s
XII keeps neither premise. Now $\{I,S\}$ and $\{I,S,P\}$ agree
before comparison, yet only the latter
supports suffering on common premises. The former leaves it OPEN.
These trial records draw on two passages. The second letter supplies
the grounds without granting the conclusion directly.

For Gregory’s [Letter 101](../../sources/12-gregory/case.json) the
smaller stock already exposes the loss of $\{K\}$. The local glosses
distinguish παθόντα σαρκὶ in [Cyril’s confession](../../sources/catalog.json#L126-L139),
having suffered, from παθητὸν σαρκί in [Gregory’s contrast of flesh and divinity](../../sources/catalog.json#L176-L189),
being capable of suffering. The wider reading of `Gregory101`
grants the event $P$ without the crucifixion $K$. On the capacity
reading we withhold $P$, leaving none of $K,P,I$ among his grants.
Every comparison over this stock then leaves the event OPEN.
Passing the test through common silence gives us no reason to
prefer that reading.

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

The [calculation](../../casaubon/theory.py) groups lost supports by
sign. Building this list can take exponential space. The
[checks](../../tests/test_grounds_retained.py) vary the stock and
the witness, keeping the rules fixed within each comparison.
A lost support tells us where two records can differ. A reader
interested in a further conclusion still needs to know whether
the difference reaches it.

### Can we still tell whether the witnesses share a proof of the title?

In the Early Church Texts excerpt indexed under the
[closing explanation of *Theotokos* (Mother of God)](../../sources/catalog.json#L95-L109),
Cyril of Alexandria denies that the Word’s divinity took its beginning from Mary.
That denial alone supplies no positive argument for the title. The
[wider reading of Cyril’s Second Letter to Nestorius](../studies/04-ephesus.md#431--cyrils-second-letter-to-nestorius)
under `431`, “Cyril II, union and birth”, identifies the child with
the Word ($I$), attributes human birth from Mary to the child ($H$),
and affirms the Word’s divinity ($D$). The rule `birth` lets us
attribute the child’s human birth to the Word ($W$). Combining
$W$ with $D$ by `title` then yields *Theotokos*.

An editor might take Cyril’s attribution as grounds to record $W$
directly. Consider the [1994 Catholic–Assyrian declaration](../../sources/04-ephesus/README.md#try-an-extra-premise).
Our [mapping](../../sources/04-ephesus/case.json) under `1994`,
“Union and Marian titles”, grants $D$, $W$, and the title itself
but neither $I$ nor $H$. Of Cyril’s three premises
$\{I,H,D\}$, only $D$ occurs directly in both records. Even the
declaration’s affirmation of the title cannot help because the
editor left it to inference in Cyril. The title remains OPEN on
common evidence.

Adding $W$ changes none of Cyril’s conclusions but gives the two
witnesses both premises of `title`. Their common answer becomes
SUPPORTED. With [Chalcedon’s final confession](../../sources/05-chalcedon/case.json)
under `451` the addition makes no difference because the witnesses
already share the longer route through $I,H,D$. Direct attribution
of $W$ remains hypothetical for `431`. We used the local catalog
and mappings without consulting the linked editions.

Suppose we allow any subset of $V=\{I,H,D,W\}$ as a direct record.
The test for lost premises finds only one minimal way to lose $W$
against `1994`. We can infer it from $\{I,H\}$, but neither premise
survives comparison. Adding $W$ to that pair still tells us
nothing about the title, since both versions lack $D$. We need
a test for one particular sign $q$, even one outside $V$.

We compare twice, first with the direct record $A\subseteq V$,
then with every eligible conclusion entered as a grant. If $C(A)$
is the full set of grants and consequences, this second record is
$E(A)=C(A)\cap V$.
It has the same closure because $A\subseteq E(A)\subseteq C(A)$,
and every record with that closure lies inside it. With the
witness’s grants $X$ fixed, collect the minimal inputs that prove
$q$ in the first trial ($F_q$) and in the second ($G_q$).

$$
\begin{aligned}
F_q &= \min_{\subseteq}\{A\subseteq V : q\in C(A\cap X)\},\\
G_q &= \min_{\subseteq}\{A\subseteq V : q\in C(E(A)\cap X)\}.
\end{aligned}
$$

**Equal full closures give the same answer at $q$ after comparison
exactly when $F_q=G_q$.** If closure suffices, the two trials must
agree because every subset of $V$, including $E(A)$, is admissible.
If they agree, the second trial recovers the first answer from
closure alone. Each test is monotone on the finite set of possible
records. Every success therefore contains a minimal success and
every extension of one succeeds. Comparing the minima settles the
question for all inputs. This argument works for any monotone
yes-or-no observation of the compared closure.

To compute $F_q$ we keep the minimal supports of $q$ contained in
$X$. For $G_q$ we take each such support, replace each of its grants
by any minimal support for that grant over $V$, and minimize the
resulting unions across all choices. Indeed, a grant belongs to
$E(A)$ precisely when some support for it lies in $A$. An empty
support expands to the empty union, so an unconditional conclusion
survives even on empty common ground.

The difference **$G_q\setminus F_q$ lists exactly the minimal
records that lose a proof through omission**. To see this, notice
that even success in the second trial requires $q\in C(A)$.
No proper subset of a direct minimal support can achieve that,
so every member of $F_q$ stays minimal in $G_q$. Each extra member
$M$ thus fails directly and succeeds through $E(M)$. Conversely,
a record that loses against any partner of equal closure succeeds
through its fullest partner and contains a member of $G_q$. That
member cannot lie in $F_q$, or the record would succeed directly.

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

In Cyril’s second letter the argument about birth has a parallel
in the account of [suffering in §2](../../sources/04-ephesus/README.md).
Because the child is the Word ($I$), we can attribute both the
child’s human birth ($H$) and his suffering in the flesh ($S$)
to the Word. Our reading of the [two passages](../../sources/04-ephesus/case.json)
under `431` also gives us the Word’s divinity ($D$). From these
four grants $A=\{I,H,D,S\}$ we infer the Word’s birth $W$ by
`birth` and his suffering $P$ by `passion`. We keep just these
six signs, $V=\{I,H,D,S,W,P\}$. Cyril’s
denial that Mary gave divinity its beginning stays fixed outside
this projection.

Suppose an editor records **exactly one** of the two attributions
directly. Both allowed records have the closure of $A$. Only
$A\cup\{W\}$ shares enough with `1994` to prove the title, while
only $A\cup\{P\}$ shares the event with `Gregory101`, who lacks
the premises of `passion`. In each comparison the other record
leaves the question OPEN. Reading Gregory’s adjective as capacity
alone would erase only the second difference.

Neither record contains the other. The greatest unrestricted partner
$A\cup\{W,P\}$ violates the convention, as does the shorter losing
record $\{I,H,D\}$ for the title. Filtering the previous answer
would lose the discrepancy. Yet if birth must always be inferred
and only the recording of suffering varies, the allowed records
are $A$ and $A\cup\{P\}$. Both leave the title OPEN against `1994`.
Here the unrestricted warning would give a false alarm.

Group the permitted records by full closure. Within a group, look
at records from which we can remove nothing and those to which we
can add nothing while staying in the group.

**Endpoint criterion.** A monotone observation is constant exactly
when **all inclusion-minimal and inclusion-maximal records in the
group give one common value**. From any record, passing to proper
subsets in the group must reach a minimal record by finiteness.
Passing to supersets likewise reaches a maximal one. Monotonicity
places the original value between theirs. The converse follows by
restriction. Even incomparable endpoints must agree, as Cyril’s
two isolated records show. An empty family offers no pair to
separate and a singleton group is automatically safe.

Asking whether $q$ belongs to $C(R\cap X)$ is monotone in $R$
even for a denial. Where answers differ, a smallest loser by size
is inclusion-minimal since every proper subset in the group also
loses. Dually a largest winner is inclusion-maximal. This gives
two admissible witnesses even without a greatest record.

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

The fullest record $E(R)$ still identifies the closure of $R$,
even when editorial policy excludes $E(R)$ itself. Only supplied
records can witness a difference. For $m\le 2^n$ distinct records
the method returns at most $\lfloor m/2\rfloor$ pairs, one per
class with both answers. Given the basis, finding the class and
the answer costs at most $(n+1)2^n$ support containment tests per
record. A query such as the title may lie outside $V$, though
every grant in a record must belong to it.

### How much must accompany the conclusions?

Suppose an archive preserves every conclusion we drew from Cyril’s
Second Letter to Nestorius. Can we tell whether Cyril and the
Catholic–Assyrian declaration of 1994 share a proof that Mary is
Mother of God? We leave the title to inference in Cyril. Both
records affirm the Word’s divinity. The declaration also attributes
human birth from Mary directly to the Word. In Cyril we can infer
that birth by identifying Mary’s child with the Word, a step the
declaration’s record lacks. To know whether the two share both
premises for the title, we need one extra bit. Did the editor
record the Word’s birth directly in Cyril?

How much more information would cover every comparison the archive
offers? We give each record a row in a table. For each comparison
we start afresh from that record, keep only the direct premises
it shares with the witness, and mark which claims still follow.

Formally, we fix a nonempty family of admissible records over a
finite vocabulary $V$. The closure $C$ adds all consequences to
the premises. We ask about a set $Q$ of affirmations and denials
and allow a family of tests $\mathcal X\subseteq 2^V$, each specifying
which premises to retain. The **response row** of a record $A$
gives $C(A\cap X)\cap Q$ for each $X\in\mathcal X$.

For each affirmation or denial (a *sign*), a test succeeds if the
sign follows from the grants we retain. Since $V$ is finite, every
successful test contains a minimal one. Every allowed test containing
one succeeds because adding grants preserves a proof. These minima
determine the row. An
empty list records no successes. The row in turn identifies these
minima. They depend on the tests offered, since a witness may
bring along premises the proof never uses.

If readers can **restrict an already shortened record**, the table
must also cover intersections of tests. Why can two tests tell us
more in succession than they do separately? Consider two records
that both give us the suffering of Mary’s child ($S$), his identity
with the Word ($I$), his human birth ($H$), and the Word’s divinity ($D$).
To these four grants $A=\{S,I,H,D\}$ one record adds the Word’s
suffering $P$, the other his crucifixion $K$. Both establish the
Word’s suffering, his human birth $W$, and Mary’s title.

Keeping just $\{P,K\}$ leaves suffering alone in both, since
crucifixion implies suffering.
Keeping $\{P,S,I,H,D\}$ from the originals leaves all three answers
intact, since $I$ lets the second record attribute the child’s
suffering to the Word. In succession the tests keep only $P$.
The first record grants it and the second has lost both routes to it.

**Conditional response bound.** Sort the records by the report
the archive and reader already share, the *baseline* $b(A)$.
Within each group count the different response rows. If the largest
count is $r$, the least deterministic supplement of fixed length
costs $\lceil\log_2 r\rceil$ bits, the fewest yes-or-no choices
that can distinguish $r$ possibilities. Two different rows in one
group need different messages because some test separates them.
Conversely, numbering rows afresh within each group lets the reader
recover the row from its number and the baseline. This allows a
shared decoding table of unrestricted size. With full closure given,
the earlier safety test for one witness and sign asks whether zero
bits suffice.

When the reader can retain **any** subset of $V$, we can describe
the row by the proofs available in the record. For each question
list the minimal supports over all subsets of $V$, including sets
inadmissible as presentations. The **proof profile** marks which
supports the record contains. A sign survives exactly when a marked
support lies inside the retained set. To read a mark back from the
row, retain just that support and ask its question. Since no proper
subset succeeds, the answer tells us whether the entire support
was present. Fewer tests may reveal less than the profile.

The [atlas](../visualize.md#what-can-another-question-distinguish)
asks about the Word’s human suffering and birth, the Marian title,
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

The two nines measure different losses. Knowing the five original
answers can leave nine possible rows after just the first comparison.
A reader who knows every signed consequence faces that much
uncertainty only after the second. Applying the bound gives successive
costs of 0, 4, 6, and 7 bits given the answers, or 0, 2, 4, and 5
given closure. The final costs cover every other restriction too.
The three comparisons together with the original answers distinguish
all 216 profiles, and each profile determines every response.

An archive might prefer to give each bit a permanent meaning,
marking whether a particular minimal support is present. How much
does that cost?

| Report already available | Most rows in one group | Extra bits | Fixed support flags |
| --- | ---: | ---: | ---: |
| Five answers | 96 | 7 | 9 |
| Full signed closure | 18 | 5 | 5 |

Seven bits can number the 96 profiles in the largest of the 18
groups formed by the five answers. Fixed flags cannot reuse numbers
that way. For each pair of profiles within a group, at least one
of the supports on which they differ must have its own flag.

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

The saving depends on which premises always travel together.
That will matter again when we ask what a partner can
[contribute](#when-can-a-partner-complete-a-proof). For comparison
alone we have also assumed that every reader can take the same
tests. A disputed reading can break that assumption.

### What if a reader cannot accept a test?

In the CCEL translation of Cyril of Alexandria’s commentary on John,
Christ’s command and touch in raising a girl display
[“one kindred operation”](../../sources/_reception/command-and-touch.json#L2-L9).
Whose activity gives life? Our account of Maximus the Confessor’s
[*Opusculum* 7, PG 91, 85C–88A](../../sources/_reception/command-and-touch.json#L67-L90)
connects touch and voice with “his essential activity”. The power
of the command suggests a divine reading, but in
[*Opusculum* 8, PG 91, 109](../../sources/_reception/command-and-touch.json#L58-L63)
Maximus assigns the voice and the movement of hands to the flesh.
A reader who takes that parallel to settle the phrase in 7 must
retract a commitment before trying the divine reading.

In the [comparison of three readers](../history/command-and-touch.md#can-a-third-reader-vouch-for-agreement),
A reserves judgment, B adopts the bodily reading, and C accepts only
the inference that identifying one life-giving power in command and
touch settles the reference of Cyril’s singular. Their baseline is
the answer to one question in each of four works. Does the singular
designate the divine activity alone? With no further permission all
three leave this open in *Opuscula* 8 and 7 and affirm it in the
reply to Pyrrhus and *Opusculum* 9. Agreement on these answers
conceals a difference in what the readers can be asked next.

Suppose each reader must send a message before learning which
of two tests we will ask them to take. Can we recover their answers
from the message once we know the test? The first leaves the
readers’ commitments unchanged. The second asks them to add the
divine reading of “his essential activity”. B cannot take it.

A and C now identify the same divine power in both acts,
but only C infers that Cyril names it. They differ in 7 alone,
OPEN for A and SUPPORTED for C. If the recipient knows the test
is admissible, **two messages suffice**. Give A and B one message
and C the other. On the second test the first message can only
come from A. B could equally well share C’s message. B agrees
with each wherever both can answer, yet no partition can preserve
both agreements without losing the difference in 7.

Reporting availability too requires **three messages**. For A the
divine reading was admitted and neither sign follows in this
fragment. For B the combination was excluded before evaluation.
Recording OPEN for B would erase that distinction. Allowing B to
retract the bodily reading would change the experiment.

**Partial response bound.** To decide who needs a different
message, draw a line between any two readers who disagree on a
test both can take. Work within one baseline group of a finite
family of readers and tests. Each reader sends one deterministic
message before the test is named. The recipient knows the baseline,
the message, and the test. If reader $i$ gives answers $f_i$ on
admissible tests $D_i$, the graph has an edge from $i$ to $j$
whenever some $t\in D_i\cap D_j$ has $f_i(t)\ne f_j(t)$.

With admissibility promised, we can give linked readers different
colors and use one message per color. The fewest colors that work,
the graph’s **chromatic number**, give the exact message count.
Each edge forces distinct messages because of the separating test.
Conversely, send the color. For the named
test use the answer of any reader of that color who admits it.
The promise supplies at least one and the absence of edges within
a color makes the choice immaterial.

To report unavailability as well, fill every missing entry with
the same marker outside the answer set. Now rows differ exactly
when readers admit different tests or disagree on a shared test.
Numbering the distinct pairs $(D_i,f_i)$ is necessary and sufficient.
When everyone admits the same tests, even the original graph links
every two unequal rows. One reader per row forces as many colors
as rows, and coloring by row attains that number. This recovers
the [conditional response bound](#how-much-must-accompany-the-conclusions).
Either way messages can be reused across baseline groups, so the
largest group minimum $m$ costs $\lceil\log_2 m\rceil$ bits at
fixed width.

### What if the inference itself is in dispute?

In Cyril’s Twelfth Anathema the Word of God both suffers and is
crucified in the flesh. If we kept only the clause about crucifixion,
would two readers who accept that clause still agree about suffering?

The [Passage experiment](../visualize.md#from-the-passage-to-a-comparison)
gives two constructed readers the same premises. Reader A accepts
the rule `cross`, which lets us infer suffering from crucifixion.
Reader B withholds it. The editor applies the full calculus to the
premises in each row. Each reader applies only the rules they
accept, and the last column uses only the grants **and** the
rules both accept.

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

The [bounded comparison](../../casaubon/standpoints.py) restricts the
named rules. To find minimal grounds it treats permission to use
each disputed rule as an extra premise. Here the alternatives are
the direct assertion or crucifixion together with permission to use
`cross`. Undisputed rules remain available. These permissions enter
neither historical grants nor dialogue certificates.

## One theorem about all selections

Suppose we have saved a complete list of conclusions for each
document under the same rules. To find out whether a selection
of documents warrants calling Mary *Theotokos*, Mother of God,
we can pool the lists and apply the rules again. Each list
includes the document’s premises, and every proof from those
premises still works when we pool the documents. Could we simply check
whether the title appears on at least one of the selected lists?

Imagine finding an account of the human birth of Mary’s child
in Cyril’s Second Letter to Nestorius and an affirmation of the
Word’s divinity in another document. Do we need both documents?
On the editor’s reading of the wider letter (`431`),
Cyril identifies the child with the Word. We can therefore say
that Mary bore the Word in his humanity. Since the letter also
affirms the Word’s divinity on this reading, we can infer the title
from the letter alone. The indexed excerpt by itself gives us only
the denial that the Word’s divinity began with Mary.

The unit of selection matters. As in the study of
[minimal supports](hidden-bridges.md), choosing a document commits
us to taking the whole fragment with all the grants the editor
assigns it. A document *supplies* a sign if it grants it directly
or can prove it alone under the fixed rules.

Suppose every document supplying the Word’s human birth also
establishes the title, by whatever route. Then as soon as we find
that birth on an individual list we know where to find the title.
But the rule `title` could still give us a new conclusion if we
had to combine two documents to establish the birth itself, one
to tell us of the child’s birth and the other to identify the child.

The **supplier hypothesis** asks us to check **every rule**,
including `birth`. For each rule find one premise such that every
document supplying it also establishes the conclusion. The premise
can vary from rule to rule. It need not imply the conclusion on
its own. If the hypothesis holds, a reader interested only in
the affirmation of the title need save just one answer per
document. The pool supports that affirmation exactly when at
least one selected document does. The same shortcut works for
each denial and each other affirmation.

Write $D_d$ for document $d$’s grants and $W(p)$ for the documents
$d$ with $p\in C(D_d)$. Here $C$ is the least closure under positive
Horn rules, each with finitely many premises and one conclusion
(its *head*). An explicit denial is a separate sign. Failure to
prove an affirmation supplies no denial. For a finite corpus the
following are equivalent.

1. For every selection $S$, even the empty one,
   $C(\bigcup_{d\in S}D_d)=\bigcup_{d\in S}C(D_d)$.
2. Every rule with head $q$ has a premise $p$ with $W(p)\subseteq W(q)$.
3. For every signed query each party can report one bit, whether its
   own selection proves the sign. The pooled bit is their disjunction
   and the empty selection reports zero.

For **2 ⇒ 1**, consider a rule whose premises all occur in the
union of the selected documents’ closures. They may come from
different documents. Choose the premise promised by 2 and a
selected document that supplies it. The supplier hypothesis tells
us that this very document proves the head. Hence no rule can add
anything to the union. Being closed and containing all the pooled
grants, it contains their least closure. Monotonicity alone gives
the reverse inclusion.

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

Could a rule require us to combine documents to reach a conclusion
that none of them supplies alone? The [audit](../../casaubon/theory.py)
checks each rule for a premise whose every supplier also establishes
the conclusion. It needs only the 22 individual closures.

Of 61 rules, **36** have a premise with no supplier.
Gregory’s conditional, for instance, requires a denial of mind.
Its empty supplier set lies in every $W(q)$. Another **20** rules
have a single, witnessed premise, so any supplier can apply the
rule unaided. Only **five** require us to examine how witnessed
premises travel together.

| Rule | A premise whose every supplier establishes the head | Suppliers |
| --- | --- | --- |
| Birth | The child’s human birth | 431, 451 |
| Passion | The child’s human suffering | 431 |
| Union | Denial of division | 451, 553, 2014 |
| Marian title | The Word’s human birth | 431, 451, 553, 1994 |
| Honour | Representation of the Word | 787 |

Read the fourth row back to the first. Of the four documents
supplying the Word’s human birth, 553 and 1994 grant both that
birth and the title directly. The other two, 431 and 451, can
infer the title by the argument we traced in Cyril. The first row
shows why the proof cannot depend on a second document even at
the earlier step. Only 431 and 451 supply the child’s human birth,
and both identify the child with the Word.

All 61 rules therefore pass. For each sign a successful selection
contains a successful singleton, so the [177 supports](hidden-bridges.md)
count document–sign pairs, including inferred signs. The witness
can change with the sign. Nothing here tells us whether a writer
intended a self-contained argument or whether two witnesses who
reach the same conclusion could do so on common grounds.

### When can a single grant predict every pooled and shared answer?

If a selection of whole fragments from the reference edition
establishes Mary’s title *Theotokos*, Mother of God, the supplier
theorem guarantees a witness who can establish it alone. Do two
such witnesses necessarily share a proof?

Our mapping of Gregory’s Letter 101 grants the title without
supplying the Word’s human birth. On our reading of Cyril’s
Second Letter to Nestorius, the Word was born of Mary in his
humanity and is divine. We infer the title from those two claims.
On [common ground](common-ground.md) we lose both routes. Cyril’s
grants omit the title itself, and Gregory’s omit the premises
from which we infer the birth in Cyril.

Suppose we alternate pooling and taking common grants, drawing
conclusions only at the end. Can we predict the answer for a
particular affirmation or denial (a *sign*) from the individual
answers alone? We predict
success for a pool if either input succeeds (OR) and for a
comparison if both succeed (AND).

The danger for AND is greatest when we keep only what **all**
suppliers grant. For OR it is greatest when we let **all**
nonsuppliers contribute to a pool, since each may supply a
premise another lacks. For a sign $q$ in a finite collection,
write $D_d$ for document $d$’s grants and $W$ for the documents
that prove $q$ individually. We need two sets of grants, $L$ for
what these suppliers share and $U$ for what all nonsuppliers can
pool.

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
individual answers, a proof from $L$, and failure at $U$.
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

For the **65 distinct signs** reachable here, the supplier theorem
settles the test on $U$ at once. If the nonsuppliers together
proved the sign, one of them would supply it. The other test
succeeds for 60 signs. For 41 the sign itself occurs directly in
exactly the right documents, while for 19 a different grant
predicts the answer.

The five exceptions concern the Word’s human birth, the Marian
title, the Word’s human suffering, and procession from the Father
and from the Son. For `title` the inclusion that sufficed for
pooling runs only one way. Every supplier of the Word’s human birth
proves the title, but Gregory shows that the converse fails.
Since the grants he shares with Cyril already fail to prove the
title, restricting them further to what **all suppliers** grant
cannot restore the proof.

In [Augustine and Florence](../studies/13-procession.md) two grants
predict the denial of two principles equally well. Counting one
principle warrants the denial. Naming Father and Son together as
the Spirit’s origin leaves the count open. No sequence of unions
and intersections of the 22 fragments before closure separates
these predictors, but the narrower reading of Augustine below
keeps only the count.

The [finite test](../../casaubon/theory.py) finds the candidate grants
in $L\setminus U$ for each supplied sign. An
[independent check](../../tests/test_structures.py) took small
collections of pairs, each consisting of an input set and an answer
bit, and closed them under both operations until no new values
appeared.

### A rule invisible on every individual document

Could two readers agree on everything each document establishes
alone yet disagree about what follows when they pool the documents?

The [Spirit clause](../studies/03-constantinople.md) of the creed of 381 associates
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

Only 381 supplies shared worship, while only 382 and Quicumque
supply the denial of creation. No document supplies both, so
**all 22 individual closures stay unchanged**. No document by
itself establishes that the Spirit shares the Father’s essence.
Yet pooling their premises now proves it. Taking the disjunction
(OR) of the individual answers would miss that proof.

How small a pool would reveal the difference? Neither premise
has the property the supplier theorem requires. Each has a
supplier, and the new conclusion (the rule’s head) has none.
Only the experimental rule produces that head, and no rule uses
it as a premise. Adding the rule leaves the proofs of both
premises untouched.

We can thus apply the supplier theorem **on the old rules** to
each premise. A pool proves both exactly when it includes a
supplier of each. The only minimal choices are **381 with 382**
and **381 with Quicumque**. The independent check of all 231 pairs
confirms just these two changes. It supplies no further evidence
that a reader of the creed would accept the inference.

Once we know which inference the reader accepts, the individual
lists still suffice. We can combine them and apply the rules
again. A report confined to the claim about shared essence would
omit the very premises that let us do so.

Even under the registered rules, OR can fail if we change what
the speakers may offer. In both 431 and 451 the child’s birth
comes with his identification as the Word. If speakers can offer
these grants separately, each may hold a premise the other needs.

## The smallest report for arbitrary pooling

How much must a speaker tell us if we want to know whether she
and a partner can establish Mary’s title *Theotokos*, Mother of
God? Suppose she grants only the human birth of Mary’s child in
one exchange and only the Word’s divinity in another. Her own
verdict leaves the two records [indistinguishable](silent-pairs.md).
In each case the title remains OPEN. Her premise alone warrants
neither the title nor its denial.

In both exchanges her partner identifies the child with the Word
and grants the Word’s divinity. In the first she supplies the birth
he needs to [complete the proof](minimal-pool.md). Identifying the
child with the Word lets them attribute the birth to the Word.
His divinity then warrants the title. In the second
she merely repeats one of his grants and the pooled verdict stays
OPEN.

Asking about the child’s birth separates the two records. The
choice of [witnesses](witnesses.md) and [questions](minimal-questions.md)
turns on which answers coincide, and [error correction](error-correction.md)
also depends on how many differ. Here the listener wants
only the pooled verdict on the title. Since each speaker must
send a message before hearing the other, the message must work
for every possible contribution from the partner.

Suppose either speaker can offer any subset of a fixed stock of
grants. For a verdict or list of verdicts $v$ chosen in advance,
we give each private record a row with one column per possible
partner. Each entry gives the verdict after pooling with that
partner. Two records $A$ and $B$ can share a report exactly when
their rows agree.

$$
A \sim B \quad\Longleftrightarrow\quad
\forall X,\;v(A\cup X)=v(B\cup X).
$$

A partner who grants nothing gives us the present verdict. If we add
the same grants $Y$ to both records, their rows still agree, since
we could have asked about the partner $Y\cup X$ from the start.
Because the order of pooling makes no difference, we can replace
either partner by any record with the same row. We can thus pool
the classes of equivalent records themselves, writing
$[A]\vee[B]=[A\cup B]$. Each speaker need report only a class.
The argument still works if we restrict both speakers to the
same family of records containing the empty record and closed
under union.

This is the smallest possible report when each speaker sends one
deterministic message simultaneously. If two rows differ, fix a
partner in a column where they disagree. Giving both rows the same
message would leave the listener with identical messages for two
different verdicts. Each speaker must therefore distinguish all
the classes, even if the two use different codes. [Agda](../../agda/Contextual.agda)
checks equivalence, replacement, and this lower bound using laws on
observations. Interaction and restrictions on the choice of partner
can change the problem.

### When can a partner complete a proof?

Can two speakers establish Mary’s title *Theotokos*, Mother of
God, when neither can prove it alone? In the [constructed exchange](../../sources/10-premises/README.md)
the speakers adopt no documents. A grants only the human birth
of Mary’s child ($H$). B grants the Word’s divinity $D$ and temporarily
identifies the child with the Word ($I$). During that supposition,
before A denies the title, each speaker alone leaves it OPEN.

A supplies $H$ and B supplies $I$, yet neither alone can attribute
the birth to the Word. The rule `birth` thus fails the supplier
hypothesis. Each premise has a supplier who lacks the conclusion.
Together the speakers can infer the Word’s birth and then use
B’s $D$ to establish the title.

Would the answers saved by the atlas reveal B’s contribution?
The atlas asks about the Word’s suffering and birth in his humanity,
Mary’s title, and the Spirit’s procession from the Father and from
the Son separately. Even if we retain any subset of B’s $\{I,D\}$,
we get the same five answers as for the empty record. Yet if A
pools $H$ with the empty record, both the Word’s birth and the
title remain OPEN.

The atlas allows only records built by unions and intersections
of the fragments’ grants on the relevant premises. That restriction
rules out A’s offer of $H$ alone. Every fragment granting $H$
also grants $I$ and $D$. Unions and intersections preserve that link.
Attributing the birth to the Word requires only $I$ and $H$, yet
the smallest available record containing both already includes the
divinity premise for the title. The two arguments have the same
**threshold**, $\{I,H,D\}$.

Fix a vocabulary $V$ of grants. Either partner may offer any
record from a finite family $L$ of subsets of $V$. Assume $L$
includes $\varnothing$ and $V$ and is closed under union and
intersection. A minimal support $m$ is a set of grants that proves
a claim and has no proper subset proving it. Its threshold collects
the grants common to all allowed records containing $m$.

$$
t_m=\bigcap\{A\in L:m\subseteq A\}
$$

Since the intersection belongs to $L$, $t_m$ is the least allowed
record containing $m$. A proof profile marks which minimal supports
a record contains and thus which thresholds it meets.

To **pool first and then compare**, let the listener retain **any**
subset of $V$ after pooling, with questions and rules fixed. The
[response row](#how-much-must-accompany-the-conclusions) for these
tests carries the same information as the pooled profile. Taking
that row as $v$ in the pooling theorem, we must distinguish two
records whenever a partner can complete a threshold with only one
of them. How can the partners divide the work?

**Maximal join-irreducible components.** A nonempty record $j$ in
$L$ is *join-irreducible* if it cannot be written as the union of
two strictly smaller allowed records. The birth threshold in the
atlas is one example, since whoever supplies $H$ supplies the rest.
List all irreducible records inside a threshold and discard any
properly contained in another on the list. Those left are its
maximal components.

Two records give identical profiles after every admissible pool
**if and only if** they contain exactly the same components across
all thresholds.

Split a threshold into smaller allowed records wherever possible.
Finiteness ensures that splitting stops. Each nonempty piece left
lies in a maximal component, so the components together recover the
threshold. If a component $j$ lies in a pool $A\cup X$, then
$j=(j\cap A)\cup(j\cap X)$. Both parts are allowed records, so
irreducibility forces one partner to supply $j$ intact. We can
therefore combine component flags by OR and mark a threshold when
all its components are present.

Conversely, a partner can test for one component by offering the
union of all the other maximal components of that threshold, or
the empty record if there are none. By maximality none of the
others contains the chosen component, so by the union property
neither does the partner. The pool reaches the threshold exactly
when the first speaker supplies that component.

Thus **the profile suffices for pooling exactly when each component
is itself a threshold**. In that case the profile already reports
every component. Otherwise compare a missing component $j$ with
the union of all strictly smaller members inside it. By irreducibility
that union is smaller, yet it contains every threshold inside $j$.
The profiles agree until the partner just constructed separates
them. This criterion and the conditional bound are paper arguments
extending the scope of the Agda results cited above.

In the atlas the [calculation](../../tests/test_retained_profile.py)
finds every required component among the thresholds, so the same
216 profiles suffice for pooling before comparison. Suppose we keep
the registered reading of Cyril’s Second Letter to Nestorius and
add a version that grants the Word’s human birth $W$ directly
among the atlas premises. Cyril and the Catholic–Assyrian declaration
of 1994 now share a proof of the title. The 288 profiles of the
enlarged family of 432 presentations still suffice for pooling.

Allowing A to offer $\{H\}$ alone instead leaves the number of
profiles at 216. Yet the birth threshold splits into $\{H\}$ and
$\{I,D\}$, neither a threshold for these questions. B’s record
and the empty record were available all along. A’s offer now
distinguishes them, without changing the letter or the rules.
Across the resulting 456 presentations we need 360 classes for
pooling before comparison.

### Constructing the classes without a table of partners

For a given conclusion, a row in the pooling table tells us which
partners can help a speaker prove it. When partners may offer **any
subset** of the vocabulary, we can describe the whole row by listing
what each proof still needs. We begin by removing from each proof’s
premises the grants the speaker already supplies.
If one remaining request includes another, the smaller request
suffices. For an affirmation or denial that remains proved when
we add grants, let $M$ collect the minimal supports, the sets of
grants that prove it and lose the proof if we remove any member.
No support properly contains another, so they form
an *antichain*. The outstanding requests for a record $A$ are

$$
R(A)=\min_{\subseteq}\{m\setminus A:m\in M\}.
$$

A partner succeeds exactly when it contains one of these requests.
Conversely, the requests are precisely the minimal successful
partners, since each can be offered on its own. Thus two records
are equivalent in every pool exactly when these remaining lists
(the *residual antichains*) agree for every observed sign.

An empty list means no partner can succeed. A list containing
the empty set means the sign is already established. Since
subtraction preserves inclusion, we can update a report by removing
further grants and minimizing again.

[The implementation](../../casaubon/theory.py) propagates minimal
supports until they stop changing. Even with cycles the sets of
successful inputs can only grow and the vocabulary has finitely
many subsets. The calculation therefore terminates, though the
antichains can be exponentially large. The independent test compares
the classes with all rows of the actual verdict table.

For the [Marian title](minimal-pool.md) *Theotokos*, Mother of God,
we allow five private grants.
In this example C denotes the child’s human birth (earlier $H$),
I the child’s identity with the Word, D the Word’s divinity, W his
human birth, and N a denial of the title. Writing letters together
for a set of grants, we have two minimal supports for the title,
CID and WD, and one for its denial, N. What distinguishes a speaker
who grants only C from one who grants only D?
A partner offering ID completes CID for the holder of C but leaves
the holder of D without either route to the title.

| Observable questions on the 32 private states | Smallest message alphabet |
| --- | ---: |
| Title alone | 16 |
| Title and the child’s birth | 20 |
| Title, the child’s birth and identity | 28 |

For the affirmation of the title, W and CI each leave only D outstanding.
Asking about C separates them, raising the count from 16 to 20.
Even after asking about I we have 28 classes for 32 states.
Since CI already gives us W, adding W to CI preserves closure in
every pool. Independent choices about D and N give four such pairs,
exhausting the gap.
Together the three questions distinguish every different closure
of the private grants.

Extra questions help only if the available records differ.
In our readings of Augustine and Florence, for instance, the claim
that Father and Son together are the Spirit’s origin always travels
with the count of one principle. Both predict the denial of two
principles, though only the count warrants it. To separate the two
predictors we had to vary the reading of Augustine.
How [robust](observations.md) a distinction is then depends on
whether an editor can change the reading of one passage independently
of another.

## When a convention must travel between texts

When Christ raises a girl by command and touch, Cyril of Alexandria
speaks of “one kindred operation through both.” Does Maximus the
Confessor always take Cyril to mean the divine activity alone?

The three readers in our experiment differ over which inferences
to allow in *Opusculum* 7. All three accept Maximus’s later gloss
in the [*Disputation with Pyrrhus*, PG 91, 344A–345A](https://migne.app/pg/91/disputatio/).
There the reply identifies the activity with that which the Word shares
with the Father, while the movement of the hand still attests human
activity. [Hans van Loon](https://doi.org/10.31802/BCA.2021.10.2.004)
finds a change from two activities in union in the early gloss to
divine activity alone in the later one. A uniform divine reading
also allows the human gesture. Can we defend that reading on the
same terms in the two early works, *Opuscula* 8 and 7?

In [Cyril’s commentary on John 6:53, IV, pp. 418–419](https://www.ccel.org/ccel/pearse/morefathers/files/cyril_on_john_04_book4.htm),
Cyril argues from the life-giving touch to the power of the flesh
the communicant receives. To conclude that “one” names the divine
power alone takes a further inference. The fire that burns directly
or through matter in [*Opusculum* 9, PG 91, 124C–125C](https://migne.app/pg/91/opuscula/)
suggests the constancy of divine power. Yet the iron that burns by
union with fire in [*Opusculum* 8, PG 91, 101A–D](https://migne.app/pg/91/opuscula/)
also illustrates how the flesh can exercise that power. The cue
*δηλοῦσα τὴν ἕνωσιν* tells us what the activity manifests. Taking
the singular itself to name the activities in union draws further
support from the surrounding account of both activities.

To judge whether divine reference is possible in *Opusculum* 8,
we need to know what Maximus rules out at 108C–109A.
If Maximus excludes only an operation natural to the incarnate
whole, divine reference remains possible. A broader objection
that includes divine reference counts against it. The same choice
arises over *οὐ φυσικὴν* at 85D–88A in
[*Opusculum* 7, PG 91, 85C–88A](https://migne.app/pg/91/opuscula/).
Even a divine reading of *οὐσιώδους αὐτοῦ ἐνεργείας* would help
explain the efficacy of the flesh without settling that objection.
The parallel with touch and voice in *Opusculum* 8, 109B–112A,
favours a bodily reading without deciding what gives life.

A defence of uniform divine reference must therefore answer the
**scope question twice**. The [pilot comparison](../history/command-and-touch.md)
lets one decision govern both objections, which can hide the passage
that still resists the defence. I follow the [local dossier](../../sources/_reception/command-and-touch.json),
including its report of van Loon’s discussion around notes 50–70 and
the reply as represented in the disputation. Its fragmentary Greek
cues cannot settle the syntax of the adjoining relative clause in
*Opusculum* 7. Neither the linked editions nor the full modern study
were independently consulted here.

### When do shared permissions force a clash?

Does Cyril’s phrase for the one operation displayed in Christ’s
command and touch name divine activity alone? We want to know
whether a reader can defend that gloss consistently in four works
of Maximus. Pooling the clauses would let the reply to Pyrrhus
or *Opusculum* 9 answer for the earlier *Opuscula* 8 and 7.
We [find what each proof still needs](#constructing-the-classes-without-a-table-of-partners)
from a reader who can authorize an inference, for instance the step
from one life-giving power to what Cyril’s singular names. Each
work keeps its own evidence. **One choice of permissions** must
work throughout.

We want a proof of the claim $q$ in every work and a proof of its
denial in none. We start with a finite stock $V$ of permissions.
For each act of interpretation $i$ we fix evidence $D_i$ and a
monotone signed closure $C_i$. A choice
$S\subseteq V$ lets us look for $q$ and its explicit denial in
$C_i(D_i\cup S)$. Failure of proof supplies neither a denial nor
a constructive negation. Write $P_i$ for the minimal choices
that establish $q$ and $N_i$ for those that establish its denial.
We obtain both lists by removing fixed evidence from local supports
and minimizing again.

For uniform support combine one positive route from **every** work.
For opposition a negative route in **any** work suffices. Keeping
only inclusion minima ($\min$) gives

$$
P=\min\left\{\bigcup_i p_i : p_i\in P_i\text{ for every }i\right\},
\qquad N=\min\bigcup_i N_i .
$$

**A choice works exactly when it contains some member of $P$ and
contains no member of $N$.** The separate positive witnesses fit
inside the choice precisely when their union does. If one work
has no positive route, agreement is impossible. If any work has
an empty negative support, opposition is unavoidable.

Suppose the editor specifies required permissions $L$ and permitted
ones $U$, allowing every choice in between, with $L\subseteq U\subseteq V$.
Add the required permissions to each minimal positive route. There
is a solution exactly when some $p\in P$ has $L\cup p\subseteq U$
and no $n\in N$ lies inside $L\cup p$. This candidate itself works.
Conversely every solution contains such a candidate, since shrinking
cannot introduce a denial. We can discard larger unions at each
step for the same reason. A smaller union proving the same acts
stays smaller or equal after every remaining addition. Extending
a proof can introduce opposition but can never remove it.

With arbitrary admissible assignments we must instead test whether
one of **those assignments** contains a positive minimum and avoids
all forbidden sets. The minima still describe the signs, but need
not themselves be admissible. For instance, a policy tying permission
for a gloss to acceptance of an objection could rule out the smaller
choice. Even without such a policy, if one act needs $x$ and objects
when both $x$ and $y$ are granted while another needs $y$, each has an unopposed
reading alone. Every joint proof forces a clash in the first.

### What would settle the early readings?

In the [pilot comparison of four works](../../casaubon/reception.py),
only *Opusculum* 7 needs a further permission to establish common
efficacy. We must read the essential activity as divine. To establish
divine reference throughout we must also let efficacy settle what
Cyril’s singular names. Of the two remaining permissions, only a
broad reading of the objections supplies a denial. Taking the
singular to name the activities in union can support a rival gloss
without excluding divine reference.

| Question and policy | Choices | Proof in every work | Unopposed in every work |
| --- | ---: | ---: | ---: |
| Same divine power | 16 | 8 | 8 |
| Divine reference | 16 | 4 | 2 |
| Divine reference with broad exclusion required | 8 | 2 | 0 |

In the last row, each choice that establishes divine reference
throughout also yields a denial in both early works. Deciding scope
separately lets us locate the clash. Reading only the objection in
*Opusculum* 7 broadly leaves the defence unopposed in 8. Reversing
the decisions moves the clash to 8. Neither objection supplies a
positive argument for the joint reading, and the later glosses
remain unopposed.

The [comparison with shortened excerpts](../../tests/test_reception_supports.py)
reveals a limit of all six questions. Wherever we narrow an
objection, we get the same answers as if we had omitted the clause
altogether. To tell whether a reader limited an objection or never
saw it, a historian needs a record of the clauses considered.
These permissions remain local to the experiment.

### Can efficacy single out the later glosses?

The difficulty for [van Loon’s account of a change of gloss](../history/command-and-touch.md#what-would-count-as-a-change-of-gloss)
is that the two analogies point the same way. If constancy of
power establishes divine reference, the fire in
[*Opusculum* 9, PG 91, 124C–125C](../../sources/_reception/command-and-touch.json#L136-L160)
and the iron in
[*Opusculum* 8, 101A–D](../../sources/_reception/command-and-touch.json#L23-L51)
would both establish it. Could several observations together
distinguish the later glosses?

The pilot already grants both later identifications of Cyril’s
singular with the divine activity. To see whether we can recover
them, we keep all the clauses but vary what we grant in two trials.

In the trial of the *Opuscula*, we let both analogies establish a
single divine efficacy. In [*Opusculum* 7, 85C–88A](../../sources/_reception/command-and-touch.json#L67-L95)
we now allow an [argument from cooperation](../history/command-and-touch.md#can-cooperation-establish-identity-of-power).
Even on the bodily reading, the united flesh can convey the power
displayed in the command. In both early works we take the singular
to name the activities in union and read the objections narrowly.

In a separate trial of the [reply to Pyrrhus, 344A–D](../../sources/_reception/command-and-touch.json#L105-L133)
we grant the same efficacy even if Maximus concedes the gloss for
argument’s sake. We can now withhold either later identification
independently while keeping the same account of what gives life
through command and touch.

We [compare the four closures](../../tests/test_guide_theory_routes.py)
on five questions common to both trials. We set aside divine
reference, the answer we want to recover, and the attribution of
essential activity to the flesh, which has no counterpart in the
trial of the reply.

The reply and 9 each support just three observations, all shared
by both early works. Touch gives life (`life-by-touch`),
command and touch display one divine power (`divine-both`), and
human activity persists (`human-activity`). Only the early works
support the other two. On our reading, the singular teaches union
(`shows-union`) and names the activities together (`union-referent`).

With both later endorsements withheld and no inference from power
to reference, divine reference remains open throughout. Each
endorsement restores the gloss in its own work alone, leaving all
five observations unchanged. If power alone settles reference, all
four works support the divine gloss regardless of either endorsement,
and the early works still support the joint gloss.

The [test for shared permissions](#when-do-shared-permissions-force-a-clash)
starts with a given stock of inferences. Here we can rule out
**any uniform monotone inference** from the five positive observations
to divine reference in the later works alone. Whatever combination
suffices in a later work is also present in each early one.
Monotonicity means that adding the two observations about union
cannot undo the inference.

In general, each work requiring the gloss must supply some observation
missing from each work where we withhold it. The observation can
vary with the pair. This condition also suffices. Let $R$ collect
the sets of positive observations requiring the conclusion and $F$ those where
we withhold it. Provided no $r\in R$ is contained in any $f\in F$
(equality included), accept $X$ exactly when it contains some
$r\in R$. This rule accepts every required set and all its extensions,
as any solution must, and accepts no forbidden set.

Even if we accept one later gloss independently, the same obstacle
remains for the other. A reader might appeal to the absence of
the joint gloss in the later records. But adding evidence for union
could then undo the inference. Counting an `OPEN` answer as a positive
exclusion would manufacture a distinguishing premise from silence
in this fragment. An actual denial would be additional evidence.

The use of an analogy might supply the missing evidence.
Suppose the speech boundaries at 344A–D put the appeal to the
Father in Maximus’s own explanation of Cyril’s wording. That would
break both inclusions for the reply alone. Merely mentioning the
Father would fail, since the objection in 8 at 108C–109A already
does so. Suppose also that at 124C–125C Maximus introduces the
change of medium expressly to explain the singular. If neither
early passage has either feature, the three common observations
together with **either** feature suffice to separate the later
works. These additions are hypothetical. The isolated cues cannot
establish them, and the possibility of separation cannot tell us
that Maximus endorsed the inference.

### Can two readings coincide in each text but differ under every common policy?

The [study of procession](../studies/13-procession.md) distinguishes
two claims about the Spirit’s origin. One counts a single principle,
or source, relative to the Spirit. The other identifies Father and
Son together as that origin. Neither Augustine nor the Quicumque
denies either claim in the passages we consider. Can we give the
two claims the same verdict in each text under a single policy?

A narrow reading of Augustine keeps the count while withholding
the identification drawn from the surrounding argument. In the
Quicumque the narrow reading takes the two complements distributively,
naming each contributor while leaving their joint mode open.

The collective policy admits the identification in Augustine and
**adds** joint origin to the two relations granted in the creed.
Even this disputed strengthening supplies no count in the creed.
Comparing both propositions under both policies takes us beyond
the seven registered phrases.

| Passage | Narrow policy | Collective policy |
| --- | --- | --- |
| Augustine, *unum principium* | Count supported, joint origin open | Both supported |
| Quicumque, *a Patre et Filio* | Both open | Joint origin supported, count open |

The two claims coincide in Augustine only if we read him collectively
and in the creed only if we read it narrowly. An editor can make
them indistinguishable in both texts only by switching policies.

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

The distinction between **adding** joint origin in the previous
trial and **replacing** the relations here matters when we
ask for common grounds. Both collective versions have the same
closure because joint origin yields each relation. By the opening
law no further pooling can distinguish them. Retaining the direct
relations would let John stand beside the creed on either reading.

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

When we pool several witnesses’ premises, can we cite a single
member of the group for every comparison in which the group takes
part? The [maximal group test](common-ground.md#a-test-on-maximal-groups)
allows a fresh choice of representatives for each comparison.
A fixed selection requires those choices to agree whenever the
same group of witnesses appears in two comparisons. For instance,
if we pool John 15:26 with Augustine’s *De Trinitate* V.14.15
on the Spirit’s procession from the Father, could the same passage
represent the pair on both readings of the creed known as the
*Quicumque*?

We divide finitely many witnesses’ names into nonempty blocks
and pool each block’s direct premises, or grants. A group of blocks
succeeds for a given affirmation or denial (a *sign*) if the grants
common to their pools prove it. Each admissible reading gives each
name finitely many grants and fixes a monotone closure under its
accepted rules. For each reading and sign we list the minimal
supports, the sets of available grants that prove the sign and
have no proper subset that does. By the common ground test, the
maximal nonempty groups of blocks whose pools contain a common
support are exactly the maximal successful groups. Every successful
intersection contains a minimal support by finiteness, and any
intersection containing one succeeds.

Give each maximal group a table with one column per block. For
each minimal support enter all combinations of names whose own
grants contain that entire support, choosing one name per block.
If any block lacks such a name, that support contributes no rows.

**A fixed selection preserving every success exists exactly when
we can choose one row per table with matching names in all shared
columns.** In other words, the natural join of these tables across
all groups, signs, and readings is nonempty.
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

On the distributive reading of the *Quicumque*, we record
procession from the Father and procession from the Son separately.
Of the two witnesses, only John grants the first relation directly.
On the collective reading used here, we replace both direct relations
with the claim that Father and Son together are the Spirit’s origin.
On our reading of Augustine’s argument, he alone shares that premise
with the creed. From it we infer procession from the Father. The
two tables therefore require different names in the same column.

The join fixes names alone. A hypothetical witness granting both
the direct relation to the Father and joint origin could stand
beside the creed on both readings by changing proofs. Requiring
one proof throughout would exclude that witness. At the other
extreme, preservation on **all original names** requires every
expansion of a maximal group to succeed with all members of its
blocks present together. Even on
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
argument by `birth` and `title` with the third record. Here one table
has no rows, whereas the two readings of the creed gave us two tables
with rows but no compatible choice.

The [finite checks](../../tests/test_reception_supports.py) compare
the join with direct enumeration of selections and forward closure
on every potentially successful group. In the three-passage example
two demands suffice to expose the conflict. When the editorial choice
concerns how to count, even checking every pair can miss it.

### An obstruction that every pair misses

The creed known as the *Quicumque* names the Father and the Son
as contributors to the Spirit’s procession. In *De Trinitate*
V.14.15 Augustine counts one principle relative to the Spirit.
Suppose we count contributors and principles in the same respect
of procession, allowing only one or two for each count. We can
accept both passages until an editor requires us to count as many
principles as contributors.

With the creed alone the editor can meet this requirement by counting
two principles. With Augustine alone the editor can meet it by counting
one contributor. Each pair of constraints admits an answer precisely
because the editor can choose differently in the two comparisons.

To see why all three constraints fail together, we can put the
possible counts in a table for each constraint. The editor’s two
rows give equal counts, both one or both two. Each text fixes
just one count. Restricting a row to one column forgets the other
count. Rows agreeing on overlaps combine by union. But when each
constraint offers a **family**
of rows, the choice that meets one constraint may fail another.
Neither of the editor’s rows satisfies both texts. The
[natural join and deletion test](../../casaubon/theory.py) return
the three constraints as an inclusion-minimal obstruction.

Allowing two contributors to constitute one principle restores
compatibility. The conflict thus depends both on counting in a common
respect and on the editor’s criterion of identity. To assess that
criterion we need to say what makes two eligible bearers count as one.

## What does the numeral count?

When we name the Father and the Son as sources of the Spirit’s
eternal procession, have we named one principle or two? Either
way, the Father and the Son are the bearers eligible to be counted,
and we count principles relative to the Spirit in that procession.
Together these choices fix a [count frame](../../casaubon/counting.py),
which specifies a finite set of eligible bearers of a common sort,
the axis of the count, the person relative to whom the claim is made,
and the respect in which it holds.

What varies is how we group the bearers before counting. Distinguishing
the persons gives two classes, while a stipulated common operation
gives one. Neither partition follows merely from two names.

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
the Father unrepresented. To certify a count, representatives must
cover every eligible bearer and no two may represent the same class.

If we only subdivide classes, the count cannot fall. On a fixed
frame each coarse class can be matched to a distinct fine class.
For each coarse representative, [Counting.agda](../../agda/Counting.agda)
uses coverage to find the fine class containing it. Representatives
of different coarse classes cannot fall in the same finer one.
This constructs the injection without a quotient type. A change
from eternal procession to temporal mission changes the frame
itself, so the Python comparison rejects it.

The prototype leaves the original count predicate intact. The
two names in the *Quicumque* still supply no count of principles, whereas
Augustine’s *unum principium* warrants the denial of two relative
to the Spirit even if we retain only the count. In our readings
of Augustine and Florence, naming Father and Son together as origin
predicts that denial as reliably as the count does. Only the count
explains the denial under the editor’s rule. Which criterion of
identity the passage supports remains a historical question.

A premise that predicts an answer can thus leave us unsure of
the grounds for it. That was the risk in shortening Cyril’s
Twelfth Anathema. A reader who accepts the inference from
crucifixion can recover suffering in any pool containing the
shortened confession. Knowing that each pooled conclusion has
an individual witness among the selected fragments still leaves
her unable to say which grounds two witnesses share. To cite
Cyril and Gregory directly for the event, she must keep the clause
the summary could spare and justify reading Gregory’s letter as
an assertion of the event.

**Reproduction**

The finite checks and the Agda proof check run from the repository root.

~~~sh
python3.12 -B -m unittest tests.test_structures tests.test_presentations tests.test_grounds_retained
python3.12 -B -m unittest tests.test_retained_profile
python3.12 -B -m unittest tests.test_reception tests.test_reception_supports
(cd agda && agda --no-libraries All.agda)
~~~
