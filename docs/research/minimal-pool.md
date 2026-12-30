# How much must each speaker report for the pooled Marian title?

In his Second letter to Nestorius, Cyril of Alexandria explains why
Mary is called *Theotokos*, Mother of God. Yet in that very explanation
he denies that the Word’s divinity began with her. How can Mary be
the mother of the Word, the Son of God, without giving his divinity
its beginning?

On the reading explored in [case 10](../studies/10-premises.md),
the title tells us whom Mary bore. Imagine asking two speakers
separately whether they can justify it. Each leaves the question
open. Yet B identifies Mary’s child with the Word and affirms that
the Word is divine. A contributes just one premise, that Mary bore
the child in his humanity. A listener who puts their premises
together can now say that Mary bore the Word in his humanity.
Since B also affirms the Word’s divinity, the title follows.

Suppose instead that A simply agrees with B about the child’s
identity. Each speaker gives the same verdict as before, and the
listener still counts one premise for A and two for B. Yet now
neither has said anything about a birth. Even a listener who knows
B’s whole argument needs to know **which** premise A supplied.

If each speaker must send a single message before hearing the other,
how much of the argument must that message convey? With any subset
of these three premises available to either speaker, each needs a
choice of eight messages for the listener to recover the joint
verdict in every case. Allowing speakers to affirm the Word’s human
birth directly leaves the minimum at eight. But if either speaker
can later challenge the step from the child’s birth to the Word’s,
the listener must be able to tell whether the birth of the Word had
independent support. That raises the minimum to ten.

