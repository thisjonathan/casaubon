# How much must each speaker report for the pooled Marian title?

Can two speakers justify calling Mary *Theotokos* when neither can
do so alone? In [case 10](../studies/10-premises.md), B identifies
Mary’s child with the Word and affirms the Word’s divinity. If A
affirms that Mary bore the child in his humanity, the two can complete
Cyril’s argument together. If A merely repeats the identification,
the title remains open. In either exchange the reader hears the same
private verdicts and counts one premise for A and two for B. What
the counts conceal is **which** premise A supplies.

When either speaker may hold any subset of the three premises, each
needs eight possible messages for the reader to recover even the
pooled verdict on the title alone. Yet allowing a fourth premise,
the Word’s human birth, leaves the minimum at eight. A speaker who
grants that birth directly leaves a partner just as much to supply
as one who affirms both the child’s birth and his identity with the
Word. In either case support for the title turns on the Word’s
divinity. But if a speaker can later question the inference from
the child’s birth to the Word’s, the reader needs to know whether
the latter had independent support. The minimum then rises to ten.

The [contextual equivalence theorem](theory.md#the-smallest-report-for-arbitrary-pooling)
explains how to count these messages. Each private state determines a row of pooled
answers, one for every possible partner. Two states can share a message
exactly when their rows agree. [Contextual.Pool](../../agda/Contextual.agda)
proves that states with identical rows can replace one another and
that distinct rows require distinct messages. The converse problem asks
which systems of reports can arise this way and how many questions suffice
to distinguish their members. In the Marian argument much depends on
whether the reader can ask separately about the child’s birth and
identity.

## Whom did Mary bear?

In the closing explanation of *Theotokos* in Cyril’s Second letter to
Nestorius, the [indexed Greek excerpt](../../sources/catalog.json#L95-L109)
(`431`, `cyril-birth`) places τὴν ἀρχὴν τοῦ εἶναι under a denial.
On the catalog gloss, Cyril denies that the Word’s divinity took its
beginning from Mary. The clause would count against the title if
*Theotokos* asserted such an origin. The editor, however, takes the
title to identify the person Mary bore and records only
`!originates(mary,divine)` for this excerpt. The [indexed source](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted externally.

The affirmative case rests on three of the grants in the wider
mapping for [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
C says that Mary bore the child in his humanity, `born(child,mary,human)`.
I identifies him with the Word, `sameperson(child,word)`, and D affirms
the Word’s divinity, `god(word)`. Under the [rules](../../casaubon/corpus.py#L68-L77),
the identity in I lets us attribute the child’s birth to the Word.
The result W, `born(word,mary,human)`, retains the human respect. Together
W and D yield `theotokos(mary)`.

The mapping deliberately withholds the title itself as a grant.
Otherwise a speaker could establish it without any of C, I or D,
and we would learn little about where the speakers need one another.

## What could a shorter report hide?

In the [original dialogue](../../sources/10-premises/dialogue.txt)
the two hypothetical speakers begin without documents, grants or
readings. A supplies C and B supplies D. For B alone and for the
pool the title is still OPEN, since neither speaker has identified
the child with the Word. B adds I under a temporary supposition
(`push`). The shortened exchange retains the three questions that
show what the identification accomplishes.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
B ? theotokos(mary)
A ? theotokos(mary)
A&B ? theotokos(mary)
```

The replay gives OPEN, OPEN, SUPPORTED, just as the two steps of the
proof predict. B identifies the child with the Word but lacks the
premise that Mary bore the child in his humanity. A supplies that
birth but lacks both the identification and the divinity premise.
Comparing the speakers’ separate conclusions thus misses a proof that
becomes available when we pool their grants before drawing inferences.

Replacing A’s C with I leaves both grant counts and both private
verdicts unchanged. Yet the pool now answers OPEN. A repeats what B
already affirms, and neither supplies a birth.

OPEN means that neither sign follows in this fragment. In the original
dialogue A next supplies N, the signed denial `!theotokos(mary)`. Since
the pool retains its proof of the title, the verdict becomes BOTH.
The origin of divinity remains OPEN because the speakers have imported
no document, including the passage in which Cyril denies that origin.
Once `pop` removes both I and N, the pooled title is OPEN again.

A’s denial contributes a premise to the pool. By contrast,
[Conversation.neither](../../agda/Conversation.agda) constructively
proves that at the earlier stage with I neither speaker could derive
the title alone. That impossibility supplies no denial.

## Which private states can share a message?

B’s contribution explains why A cannot treat C and I as interchangeable.
How much must A report before knowing what B will contribute? Each
speaker may independently hold any subset of the indicated grants,
including none, so the same grant may occur at both voices. Each sends
one deterministic message based only on that subset. Even if the two
codes differ, the reader must recover the exact pooled verdict for
every ordered pair without interaction or a separate report of
personal verdicts.

For CID, eight messages suffice. Each speaker sends the subset itself,
∅, C, I, D, CI, CD, ID or CID, and the reader checks whether the union
contains all three letters.

With only seven messages A would have to give two different subsets
the same report. Suppose they differ on C. With B supplying ID,
the pool supports the title exactly when A supplies C, whatever else
A holds. Yet the reader receives the same two messages either way,
since B’s contribution is fixed. For a difference on I,
B can supply CD, and for a difference on D, CI. Whatever letter A’s
report conceals, B can leave just that letter for A to supply. The
argument works equally well with the speakers reversed.

A direct grant of W seems to call for a fourth bit. The local mapping
of the Catholic–Assyrian declaration (`1994`) under
[Union and Marian titles](../../sources/04-ephesus/case.json#L37-L48)
includes both W and the title. Our hypothetical trial admits only W
as an extra input. With B supplying D alone, A’s silence leaves the
title open, whereas W completes the argument. So does CI.
Under the agreed rules no partner can distinguish W from CI by asking
about the title.
Either contribution settles the birth premise, leaving only the
question whether D is available.

Each speaker can therefore encode W as CI and remove duplicates.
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

A denial works differently. For each of the eight reports, the reader
can tell whether A supplied N if B supplies CID without a denial.
The verdict is SUPPORTED without N and BOTH with it. Even in the
presence of a denial, the earlier partners can still
expose every difference in positive support. Allowing N independently
at either voice therefore doubles the minimum alphabet for each
speaker. One extra bit suffices to record N, bringing the cost from
three fixed bits per speaker to four.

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

Why must the longest list fit into the alphabet? In general the
row argument applies separately to each fixed pair of public counts.
Within such a rectangle, identical rows can share a message, as can
identical columns. The reader takes the entry at the intersection
of any two representatives, since changing either representative
preserves the answer. Different rows require different messages
against a fixed distinguishing column, and conversely for columns.
The largest number of distinct rows or columns across rectangles
therefore determines the common alphabet size. This argument needs
only independent choices within each rectangle. The promised states
need not be closed under pooling.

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

Even complete closure loses this distinction. CI and CIW have the
same consequences because CI already implies W. What separates
them is whether W was also granted. How many questions suffice
when the reader can ask only about consequences?

## How many signs distinguish a system of reports?

For CID, one sign of support for the title distinguishes eight
reports if we can vary the partner. Suppose instead that the reader
must identify each report from its answers alone and combine the
answers by coordinatewise OR. How many signs would that take? The
same feature of the order on reports governs both counts.

Pooling two reports gives their join. More generally, let $L$ be a
nonempty finite join-semilattice, ordered by $x\le y$ when $x\vee y=y$.
A sign is a monotone map to $0<1$. A verdict pairs two independent
signs, affirmation and denial, in the order of increasing evidence.
A family of signs distinguishes **in context** if for every distinct
$x,y$ some partner $z$ gives different vectors at $x\vee z$ and
$y\vee z$. For the stronger requirement, the vectors must already
separate the states and each sign must preserve joins.

The critical pairs occur where there is only one way up. An upper
cover of $m$ is a minimal element strictly above it. Let $M$ consist
of the elements $m$ with exactly one upper cover $m^+$, and let $h$
be the largest number of members of $M$ in a chain, zero for empty $M$.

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

Since the maximal zeros of one sign form an antichain, a chain of $h$
members of $M$ requires at least $h$ signs. To attain the bound, we
group the elements of $M$ by the length of the longest chain in $M$
ending at each element. Comparable elements have different lengths,
so the groups form $h$ antichains. For each group $G$ the sign
$\bigwedge_{m\in G} b_m$ vanishes precisely at or below members of
$G$. Its maximal zeros are exactly the members of $G$ because they
are incomparable. Pairing signs gives the stated verdict counts,
with a constant zero for any spare sign.

**Realization by grants.** Which of these orders can speakers realize
by pooling grants? When we admit the empty grant set, its class is a
bottom in every contextual quotient. The three-element semilattice
consisting of two incomparable minimal elements and their join
therefore cannot be the entire quotient.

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
Combining reports by OR still takes three bits. We can see why the
title sign alone fails for OR in the opening exchange. C and ID each
leave the title open, yet their union proves it.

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

## What if one speaker withdraws permission?

Suppose an editor keeps every grant in the reading of Cyril II and
also records W directly. This change would be invisible even to a
reader who knew **every consequence** of `431`. Under the
[pooling law](theory.md#which-distinctions-between-presentations-matter-under-which-operations),
adding further grants could never expose it while the rules stayed
fixed. Yet a reader might accept the identity of the child and still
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
All three test modules run offline from the repository root.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_pool tests.test_structure_join tests.test_grounds_weakening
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

In the opening exchange, B supplies identity and divinity. With only
the original three premises available, the title therefore turns on
whether A supplies the child’s birth. Now suppose B supplies divinity
alone and A may grant the Word’s birth directly. The reader must be
able to distinguish W from silence. So long as both speakers accept
the transfer of birth, the report can leave the grounds of W
unspecified. That is why the unrestricted minimum without N
remains eight messages per speaker. Once either speaker can withdraw
permission, we must also know whether the Word’s human birth had
an independent warrant. That question raises the minimum to ten.

The same eight messages would hide whether Cyril’s identity premise
still does any work. Recovering the displayed route takes ten, and
recovering every available route takes sixteen. These hypothetical
distributions establish neither historical attribution nor a minimum
for interactive questioning, other grants or fully attributed proofs.