The [contextual equivalence theorem](theory.md#the-smallest-report-for-arbitrary-pooling)
gives a test for what a report may omit. Imagine a table with a row
for each possible set of A’s premises and a column for each possible
set of B’s. Each entry gives the verdict after pooling the premises,
that is, drawing conclusions from the two sets taken together.
[Contextual.Pool](../../agda/Contextual.agda) proves that identical
rows can replace one another and that different rows require different
messages. In the opening exchange one column suffices to distinguish
the two rows for A. To see why, we need to separate what Cyril denies
from the premises the editor uses to establish the title.

## Whom did Mary bear?

In the closing explanation of *Theotokos* in Cyril’s Second letter to
Nestorius, the [indexed Greek excerpt](../../sources/catalog.json#L95-L109)
(`431`, `cyril-birth`) places τὴν ἀρχὴν τοῦ εἶναι under a denial.
On the catalog gloss, what Cyril denies is that the Word’s divinity
took its beginning from Mary. If *Theotokos* meant that Mary gave
divinity its beginning, the clause would count against the title.
On the editor’s reading it leaves the question of whom she bore
unanswered. The only premise the editor takes from this excerpt is
`!originates(mary,divine)`, where `!` marks a denial. The [indexed source](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted externally.

A premise accepted directly is called a **grant**. The three grants
we need for the affirmative argument come from the editor’s wider
account of the letter, [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
C says that Mary bore the child in his humanity, `born(child,mary,human)`.
I identifies him with the Word, `sameperson(child,word)`, and D affirms
the Word’s divinity, `god(word)`.

Under the [rules](../../casaubon/corpus.py#L68-L77), I lets us change
the name of the person whose birth C describes. In the resulting
claim W, `born(word,mary,human)`, the birth remains human. What
licenses the title is that the person born in this way is divine.
Combining W with D gives `theotokos(mary)` without making Mary the
source of his divinity.

The mapping deliberately withholds the title itself as a grant.
Otherwise a speaker could establish it without any of C, I or D,
and we would learn little about where the speakers need one another.

## What could a shorter report hide?

The two hypothetical speakers in the [original dialogue](../../sources/10-premises/dialogue.txt)
begin without documents, grants or readings. With C from A and D
from B, the title is OPEN both for B alone and for the pool. That
means the available premises and rules establish neither the title
nor its denial. What the speakers lack even together is I.

B now grants I for the duration of a supposition (`push`). The
shortened exchange below keeps the three grants and the questions
that show what I accomplishes. A plus sign introduces a grant, a
question mark asks what follows, and `A&B` asks the listener to
pool the speakers’ premises.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
B ? theotokos(mary)
A ? theotokos(mary)
A&B ? theotokos(mary)
```

The replay gives OPEN, OPEN, SUPPORTED. B can identify the child
but has supplied no birth, while A has supplied the birth but
neither the identification nor the divinity premise. The speakers
already need each other to establish W, the Word’s human birth.
Comparing their separate conclusions would miss that step and
with it the proof of the title.

Replacing A’s C with I leaves both private verdicts and both grant
counts unchanged. The repetition is deliberate. It lets us see what
happens when A confirms a premise B already has instead of filling
the gap in B’s argument. The pool now answers OPEN.

How different is that silence from a denial? In the original dialogue,
after the joint proof succeeds, A supplies N, the explicit denial
`!theotokos(mary)`. The pool retains the proof and now answers BOTH.
The origin of divinity remains OPEN because the speakers have
imported no document, including the passage in which Cyril denies
that origin. Ending the supposition with `pop` removes both I and N,
leaving the pooled title OPEN again.

At the earlier stage with I, [Conversation.neither](../../agda/Conversation.agda)
proves that neither speaker could derive the title alone. This is
a constructive negation of derivability. It shows how any proposed
proof from either speaker’s premises would lead to a contradiction.
Only A’s further commitment supplies the denial N.

## Which private states can share a message?

If the listener knows that B supplies identity and divinity, one
question to A about the birth will do. A faces a harder task when
sending a message before hearing B. Each speaker’s **private state**
is the set of grants that speaker accepts. Either may independently
choose any subset of the available grants, including none, and their
choices may overlap. Each sends one message determined solely by that
set. Even if the speakers use different codes, the listener must
recover the exact pooled verdict for every ordered pair, without
follow-up questions or a separate report of private verdicts.

Write letters together for a set of grants, so that ID means the
two premises B supplied in the opening exchange. With CID available,
eight messages suffice. Each speaker sends the subset itself, ∅, C,
I, D, CI, CD, ID or CID, and the listener checks whether the union
contains all three letters.

With only seven messages A would have to give two different subsets
the same report. Suppose they differ on C. With B supplying ID,
the pool supports the title exactly when A supplies C, whatever else
A holds. Yet the reader receives the same two messages either way,
since B’s contribution is fixed. For a difference on I,
B can supply CD, and for a difference on D, CI. Whatever letter A’s
report conceals, B can leave just that letter for A to supply. The
argument works equally well with the speakers reversed.

The eight messages amount to three bits, one yes or no for each
grant. A direct grant of W seems to call for a fourth bit. The local
mapping of the Catholic–Assyrian declaration (`1994`) under
[Union and Marian titles](../../sources/04-ephesus/case.json#L37-L48)
includes both W and the title. Our hypothetical trial admits only W
as an extra input.

Let B supply D alone. A’s silence leaves the title open, whereas W
completes the argument. So does CI. In fact, whenever A supplies
either W or CI, the birth is settled and the title turns entirely
on whether the pool contains D. No partner can tell W from CI by
asking about the title. For that question each speaker can therefore
encode W as CI and remove duplicates.

Whether D is present or absent, the speaker needs just four ways
to report what the grants contribute to the birth premise.

| Report | Private grants among C, I and W |
| --- | --- |
| ∅ | ∅ |
| C | C |
| I | I |
| CI | CI, W, CW, IW, CIW |

The five entries in the last row leave a partner the same task.
Encoding them together preserves the contribution of W while
discarding the distinction between a granted and a derived birth.
It licenses no inference from W back to C or I. And because a partner
can always withhold W, the three earlier tests still distinguish all
eight reports.

A denial works differently. Whatever A contributes towards a proof,
a partner who supplies CID without a denial can tell whether A also
supplied N. The verdict is SUPPORTED without N and BOTH with it.
Even in the presence of a denial, the earlier partners can still
expose every difference in positive support. Each speaker therefore
needs twice as many possible messages if either can independently
supply N. One extra bit suffices to double this alphabet of messages,
bringing the cost from three fixed bits per speaker to four.

## What if neither speaker can prove the title?

The opening exchange gives the reader information the eight-message
argument did without. Both speakers answer OPEN before they pool
their grants. Suppose we know this in advance and allow only the
positive inputs CID or CIDW. How much of each speaker’s evidence
must we still hear?

The promise excludes exactly one of the eight reports. Once W is
encoded as CI, a speaker who reports CID already proves the title.
All seven proper subsets remain possible, and the reader can still
test their union for CID. Even the partners used to distinguish
reports survive the restriction. ID, CD and CI each leave the title
OPEN alone and test respectively for C, I and D in the other report.
Thus seven messages per speaker are necessary and sufficient.

| Inputs | Promised pairs | Pooled OPEN | Pooled SUPPORTED | Messages each | With public counts |
| --- | ---: | ---: | ---: | ---: | ---: |
| CID | 49 | 37 | 12 | 7 | 3 |
| CIDW | 121 | 85 | 36 | 7 | 4 |

The extra exchanges in the second row arise because eleven private
sets can now leave the title open. W, CW, IW and CIW all join CI in
one report. Yet W does something unusual for a **single** grant.
Against D it proves the title where C alone fails, even though in
each exchange both speakers answer OPEN and each grants one premise.

The last column assumes that both speakers and the reader know the
two counts before any message is sent. Each count records distinct
direct grants at that voice, before inference or encoding. W counts
once, CI twice, and a grant repeated by the other voice counts at
each. The same message can now have different meanings at different
counts. For each count the speaker sends the index of the report
in the list for that count. The reader looks up the two reports and
applies the same union test.

With CID the lists for one and two grants each have three entries,
and the empty set stands alone. With CIDW the single grants give
four reports, C, I, D and CI (from W). Two grants still give only
CI, CD and ID because CW and IW encode as CI and DW already proves
the title. The only legal triple, CIW, also encodes as CI.

Could the speakers shorten the longest list by taking advantage of
what they know about each other’s counts? Fix both counts and look
at the rectangle of the verdict table that remains. Its rows are
A’s possible choices at the first count and its columns B’s choices
at the second. Within this rectangle identical rows can share a
message, as can identical columns. The reader can take the entry
where any two representatives meet, since changing either leaves
the answer unchanged.

Different rows still require different messages against a fixed
column that distinguishes them, and conversely for columns. Because
everyone knows which rectangle to use, the largest number of distinct
rows or columns in any rectangle determines the common alphabet size.
The argument requires only that the speakers choose independently
within each rectangle. The sets that leave the title open need not
be closed under pooling, as the example of C and ID shows.

Here one grant against two attains the bound. Among the legal
partners CI, CD and ID, C succeeds only with ID, I only with CD
and D only with CI. W succeeds with **both** CD and ID. So the
three rows for CID become four for CIDW, while the three columns
remain distinct and CW and IW merely repeat the CI column. Reversing
the voices forces the same minimum at the other speaker. The fourth
message is needed because W can do the work of CI at a count of one.
At a count of two, however, the reader can still receive exactly the
same report for CW and CI. What happens if the reader wants to know
how the speakers established the Word’s birth?

## Which birth proof survives in the report?

Suppose an editor adds W to the C and I already drawn from Cyril’s
union and birth passage. With a partner supplying D, the title still
follows. Yet the [dialogue](../../casaubon/dialogue.py#L116-L138)
now cites the Word’s birth directly. It records grants before applying
rules and keeps the first proof of each claim. An editor who **replaced**
CI with W would get the same display while losing the argument from
the identity of the child. The indexed denial about the origin of
divinity stays fixed in both trials.

Each speaker again chooses freely among CIDW, without N. We ask
about the birth step **within a proof of the title**. An OPEN answer
therefore has no route even if W alone is known. The [provenance
graph](../../casaubon/provenance.py) retains every enabled step, so
it can tell us whether the inference from CI survives alongside W.
We allow speakers to repeat one another’s grants deliberately, since
either may already hold what the other contributes. Pooling keeps one
local premise per signed claim. Ignoring names and turn numbers, two
voices granting W supply just one direct route.

| What the reader recovers | Messages per speaker | Birth contributions for each choice of D |
| --- | ---: | --- |
| Verdict | 8 | ∅, C, I, completed birth |
| Displayed birth route | 10 | ∅, C, I, CI, any set containing W |
| All available birth routes | 16 | Every subset of CIW |

These are three instances of the same contextual equivalence theorem.
All three observations depend only on the union. Knowing every route
determines the display, since it prefers W whenever both routes
succeed, and the presence of a displayed proof settles the verdict.
Thus the eight distinctions already forced by the verdict persist.
For each private value of D, the partner D separates CI from W in
the display. All four states containing W still agree against every
partner because the display then depends only on whether the pool
has D. This gives exactly five birth reports twice over.

To see what the display hides, consider the five contributions that
once shared the report “completed birth”. Each column gives a partner
and each cell gives the available routes. Since all three partners
supply D, the table works with or without a private D.

| Private birth grants | D | ID | CD |
| --- | --- | --- | --- |
| W | W | W | W |
| CI | CI | CI | CI |
| CW | W | W+CI | W |
| IW | W | W | W+CI |
| CIW | W+CI | W+CI | W+CI |

Against D alone, W and CI each yield a single proof by different
routes, while CIW yields both and displays W. The harder pair is CW
and IW. Both look just like W against D, but a partner who supplies I
completes the second route only for CW. Supplying C instead reverses
the result. The five rows are distinct, exhausting the possible
splits of each formerly shared report. With the other three birth
reports and the independent D bit this forces sixteen messages at
either voice.

There is a general reason why the last count recovers every grant.
Suppose the reader learns separately for each listed set of premises
whether the pool contains that entire set. For any grant in a set,
a partner can supply the rest of that set and withhold just that
grant. The answer for this set then reveals the speaker’s bit, even
if another argument already succeeds. Conversely, grants outside
the union of the listed sets never affect these answers. Here the
two sets WD and CID together cover all four grants. Each speaker
therefore needs four fixed bits and can simply send the subset.

What if the reader could ask about every consequence of a speaker’s
grants? The full set of claims that follow, including the grants
themselves, is called the **closure**. CI and CIW have the same
closure because CI already implies W. Even this complete account
of the consequences loses the distinction between granting W and
merely deriving it. How many questions will recover the distinctions
that remain?

## How many signs distinguish a system of reports?

For CID, a single question about support for the title distinguishes
all eight reports if we can vary the partner. The opening exchange
shows why we cannot simply put that question to each speaker and
combine the answers by **OR**, counting the title as supported if
either speaker can prove it. Neither C nor ID supplies a proof
alone, yet their union does.

How many questions would we need if the answers had to identify
each report on their own and we had to combine them by OR, question
by question? The same feature of the order on reports governs both
counts.

Pooling two reports gives their **join**, the least report that
contains the information in both. For CID this is simply union.
More generally, let $L$ be a nonempty finite join-semilattice, an
ordered set in which every pair has such a join. Write $x\le y$
when $x\vee y=y$. A **sign** is a yes-or-no test, a monotone map to
$0<1$, so adding evidence can turn a no into a yes but never the
reverse. A verdict pairs two independent signs, affirmation and
denial, in the order of increasing evidence.

A family of signs distinguishes **in context** if for every distinct
$x,y$ some partner $z$ gives different vectors of answers at $x\vee z$
and $y\vee z$. For the stronger requirement, the vectors must already
separate the states and each sign must preserve joins, meaning that
its answer on a join is the OR of its two answers. Such a sign is
called a join homomorphism.

The critical pairs occur where there is only one way up. An upper
cover of $m$ is an element strictly above it with nothing in between.
Let $M$ consist of the elements $m$ with exactly one upper cover $m^+$.
In a chain every two elements are comparable. Let $h$ be the largest
number of members of $M$ in a chain, zero for empty $M$.

**Claim.** The least number of signs is $|M|$ for separating join
homomorphisms and $h$ for contextual distinction by monotone queries.
With freely paired signs these cost $\lceil |M|/2\rceil$ and
$\lceil h/2\rceil$ verdicts respectively.

**Proof.** A partner can do very little to distinguish $m$ from
$m^+$. If $z\not\le m$, then $m\vee z$ lies strictly above $m$ and
hence, by finiteness, at or above the unique cover $m^+$. The two
joins coincide. If $z\le m$, the joins are just $m,m^+$. Thus even
in context some sign must distinguish the pair unaided. By monotonicity
that sign is zero at $m$ and one at $m^+$, hence one everywhere
strictly above $m$. In other words, $m$ must be a **maximal zero**
of the sign.

For a join homomorphism a nonempty zero set is downward closed and
closed under joins. It therefore has a greatest element, which must
be $m$ if $m$ is a maximal zero. Each member of $M$ thus requires
its own cut $b_m(x)=[x\not\le m]$. Conversely, each cut preserves
joins because a join lies below or at $m$ exactly when both arguments
do.

To see why these cuts suffice, suppose $x\not\le y$ and choose a
maximal $m\ge y$ with $x\not\le m$. By maximality every strict
successor of $m$ lies at or above $x$ and hence at or above
$m\vee x>m$. This makes $m\vee x$ the unique cover of $m$. So $m$
belongs to $M$ and its cut separates $x$ from $y$.

The same choice of $m$ explains how a general monotone sign can do
more work in context. Pooling with $m$ takes $y$ to $m$ and $x$
strictly above it. Any sign with a maximal zero at $m$ now separates
the joins, however many other maximal zeros it has. Together with
the argument for the critical pairs, this gives an exact test for
a fixed family of monotone signs. The family distinguishes in context
if and only if its maximal zeros together cover $M$.

No two distinct maximal zeros of one sign are comparable, so they
form an antichain. A chain of $h$ members of $M$ therefore requires
at least $h$ signs. To attain the bound, we group the elements of
$M$ by the length of the longest chain in $M$ ending at each element.
Comparable elements have different lengths, so the groups form $h$
antichains. For each group $G$ the sign $\bigwedge_{m\in G} b_m$
vanishes precisely at or below members of $G$. Its maximal zeros
are exactly the members of $G$ because they are incomparable.
Pairing signs gives the stated verdict counts, with a constant zero
for any spare sign.

**Realization by grants.** Which of these orders can speakers realize
by pooling grants? Grouping grant sets with identical rows gives
an ordered set of reports, the contextual quotient. When we admit
the empty grant set, its class is a bottom, an element below every
report. The three-element semilattice consisting of two incomparable
minimal elements and their join therefore cannot be the entire
quotient.

Conversely, if finite $L$ has a bottom, one fresh input per nonbottom
element suffices. Mapping each subset to the join of its elements,
with empty join bottom, takes union to join and reaches every possible
partner. Equal joins consequently give identical rows, while the
separating signs above distinguish unequal joins in context.

Because each constructed sign is monotone on input sets, we can
derive it with one rule for each inclusion-minimal successful set.
Each rule leads directly from those inputs to a fresh output sign,
so the hypothetical finite program is acyclic and uses no output as
a grant. Its vocabulary may grow with $L$. If both states and partners
must be nonempty, the same argument realizes any finite $L$ with
singleton inputs for **all** elements. The singleton semilattice
needs no questions. The cut embedding itself never requires a bottom.

On a four-element chain the three elements below the top form a
chain in $M$. Despite its four possible answers, one verdict fails
even in context because each of its two signs can change only once.

The eight CID reports, ordered by inclusion with union as join, are
easier to distinguish. The three members of $M$ are CI, CD and ID,
precisely the partners that tested the three letters. All three are
maximal zeros of the positive title, so one sign suffices in context.
Combining reports by OR still takes three bits, one for each of the
premises C, I and D.

## Which distinctions does the title leave out?

For the title alone a speaker can send the same message for W and CW,
although only CW includes the child’s birth. How much more must the
speaker convey if the reader wants to recover everything that follows
from the private grants?

With CIDWN available, we can describe each private closure by its
letters once we add W wherever CI occurs. The title follows exactly
from WD, and N remains independent. Of the eight subsets of CIW only
CI changes under this completion, becoming CIW. The four choices of D
and N thus give $7\cdot 4=28$ states, ordered by inclusion. Their join
is the completion of their union.

In the CIW factor, C and I each have a single upper cover, CW and IW
respectively. Each of those has only CIW above it, whereas the empty
set and W each have multiple covers. A cover in a product increases
just one factor by a cover, so a unique cover requires all other
factors at their tops. The four cases in CIW therefore occur with D
and N both present. D and N contribute one further case each.

All six resulting cuts are indispensable for OR. In context, CDN
below CDWN forces two levels, but the six elements fit into the two
antichains of a single hypothetical verdict.

| One hypothetical verdict | Members of $M$ |
| --- | --- |
| Positive maximal zeros | CDN CIDW CIWN IDN |
| Negative maximal zeros | CDWN IDWN |

The first sign tests for **both** support and denial of the title
(WDN) and the second for CI. Positive and negative here label the two
outputs of a hypothetical verdict. Neither has a historical attribution.
For instance, W and CW give the same immediate bits, but a partner
contributing I makes the second bit true only for CW. Because the two
rows of maximal zeros together cover $M$, the proof guarantees that
this one verdict distinguishes all 28 states across partners.

How far can a reader get with the [registered predicates and rules](../../casaubon/corpus.py)?
A fixed inventory of $n$ signed inputs allows at most $2^n$ private
subsets however many questions we ask. To distinguish all 28 closures
on CIDWN by ordinary atomic verdicts, **three questions are necessary
and sufficient**. Three pairs of states show why the reader has so
little help from a partner.

W and CW differ in closure only by C, and W and IW only by I. Since
both sides already have W, no partner can make the Word’s birth turn
on the missing letter. Nor is there a suffering premise with which to
use I. In the third pair, the empty state and N, the only difference
is N itself, which no rule consumes. In each case the original
difference is the most any partner can expose.

The reader must therefore ask about C, I and the title, up to sign.
Those questions also suffice. C and I are visible immediately, and
the title records N. To recover the remaining two letters the reader
can vary the partner. A partner supplying D alone tests for W through
support for the title, and one supplying W alone tests for D. The
tests still work when the verdict becomes BOTH.

The progression from [16 to 20 to 28 reports](theory.md#constructing-the-classes-without-a-table-of-partners)
measures what the reader asks of the same evidence. For each choice
of D and N the title treats W, CW, IW and CIW alike. Asking about C
separates the two states that include the child’s birth from the two
that lack it. Asking about I as well distinguishes all four.

Changing the reading of Cyril II’s union and birth passage would
alter the evidence itself. Replacing CI by a direct W would preserve
the title with D but lose the separate evidence for identifying the
child. Withholding I without supplying W would leave the title OPEN
on CD. Neither editorial trial alters the indexed denial about the
origin of divinity. The editor chooses the grants before we take
closure, and that choice stays fixed as we vary the questions.

## Can the reader first ask what is shared?

Imagine that two accounts of the birth agree about whom Mary
bore, but only one gives the argument from the child’s identity.
Before bringing in the Word’s divinity, a reader wants to know which
premises the accounts share. Suppose a report predicts the title
verdict for every partner and for every restriction considered
separately. Can it also predict the verdict after both operations?

Take CI and CIW as rival records of the first account. Their complete
closures coincide, since the editor’s rule `birth` already yields W
from CI. Consequently every partner gets the same title verdict
after pooling. Even a reader free to retain **any** subset of the
grants always gets OPEN on the title, since neither record contains
D. Now let the second account supply just W. Keep the grants the two
accounts share and let a third voice contribute D.

| First record | Pool with D | Retain W alone | Retain W, then pool with D |
| --- | --- | --- | --- |
| CI | SUPPORTED | OPEN | OPEN |
| CIW | SUPPORTED | OPEN | SUPPORTED |

The two middle columns conceal different things. Adding D
immediately lets CI do all the work of W. Retaining W alone exposes
a difference about birth, but the reader asked about the title.
Only the last column lets that difference decide the answer. If we
intersected **conclusions**, both records would contribute W and
the distinction would disappear.

### A criterion for any sequence of comparisons

The [pooling theorem](theory.md#the-smallest-report-for-arbitrary-pooling)
varies the partner, while the [restriction test](theory.md#how-much-must-accompany-the-conclusions)
varies what survives. We need both choices in the same test. Allow
all subsets of a fixed inventory as direct grants. Let $v$ give the
requested observations on a set of grants, taking closure only when
we ask for the answer. A summary suffices for every finite sequence
of unions and intersections with other sets **exactly when** records
$A,B$ with the same summary satisfy

$$
v((A\cap X)\cup Y)=v((B\cap X)\cup Y)
\quad\text{for every }X,Y.
$$

Necessity follows by making those two moves. For sufficiency, start
with the whole inventory as $X$ and the empty set as $Y$. Pooling
with $Z$ replaces $Y$ by $Y\cup Z$. Restricting to $Z$ replaces
both $X$ and $Y$ by their intersections with $Z$, by distributivity.
Thus every continuation has the displayed form. If several records
are summarized, replace one occurrence at a time, holding all other
branches fixed. This asks only for the final observations. There is
no requirement that a summary itself combine by OR or AND. The
criterion applies to any collection of starting records as long as
the reader may still choose any two sets for the test.

If the summary gives **full closure** and every finite record is
allowed, it suffices to test $A,A\cup\{g\}$ where $g$ is an eligible
grant already derivable from $A$. Each pair has equal closure.
Conversely, if two records have equal closure,
we can enlarge either to their union one grant at a time. Each new
grant already follows from the starting record and continues to
follow as the record grows. Agreement at every step therefore gives
agreement between the two starting records in every context.
[Contextual.Mixed.Observe](../../agda/Contextual.agda) proves the
criterion and its `Redundant` module proves this reduction. To use
the latter with CIDW, restrict closure to those four eligible inputs.
This loses no distinction between closures, since closing the retained
consequences again recovers the full closure. The observation can
still ask about the title, which lies outside CIDW.

There is a sharper way to see what the reader must remember. Call
a grant essential if adding it to some set changes $v$. Retaining
just that grant and pooling with the set that exposed it detects its
presence in any record. Conversely, union and intersection preserve
agreement on every essential grant. On a finite inventory we can
remove any remaining differences one grant at a time without affecting
the answer. Hence full closure fails precisely when an essential
grant can be derived in its absence. This last
argument needs the freedom to isolate a grant. A collection of whole
passages need not offer such a witness.

For the title, D exposes W, W exposes D, and ID and CD expose C and I
respectively. All four grants therefore matter, requiring sixteen
messages even though pooling alone took eight. Only W can already
follow in its absence. The [finite check](../../tests/test_warrant_contexts.py)
finds just CI and CID as the shorter records in such a pair. A reader
asking only whether the Word is divine can ignore W throughout,
since only D matters to that question. In Cyril’s argument for the
title, however, D is available from the outset.

### What can a whole passage test?

In [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
the editor records the child’s birth together with the identification
of the child as the Word. A reader who can cite the passage only as
a whole cannot use it to supply a missing birth while asking whether
another witness supplies the identity. Does any other passage let
the reader make that distinction?

Keep all sixteen possible starting records. At each step the reader
may pool with one registered passage or retain what the record shares
with it. For this count we take all the passage’s direct grants in
CIDW together, ignoring everything outside those four letters, even
a direct affirmation of the title. The observation is whether the
title follows from the resulting grounds. The unrestricted theorem
still gives a sufficient test, but its necessity argument assumes
that we can choose $X$ and $Y$ independently.

Instead start with the pair consisting of the whole inventory and
the empty set. Apply the updates for $X,Y$ above using only permitted
passages. A summary suffices **if and only if records with the same
message agree on every reachable pair**. Agreement suffices because
each legal sequence acts as $(A\cap X)\cup Y$ for its accumulated
pair. Conversely, each reachable pair
comes with a sequence that realizes it, including the empty sequence
for the initial pair. The two sets in a pair need never occur as
passages themselves. The `Permitted` module of
[Contextual.Mixed.Observe](../../agda/Contextual.agda) proves both
directions for any fixed family. A report can simply name the class
of records agreeing on all these observations.

The [finite check](../../tests/test_warrant_contexts.py) finds a minimum
of **12 messages** for the 16 records. Grouping records by their title
answers after at most zero, one, two and three moves gives respectively
**2, 6, 10 and 12 classes**. Each round separates two records if some
permitted first move takes them to different classes of the preceding
round. A fourth round leaves every class intact, so no continuation
can distinguish the records still grouped together.
The only mergers pair a record lacking both C and I with the same
record plus I, one pair for each choice of D and W.

To see why those four pairs survive, follow the difference in I
until it disappears. While C is absent, I cannot affect the title.
An intersection cannot introduce C, and the first passage that
supplies C also supplies I, erasing the difference. Both Cyril and
[Chalcedon’s final confession](../../sources/05-chalcedon/case.json#L10-L24)
couple the two grants this way. They are the only registered sources
of C.

Three passages suffice to distinguish everything else. Chalcedon
(`451`) gives CID, while [Constantinople II](../../sources/06-one-nature/case.json#L12-L35)
(`553`) gives IW in Anathemas 2–3 and D in Anathema 10. Retaining
D and then adding IW tests D. Retaining IW and then adding D
tests W, since the restriction removes C. Retaining CID and adding D
tests whether C and I were both present. That leaves the speaker
who grants the child’s birth but says nothing about his identity.

### Why does the birth alone take three moves?

Compare an empty record with C alone. To make the title turn on C,
we must supply I without also supplying C. Of the five passage
projections (the empty set, D, DW, CID and IW), only IW will do.
But IW gives both records an independent route to the title as soon
as D is available. To make C decisive we must subsequently remove W
by intersection, and neither that intersection nor the supply of IW
can introduce D. We need a third move.

Supply Anathemas 2–3 and the records become IW and CIW. Retaining
what each shares with Chalcedon’s final confession leaves I and CI.
Now supply Anathema 10. On ID the title remains OPEN, whereas on
CID it is SUPPORTED. The order of the three moves need not be
unique. We could have supplied D at the outset because Chalcedon
would have preserved it.

The reachable pairs tell us which comparisons are possible, but
their two constituent sets need not be citable. How long a sequence
could a different collection require? On an inventory of $n>0$
grants, **at most $n-1$ moves suffice to distinguish any pair that
can be distinguished**, without using a passage twice. Each passage
has a fixed, decidable set of grants. Either operation with it is
available at every step on both records. The observation depends
only on the final set of direct grants. It may take closure there,
but it cannot inspect the history of citations.

Read a distinguishing sequence backwards. Initially every coordinate
is still visible. A union fixes the coordinates in its passage as
present, while an intersection fixes those outside its passage as
absent. If later moves have already fixed all the coordinates a move
would fix, delete it. Otherwise set aside the newly fixed coordinates
and continue. Each surviving move accounts for at least one new
coordinate, and at least one must remain free for the starting
records to give different answers. Repeating the same operation with
the same passage would therefore be redundant. Using the opposite
operation with it would fix every remaining coordinate and erase
the distinction.

With no coordinates there is only one record, so no sequence can
distinguish two inputs. For each positive $n$ the bound can be attained.
Allow just singleton passages and ask whether all grants are present.
Starting with one grant against none requires supplying each of the
other $n-1$ grants, and those supplies suffice. In
[`Permitted.Inventory`](../../agda/Contextual.agda), `short-separator`
constructs a permitted sequence whose certificate gives both the
length bound (`bound`) and the exclusion of repeated masks (`distinct`).

For Cyril the three moves isolate the contribution of C even though
his passage couples it with I. Can we reverse the test and isolate I
when C is missing?

If every intersection returns a verdict, there is an exact condition
for restoring all sixteen distinctions while keeping those three
passages available. Some passage must supply **C without I**.
The argument about the first supply of C
proves necessity. For sufficiency, add that passage, retain CID and
add D. Even if the passage also supplied W, the restriction removes
it. The title now turns on the original I alone. Treating the birth
clause in Cyril as separately citable would provide just such a
passage. That hypothetical division changes what one can ask of
another witness while leaving the reading of the whole letter intact.

### When is there enough in common to compare?

Suppose a witness identifies the child with the Word but says nothing
else about the argument for Mary’s title. What would an editor lose
by omitting that identification? On the preceding account, nothing
the title verdict could reveal. Retaining what the witness shares
with [Anathemas 2–3 of 553](../../sources/06-one-nature/case.json#L12-L15)
leaves I before the omission and an empty record afterwards. Both
leave the title OPEN. Yet only the first comparison can point to
something the witnesses affirm together.

Consider an editor who requires at least one shared direct grant in
CIDW to make a comparison. An attempt that fails this requirement
ends with the answer **unavailable**. Pooling remains possible at
every live stage, even from an empty starting record. Now the same
passage gives OPEN on I and is unavailable on the empty record.
The distinction concerns the editor’s grounds for proceeding. It
changes neither what Cyril affirms nor what the council requires.

The [partial response bound](theory.md#what-if-a-reader-cannot-accept-a-test)
explains why the editor must distinguish a missing answer from OPEN.
Here each move can change which comparisons the reader can make
next. The guarded criterion in [`Contextual`](../../agda/Contextual.agda)
therefore checks the verdict and the availability of each further
comparison after every ordinary sequence of supplies and retentions.
Pooling Anathemas 2–3 with an empty record, for instance,
lets the reader compare the result with Chalcedon on the strength
of I. But that I came from the council. What can the success of
such a comparison tell us about the starting witness?

**When one shared grant suffices, retentions alone reveal every
difference in availability.**
Two records give the same
guarded responses exactly when they agree on the ordinary verdict
after every permitted sequence, including the empty one, and on
whether anything remains after every **nonempty** finite sequence
of permitted retentions alone. The editor never asks whether the
starting record contains anything before a passage is named.

To see why this suffices, consider a proposed comparison with $Z$
after any sequence that both readers have completed. In the ordinary
form $(A\cap X)\cup Y$, the grants in $Y$ came from supplies and
survived every retention subsequent to their introduction. Any one
of them in $Z$ admits the comparison for both readers. Otherwise
it succeeds precisely when $A\cap X\cap Z$ is inhabited. Dropping
the supplies and keeping the retentions in order, including the
last one with $Z$, tests just that condition. An earlier refusal
in this shorter sequence settles it negatively because further
intersections cannot restore a lost grant. Thus the original attempts
stop together or proceed together, and wherever they proceed the
ordinary verdicts give the answers.

Conversely, the editor can try each sequence of retentions alone.
Reaching its end without a refusal means exactly that a grant
survived. Recovering ordinary verdicts even beyond a refusal takes
one more observation from the earlier guarded criterion. At the
first common refusal both ordinary intersections are empty. Every
continuation therefore acts on identical records. The necessity
proof in [`Permitted.Guarded`](../../agda/Contextual.agda) uses
decidable nonemptiness at legal prefixes. Only the proof continues
an ordinary sequence past a refusal.

For the five passage projections the [finite check](../../tests/test_warrant_contexts.py)
finds **10 classes** by availability alone. Successive intersections
add only I and W to the five possible masks, since CID and IW
isolate I while DW and IW isolate W. Together with D these give
eight possible answers about three individual grants. Only CID
can detect C, and it does so only when both I and D are absent.
That splits two of the eight classes, one for each choice of W.

The **12 classes** of ordinary verdicts miss precisely the four
pairs differing in I with C absent. Since availability detects I,
the two tests together distinguish all **16 records**. Comparing
every pair confirms that this partition coincides with the one
obtained by following the guarded moves directly. Those moves give
**2, 11 and 16 classes** at depths zero, one and two. How can two
moves suffice when distinguishing C from an empty record took
three? The comparisons just described already locate I, W and D.

That leaves C. If I is present, retain CID and supply D. With W
removed, the title turns on C. If I is absent but D is present,
supply IW and retain CID, again leaving C to decide the title.
When both I and D are absent, the availability of CID itself tests
C. Thus an editor can recover every grant without dividing Cyril’s
passage. The reader can choose among these tests because the same
message must answer them all.

CW and IW show why one move can fall short. Both contain W and lack D,
so pooling succeeds on the title exactly when the passage supplies
D. Every available retention leaves the title OPEN, and the same
passages meet both records. Retaining Chalcedon’s CID first leaves
C and I respectively. Only the second can now be compared with
Anathemas 2–3.

### What must the witnesses share?

An editor might object that agreement on the child’s identity is
too slight a basis for comparing accounts of his birth. Requiring
a second point of agreement and insisting that the witnesses mention
the child’s birth both answer that objection. Yet the two policies
break opposite directions of the preceding argument. In each trial
the editor counts only direct grants in CIDW and leaves pooling free
until a refusal ends the attempt.

**Require two distinct grants.** Compare the empty record with I.
No succession of retentions can give either record two grants, and
the ordinary title verdicts agree throughout every experiment because
any passage supplying C also supplies I. Now supply D from Anathema 10
and retain what each record shares with Chalcedon’s final confession.
Chalcedon preserves D in one case and ID in the other. Although both
ordinary answers are OPEN, only the second comparison can proceed.
The editor has made the omitted identification visible by contributing
the other point of agreement.

The difficulty is that neither I nor D alone would have sufficed.
For any **monotone** policy, adding grants to an acceptable set keeps
it acceptable. To carry the earlier sufficiency proof through, suppose
also that whenever a union is acceptable, at least one of its two
parts is acceptable. At the proposed comparison with $Z$ the union is

$$
(A\cap X\cap Z)\cup(Y\cap Z).
$$

If the first part suffices, agreement on retentions alone gives the
other reader an acceptable first part. If the second suffices, both
readers have it already. Monotonicity then admits the whole comparison
for either reader. Thus ordinary verdicts and retention tests together
still determine every guarded response. The two-grant trial shows
why monotonicity alone cannot guarantee this inference.

**Require both I and D.** Suppose the editor wants to know whether
two accounts identify Mary’s child with the Word and affirm the
Word’s divinity. These are two of the premises in the
[reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L15).
Even two shared grants such as I and W would now fall short. The
union of I and D passes where each alone fails. Does that failure
of the union test matter if the editor can cite only certain passages?

Begin with the [two passages of Chalcedon](../../sources/05-chalcedon/case.json#L8-L24)
in the mapping of `451`. The exclusions contribute nothing within
CIDW, while the final confession contributes CID. A comparison with
the exclusions always fails. Repeated comparison with the confession
succeeds exactly when the starting record contains ID.
Supplying the exclusions leaves this distinction intact, and supplying
the confession gives everyone both grants. Thus no supply can
separate records that agreed on all comparisons by retention alone.

For **any fixed family of passages** under a monotone policy,
we can replace the union test with an exact criterion. Call two
records equivalent if the editor admits their final intersections
in exactly the same nonempty sequences of permitted retentions.
This equivalence determines
availability throughout every mixed sequence for every starting
pair **if and only if supplying each permitted passage preserves
the equivalence**.

Indeed, retaining a passage already preserves equivalence. Any test
on the resulting records is a test on the originals with that passage
retained first. If supply also preserves equivalence, induction keeps
the two records equivalent up to each proposed comparison, whose
availability is itself a single retention test. Conversely, begin
with a supply, which both readers can always make. Try any sequence
of retentions from there. Since intersections only shrink the record,
monotonicity makes admission of the final intersection equivalent to
success throughout that sequence. Agreement on which sequences can
be completed therefore gives equivalence after the supply.

The [proof](../../agda/Contextual.agda) (`stable-sufficient` and
`stable-necessary`) concerns availability alone. If the report also
recovers ordinary verdicts after every permitted sequence, it gives
the verdict wherever the editor can proceed (`stable-responses`).
The converse about availability requires no access to verdicts after
a refusal.

Now allow [Anathema 10 of `553`](../../sources/06-one-nature/case.json#L31-L34)
as well. Its D makes the difference between silence and I visible
again. Supply D and retain CID. The empty record yields D and meets
a refusal, while I yields ID and the editor can proceed. Neither
record establishes a birth, so both ordinary answers are OPEN.
Indeed their ordinary title answers agree after every sequence in
either family, since the only supply of C brings I with it.

The [finite check](../../tests/test_warrant_contexts.py) compares all
256 ordered pairs of the sixteen records. Retentions alone give the
same two classes in both families. Independently following permitted
moves until no further pairs separate gives two availability classes
with Chalcedon alone and three with Anathema 10. The extra passage
divides the records lacking the conjunction according to whether
they already contain I. An editor who extracts just the identification
from Cyril can therefore show what it contributes by citing another
council’s affirmation of divinity. If the editor insists on citing
Cyril’s whole passage, it already supplies both I and D. The trial
explains the cost of omitting I from a partial report without
attributing any silence about divinity to Cyril.

**Require C.** Even when the editor can predict every refusal,
how much of the argument beyond it can be reconstructed? Restore
the five passage projections and require agreement on the child’s
birth. This policy passes the union test, since C must occur in
one of the parts. Return to CI and CIW, the two
accounts of the birth before we supply divinity. Every permitted
retention either lacks C and ends both attempts or uses CID and
removes the difference in W. Until then, pooling preserves CI, which
already yields W by `birth`. Hence even an arbitrarily long guarded
exchange gives identical responses. The [finite check](../../tests/test_warrant_contexts.py)
confirms this by refining pairs of all sixteen records under the five
passage projections until the relation stops changing.

Yet retaining IW from Anathemas 2–3 leaves two different ordinary
records, I and IW. Both lack C. If we could continue past that common
refusal, supplying D from Anathema 10 would give OPEN on ID and
SUPPORTED on IWD. By insisting on a shared statement about the child,
the editor has excluded the very comparison that could reveal an
independent statement about the Word.

The [proof for monotone policies](../../agda/Contextual.agda)
(`Permitted.Guarded.Admission`) separates what we can recover.
Guarded responses always tell us whether the final intersection in
a nonempty sequence of retentions is acceptable, since acceptance
there entails acceptance at every earlier comparison. To recover
ordinary verdicts as well, we need agreement **at the first common
refusal and after every permitted ordinary continuation**. With
admission decidable at live stages, this covers precisely the cases
the guarded answers leave unseen. Equal rejected records suffice,
as they did for the empty intersection. Equal verdicts at the moment
of refusal alone do not.

Restore D, which Cyril’s passage already supplies, and the same
problem arises for CID and CIDW. Both now prove the title from the
outset, yet a requirement of C still bars the comparison with
Anathemas 2–3. To see what that requirement costs, let us return
to the editor who accepts a single shared grant and ask what the
fuller records disclose.

### Does the distinction survive the whole passage?

In the [comparison with the declaration of 1994](theory.md#can-we-still-tell-whether-the-witnesses-share-a-proof-of-the-title),
the editor of `431` leaves W to inference. The [declaration’s mapping](../../sources/04-ephesus/case.json#L37-L48)
grants W, D and the title itself. Of those three, only D is a direct
grant in the registered letter. If we also enter W directly in the
letter, the common premises establish the title where they previously
left it OPEN. Both readings preserve Cyril’s denial about the origin
of divinity. With [Chalcedon’s final confession](../../sources/05-chalcedon/case.json#L10-L24)
(`451`) the answer stays SUPPORTED because the witnesses already
share CID. These comparisons use the full document mappings and
instantiate the fixed comparison in the theory guide.

Within CIDW the whole of `553` shares ID with Cyril on the shorter reading and
IDW on the fuller one, so the verdict changes from OPEN to SUPPORTED
as it did with `1994`. The council’s own affirmation in Anathema 6
is absent from both records of Cyril. What matters here is that
the council distributes the other premises across passages. Limit
the reader to Anathemas 2–3 and 10. Pooling either passage with
Cyril leaves both readings sufficient, while retaining only what
either shares with Cyril leaves both OPEN. Yet comparison with
Anathemas 2–3 preserves I in one case and IW in the other. Pooling
those common grounds with Anathema 10 supplies D, so only the second
argument succeeds.

The editor who admits the first comparison has learned too little
to credit Cyril with an independent attribution of birth. I alone
admits it, and both readings leave the title OPEN at that point.
Instead of supplying Anathema 10, retain what remains in common
with the declaration of 1994. Its projection DW excludes I. Now
the shorter reading meets a refusal and the fuller one gives OPEN
on W alone. The two continuations expose the same editorial choice
in different ways. One supplies the divinity needed to prove the
title, while the other asks whether a shared premise about birth
survives without the identification of the child. For [451](https://www.papalencyclicals.net/councils/ecum04.htm)
and [553](https://www.papalencyclicals.net/councils/ecum05.htm) we
consulted the local mappings alone.

The historical choice turns on whether Cyril independently attributes
human birth from Mary to the Word. The indexed denial cannot settle
that question. A positive clause naming the Word as the one born in
the flesh would warrant reconsidering the shorter record. A reader
who instead enters the title itself directly in both witnesses would
already have a common affirmation with `1994`, whatever the grounds
for W. These are editorial alternatives. The comparison uses the local
mappings alone and changes neither letter nor declaration.

## What if one speaker withdraws permission?

So far the rule allowing CI to establish W has stayed in force.
Yet a reader might accept the identity of the child and still
ask what warrants attributing this particular birth to the Word.
Could the report already sent answer that objection?

Both speakers initially accept all the rules. Once they have sent
their messages, either may publicly withhold one specified rule.
The reader then starts again from the union of the direct grants,
using only rules both speakers still accept. The
[comparison on common grounds](theory.md#what-if-the-inference-itself-is-in-dispute)
also requires agreement on the grants, which would lose the division
of labour in case 10. Here either voice can contribute a premise
and either can veto an inference. If one voice’s permission sufficed,
the other speaker would keep the rule in force. The veto is a
hypothetical condition outside the dialogue language.

In the shortened exchange, withholding `birth` leaves C with A and
ID with B. The pool still has CID, but the proof stops before W.
To see what the old message hides, let A supply CI and B supply D,
then compare that exchange with one in which A supplies CIW.
Before the veto A’s two presentations have identical closure and
both pools support the title. After the veto, CI leaves the title
OPEN with this partner, whereas CIW keeps it SUPPORTED. Carrying W
forward as a premise from the first proof would silently give the
shorter reading the independent warrant at issue.

The same difference survives when we restore the rest of `431`.
The indexed denial about the origin of divinity stands in both
readings. Withholding `title` instead leaves both readings able to
establish W and neither able to prove the title. By contrast, the
full [mapping for `1994`](../../sources/04-ephesus/case.json#L37-L48)
grants the title itself, so it survives either veto. For the
[declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
we consulted only the local mapping. The trials concern how an editor
records the argument and attribute no veto to either witness.

### When does the old report suffice?

The [row theorem](../../agda/Contextual.agda) applies directly if
we take the observation to be the pair of verdicts before and after
withdrawal. Since the choice comes after the messages, the reader
must be able to recover either answer from them. Two states may
therefore share a message exactly when they agree in both tables
against every partner. To decide whether any old class splits, we
can use the maximal zeros introduced above, this time on the direct
grant sets themselves.

**Criterion.** Allow every subset of a finite inventory at either
voice. For each monotone sign of the later verdict, consider every
inclusion-maximal grant set that fails to establish it. The original
row report suffices exactly when **each such failure is the greatest
member of its original class**.

**Proof.** Equal rows stay equal when we add the same grants to both
states. In particular, the union of two equivalent sets belongs to their
class, so each finite class has a greatest member. If a maximal
failure has a strictly larger equivalent set, the latter succeeds even
with the empty partner.

Conversely, suppose a partner separates two equivalent sets on a later
sign. After adding that partner we still have two equivalent sets,
a failure $F$ and a success $S$. Extend $F$ to a maximal failure
$M$. Adding $M$ to both gives equivalent sets $M$ and $S\cup M$.
The latter succeeds by monotonicity and therefore strictly contains
$M$. This proves the criterion.

One extra grant always suffices to witness a split. If $L$ is a
strictly larger set equivalent to $M$, choose any $g$ in $L\setminus M$.
Adding it to both leaves $L$ unchanged, so $M\cup\{g\}$ still has
the old row of $M$. Maximality makes that one addition decisive
for the later sign.

Without `birth`, support requires WD. The two maximal failures omit
just W or just D. The first contains CI, so it can conceal the
addition of W. The second already contains W and adding D changes
the original verdict. Without `title`, even the entire inventory
fails to prove the title, so the only maximal failure is already
greatest. Denial is independent throughout. Where N is available,
its one maximal failure lacks just N, whose addition changes the
original verdict even with an empty partner.

| Inputs | Rule withheld | Changed pairs | Later alone | Both stages |
| --- | --- | ---: | ---: | ---: |
| CIDW | `birth` | 27 | 4 | 10 |
| CIDW | `title` | 171 | 1 | 8 |
| CIDWN | `birth` | 108 | 8 | 20 |
| CIDWN | `title` | 684 | 2 | 16 |

The last two columns count messages per speaker. Losing `title`
changes more verdicts but requires no extra information because
positive support disappears uniformly. Losing `birth` leaves the
reader who wants only the later answer with two questions about
support. Was W granted, and was D granted? A partner can test each
by supplying the other. To recover both stages, the old CI row in
the birth table splits into CI alone and the four entries containing
W. Together with the other three rows that gives five possibilities,
each with or without D. Independent denial doubles the message counts
and quadruples the changed pairs because either speaker can supply N
without concealing a loss of support.

Asking about C alongside the original title also took twenty messages
with N. The coincidence hides a difference in what the reader learns.
W and CW disagree on C but survive the same vetoes. CI and CIW agree
on C yet separate when a partner supplies D and withholds `birth`.

## Exhaustive check

| Inputs | States each | Pairs | Messages each | OPEN | SUPPORTED | OPPOSED | BOTH |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CID | 8 | 64 | 8 | 37 | 27 | 0 | 0 |
| CIDN | 16 | 256 | 16 | 37 | 27 | 111 | 81 |
| CIDW | 16 | 256 | 8 | 85 | 171 | 0 | 0 |
| CIDWN | 32 | 1024 | 16 | 85 | 171 | 255 | 513 |

Allowing W raises the number of SUPPORTED pairs from 27 to 171,
yet CID and CIDW both require eight messages per speaker. Many more
pairs can complete the proof because a speaker can now contribute W
directly. Every such contribution fits an existing report.

Adding N to either inventory leaves the OPEN and SUPPORTED counts
intact because those two columns count precisely the pairs in which
both speakers withhold N. For the remaining pairs the reader still
needs to know whether the title has support. That is what separates
OPPOSED from BOTH.

The [test](../../tests/test_inquiry_minimal_pool.py) runs a fresh
dialogue for each ordered pair, declaring both speakers even for
empty subsets. It compares every answer with the prediction of the
private code and counts distinct full rows and columns separately.
At each voice it also checks the distinguishing partners for every
pair of states. For CID and CIDW it also asks both private questions
before pooling, keeps just the pairs with two OPEN answers and counts
distinct rows and columns again within every pair of grant counts.

For the 256 ordered CIDW pairs the test also compares the displayed
title proof with provenance on the same pooled inputs. At a limit of
two proofs per sign neither sign is truncated. Of the 171 supported
pairs, 63 use W alone, 27 use CI alone and 81 admit both. Thus the
144 displays of W conceal 81 opportunities to recover the inference
from identity. The other 85 pairs are OPEN.

The [withdrawal test](../../tests/test_grounds_weakening.py) uses
the last two inventories, exhausting 256 and 1,024 ordered pairs
respectively for each rule. It checks the later and paired rows,
the maximal failures of each sign and the counts printed above.
The mixed comparison checks all sixteen CIDW records against every
retained set and every further contribution. It independently refines
the verdict classes by both operations until no further pair separates.
All four test modules run offline from the repository root.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_pool tests.test_structure_join tests.test_grounds_weakening tests.test_warrant_contexts
```

[Pooling.agda](../../agda/Pooling.agda) rules out recovering the pooled
verdict from personal title verdicts alone. For CID,
`TitleObservations.reconstruct` shows how answers about the three
premises recover pooled support, and the omission trials show why
each named question matters. Once W is admitted, even those answers
together with the personal title verdicts can miss the difference
between W and silence, as `WordBirthObservations.noOriginalPredictor`
shows. `PooledTitle.affirmation` characterizes pooled derivability,
and `Contextual.Pool.lower` gives the general constraint on encoders.
The numerical minima, the trials with N and Python’s choice among
birth proofs lie outside those Agda results. Forward closure and
backward certificates share inputs. Agda checks the emitted contexts.
[Agreement](../../agda/Agreement.agda)
proves the equivalence of restricting rules and guarding them with
input permissions. The withdrawal criterion is a paper proof.

The [proof guide](../laws/Conversation.md#which-questions-recover-the-pooled-proof)
leaves open how much a speaker must send if any encoding is allowed.
The [coordinate check](../../tests/test_structure_join.py) tries all
25 ordered pairs of monotone bits on the four-element chain. For
CIDWN it computes the 28 closures from all 32 inputs and checks the
two groups in the hypothetical verdict table against the maximal
zeros of the two signs. Comparing rows over all 32 partners shows
that dropping even one maximal zero loses distinctions. Removing
any individual OR cut merges its index with its cover. The general
bounds are paper proofs.

In the opening exchange the listener needed to hear whether A
supplied the child’s birth or simply agreed with B about the child’s
identity. The eight messages per speaker preserve that distinction
when all subsets of CID are available. If B supplies divinity alone,
the same eight messages can distinguish a direct affirmation of the
Word’s human birth from silence. As long as both speakers accept
the inference from CI to W and neither can supply N, the listener
can leave the grounds of W unspecified.

Two different questions raise the minimum to ten. To decide whether
a proof would survive a veto on the inference from CI, the listener
must know whether the speakers have independent grounds for W. The
same information determines which route the dialogue displays,
since it gives priority to a direct grant. Neither answer reveals
whether the argument from the child’s identity is **also** available
when W is granted. Recovering every available route takes sixteen
messages. The reader who may first restrict the evidence and then
pool it needs the same sixteen even for the title alone, since each
grant can become decisive once the others have been set aside.

These hypothetical distributions of premises establish neither
historical attribution nor a minimum for interactive questioning,
other grants or fully attributed proofs. Whether Mary’s title
identifies whom she bore remains a question for the reader of
Cyril’s letter.
