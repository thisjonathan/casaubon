# How much must each speaker report for the pooled Marian title?

A reader of Cyril of Alexandria wants to send a colleague an answer
she can use. Can he justify calling Mary *Theotokos*, Mother of God?
He can tell her that Mary bore a child in his humanity. On his own
he sees no way to get from that birth to the title. Should he simply
report that he cannot decide?

Much depends on what his colleague can add. Suppose she identifies
the child with the Word, God’s Son, and affirms that the Word is
divine. She needs just what he was about to leave out. Once she
knows that Mary bore the child, she can put the name *Word* where
he said *child*. The mother is still Mary and the birth is still
human. On the reading of Cyril’s Second letter to Nestorius
explored in [case 10’s account of the joint proof](../studies/10-premises.md),
the title identifies whom Mary bore. Together the readers can justify it.

Call the first reader A and his colleague B. If B could ask A,
“Did Mary bear the child in his humanity?” a yes would settle the
matter. Instead, each must send a listener one message before hearing
the other. Each follows a fixed code based on that reader’s evidence
alone. The listener **pools** their evidence, drawing conclusions
from the two accounts together. How much must A report
when he has no idea which part of the argument B can supply?

Any one of the three premises might be the only one B lacks.
To get the verdict right every time, the listener must be able
to tell exactly which of the three A accepts. That takes eight
possible messages per speaker. If the readers can also affirm the
Word’s human birth directly, eight still suffice for the verdict.
Can the listener also tell whether the argument would survive
an objection to the inference from the child’s identity?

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

The editor attributes all three affirmative premises to Cyril’s
letter in the wider mapping [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
We divide them between two invented readers. Each premise
a reader accepts directly is a **grant**. A grants the child’s human
birth (C), `born(child,mary,human)`. B identifies the child with the
Word (I), `sameperson(child,word)`, and affirms the Word’s divinity
(D), `god(word)`.

Under the editor’s [rules for birth and the title](../../casaubon/corpus.py#L68-L77),
C and I together establish the Word’s human birth (W),
`born(word,mary,human)`. W and D then yield `theotokos(mary)`.
Granting the title outright would bypass the very steps that show
where the speakers need each other.

## What could a shorter report hide?

The speakers in the [original dialogue](../../sources/10-premises/dialogue.txt)
start without documents, grants, or readings. When A grants C and B
grants D, the title remains OPEN for B and for the two together.
Within these rules the available premises establish neither the
title nor its denial. No one has yet identified the child with the Word.

B adds that identification, I, for the duration of a supposition
(`push`). The shortened exchange keeps the three grants (`+`) and
the questions (`?`) that let us compare each speaker’s answer with
the answer from their pooled premises (`A&B`).

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
B ? theotokos(mary)
A ? theotokos(mary)
A&B ? theotokos(mary)
```

B and A each answer OPEN, yet the pool answers SUPPORTED.
For this stage of the original dialogue, before A objects,
[Conversation.neither](../../agda/Conversation.agda)
shows that any proposed proof of the title from either speaker’s
premises alone would lead to a contradiction. This **constructive
negation** concerns the possibility of a proof. A denial of the
title requires a further commitment.

In the original dialogue A then adds N, `!theotokos(mary)`.
The proof remains intact, so the pool answers BOTH. The origin of
divinity remains OPEN because neither speaker has imported Cyril’s
denial. Ending the supposition with `pop` removes I and N together,
leaving the pooled title OPEN again.

## Which private states can share a message?

Suppose A’s one grant in the shortened exchange had been I
instead of C. He would merely repeat B’s identification, leaving
the pool without evidence of a birth. The title would stay OPEN.
A listener who heard only the private verdicts and the number of
grants each speaker made could never tell the two exchanges apart.

B grants I and D in both, so her message stays the same. To give
the right verdict in each exchange, the listener must receive
different messages from A for C and I. How many other distinctions
must A preserve?

Each speaker chooses a **private state**, the set of premises they
grant, independently of the other. Either can grant nothing or
repeat any of the other’s grants. A’s eight choices are ∅, C, I, D,
CI, CD, ID, and CID, where ID means I and D together.

The freedom to repeat a grant lets B make **any one** of the three
premises decisive. Take any two sets that differ over C and give
B just ID. Even if the sets differ over I or D as well, B supplies
both, so those differences cease to matter. The pool supports the
title exactly when A supplies C. In the same way a partner with CD
makes the answer turn on I, and one with CI makes it turn on D.
Every pair of distinct sets differs on at least one of these
three questions.

With only seven messages, at least two of A’s eight sets would
have to share one. For that pair we can choose B’s grants as above.
The listener would then hear the same two messages in both exchanges,
although only one pool supports the title. Since we can reverse the
roles, each speaker needs at least eight messages. Eight also
suffice. Each speaker sends the set itself, and the listener checks
whether the two sets together contain CID.

This argument is an instance of the [contextual equivalence theorem](theory.md#the-smallest-report-for-arbitrary-pooling).
Imagine a table with a row for each of A’s positions, a column for
each of B’s and the pooled verdict where they meet. A difference
anywhere between two rows gives us the very partner who can expose
it. Conversely, if two rows agree throughout, the listener can
substitute either for the other, and likewise for columns. Thus one
message per distinct row suffices for A and one per distinct column
for B. [Contextual.Pool](../../agda/Contextual.agda) proves the
constraint even for speakers using different codes.

Now allow a speaker to grant W directly. The local mapping of the
Catholic–Assyrian declaration (`1994`) under
[Union and Marian titles](../../sources/04-ephesus/case.json#L37-L48)
includes both W and the title. Our hypothetical trial adds only W
to the list of possible grants. Importing the whole declaration
would settle the very question the listener is trying to answer.

Suppose A grants CI and leaves B to answer “Is the Word
divine?” If A replaces CI with W, he still needs just D from B.
Adding C or I to W makes no difference. If A himself grants D,
he can already prove the title in all these cases. So although W
doubles the private sets from eight to sixteen, for each choice
about D there are only four things to report about the birth.

| Report | Private grants among C, I and W |
| --- | --- |
| ∅ | ∅ |
| C | C |
| I | I |
| CI | CI, W, CW, IW, CIW |

The label CI in the last row means that the Word’s human birth is
settled. It licenses no inference from W back to C or I. Each speaker
sends the label and says whether they grant D. The listener can
still check for CID across the two reports. These eight messages
remain necessary because the partners who forced the original
eight can withhold W.

A denial of the title, N, cannot be absorbed into any of those
reports. Give B the whole argument CID without N. Whatever else A
grants, the pool answers SUPPORTED if A withholds N and BOTH if A
grants it. Conversely, even when A denies the title, the earlier
partners can still tell whether the proof succeeds. They now get
BOTH where they got SUPPORTED and OPPOSED where they got OPEN.
Denial therefore doubles the minimum. Each speaker needs four
fixed yes-or-no answers, or bits, one for N and three for C, I, and D
after replacing W with CI.

## What if neither speaker can prove the title?

Suppose the listener knows in advance that both speakers answer
OPEN alone. With only the positive grants CID or CIDW available,
this rules out just the report CID. Anyone who could send it already
proves the title, counting W as CI. The other seven reports remain
necessary because the partners ID, CD, and CI all qualify. Each
falls one premise short of a proof and can make that premise
decisive for the pool.

What if everyone also knows both grant counts before the messages
go out? We count distinct direct grants at each voice. W counts
once, CI twice, and a premise both speakers grant counts at each.
The listener can now interpret the same message differently at
different counts. The last column gives the minimum with this
additional information.

| Inputs | Promised pairs | Pooled OPEN | Pooled SUPPORTED | Messages each | With public counts |
| --- | ---: | ---: | ---: | ---: | ---: |
| CID | 49 | 37 | 12 | 7 | 3 |
| CIDW | 121 | 85 | 36 | 7 | 4 |

With CID a speaker needs at most three messages at any given
count. There are three possible single grants, three pairs, and
just one empty set. With CIDW there are eleven private sets that
leave the title OPEN. At one grant the reader now has to reckon
with W alongside C, I, and D. W does the work of CI **as a single grant**.
Against D alone, W proves the title where C fails, though each
reader grants one premise and answers OPEN alone.

At two grants the listener still needs to distinguish only CI,
CD, and ID. CW and IW count as completed births like CI, and DW
already proves the title. The only legal triple, CIW, also reports
a completed birth.

Could knowing the partner’s count let a speaker use fewer messages?
Fixing both counts leaves a rectangle of the original table. Within
it each speaker need distinguish only the rows or columns that
still differ. Since everyone knows which rectangle applies, the
largest number of distinct rows or columns in any rectangle sets
the common minimum. The argument needs only independent choices
within each rectangle. Pooling two eligible sets, such as C and ID,
can take us outside the promise.

One grant against two forces the full list. Among CI, CD, and ID,
only ID completes C, only CD completes I, and only CI completes D.
W succeeds with **both** CD and ID because each supplies D. No
other single grant succeeds with both. So even when A knows that B
has exactly two grants, A still needs a fourth message for CIDW
where three suffice for CID. The three columns remain distinct,
with CW and IW repeating the CI column.
Reversing the voices forces the same minimum for B.

A listener who knows that A granted two premises might thus hear
the same report for CW and CI. Could that listener also say how
the speakers established the Word’s birth?

## Which birth proof survives in the report?

Suppose an editor adds W to the C and I already drawn from Cyril’s
union and birth passage. With a partner supplying D, the title still
follows. Yet the [dialogue](../../casaubon/dialogue.py#L116-L138)
now cites the Word’s birth directly. It records grants before applying
rules and keeps the first proof of each claim. An editor who **replaced**
CI with W would get the same display while losing the argument from
the identity of the child. The indexed denial about the origin of
divinity stays fixed in both trials.

Here each speaker may again grant any subset of CIDW, without N
or a promise about private answers or counts. We count routes to
the birth **within a proof of the title**, so an OPEN answer has
no route even if W is known. The [provenance graph](../../casaubon/provenance.py)
keeps every enabled step, including the inference from CI when W
is also granted. Either speaker may deliberately repeat the other’s
grant. Pooling keeps one local premise per signed claim, so once
we set aside names and turn numbers, two grants of W give one
direct route.

| What the reader recovers | Messages per speaker | Birth contributions for each choice of D |
| --- | ---: | --- |
| Verdict | 8 | ∅, C, I, completed birth |
| Displayed birth route | 10 | ∅, C, I, CI, any set containing W |
| All available birth routes | 16 | Every subset of CIW |

The same partner test applies to all three questions because each
answer depends only on the pooled set. Knowing all the routes tells
us which one the dialogue displays, and a displayed proof tells us
the title follows. So each new question must preserve at least the
eight distinctions the verdict required.

A partner supplying D can now tell CI from W. The dialogue
displays the inference for CI and a direct grant for W. Once W
is granted, no partner can bring the inference back into view,
so all four birth sets containing W can still share a message.
Splitting off CI gives five birth reports, each with or without
D, hence ten.

To see what those ten messages conceal, look again at the five ways
to report a “completed birth”. The entries now show every available
route. Each partner supplies D, so the table works whether or not
the speaker grants D privately.

| Private birth grants | D | ID | CD |
| --- | --- | --- | --- |
| W | W | W | W |
| CI | CI | CI | CI |
| CW | W | W+CI | W |
| IW | W | W | W+CI |
| CIW | W+CI | W+CI | W+CI |

D alone distinguishes W, CI, and CIW, since only CIW gives both
proofs. But CW and IW still look just like W. A partner who adds I
to D completes a second route for CW alone among those three.
Adding C instead does the same for IW. Thus every row differs.
Together with ∅, C, and I that makes eight birth reports, each
with or without D, exhausting all sixteen private sets.

There is a general reason why the last count recovers every grant.
Suppose the reader learns separately for each listed set of premises
whether the pool contains that entire set. For any grant in a set,
a partner can supply the rest of that set and withhold just that
grant. The answer for this set then reveals the speaker’s bit, even
if another argument already succeeds. Conversely, grants outside
the union of the listed sets never affect these answers. Here the
two sets WD and CID together cover all four grants. Each speaker
therefore needs four fixed bits and can simply send the subset.

It might seem that we could recover both routes by asking for
everything a speaker can establish. Yet this list, called the
**closure**, includes grants and their consequences without telling
us which is which. CI and CIW have the same closure because CI
already implies W. If we care only about what follows, how many
yes-or-no questions will distinguish the different closures?

## How many signs distinguish a system of reports?

With just C, I, and D, we could distinguish all eight reports by
asking one question of the pool, varying the partner each time.
Does the title follow? Suppose instead that we ask each speaker
separately and combine the answers by **OR**. The pool must answer
yes exactly when at least one speaker answers yes. The title
question fails at once. C and ID together prove the title although
neither does alone. Asking separately about C, I, and D works.

Why are three questions necessary? Each of ID, CD, and CI falls
one premise short of CID. To distinguish each from CID we need a
no for the incomplete report and a yes for CID. But any two of the
incomplete reports pool to give CID. If both answered no to the
same question, OR would give CID a no as well.

Even when we can vary the partner, our questions must distinguish
ID from CID unaided. A partner supplying C erases the difference
and every other partner leaves both reports unchanged. Asking about
the title alone works for all three pairs once we drop the OR
requirement.

Write $x\vee y$ for the **join** of two reports, the least report
containing the information in both. For CID this is union. We
allow any nonempty finite join-semilattice $L$, an ordered set
where every pair has a join. Thus $x\le y$ means $x\vee y=y$.

A **sign** is a yes-or-no test, a monotone map to $0<1$. Adding
evidence can turn a no into a yes but never the reverse. A verdict
pairs two independent signs, affirmation and denial, ordered by
increasing evidence. Signs distinguish **in context** if for every
distinct $x,y$ some partner $z$ gives different lists of answers
at $x\vee z$ and $y\vee z$. For the OR task the lists must already
distinguish the reports unaided and each sign must take joins to
OR. Such a sign is called a join homomorphism.

ID has just one immediate step up, to CID. An **upper cover** of
$m$ lies strictly above it with nothing in between. Let $M$ collect
the reports $m$ with exactly one upper cover $m^+$. For CID these
are CI, CD, and ID. None contains another. In a chain every two
reports are comparable. Let $h$ be the largest number of members
of $M$ in a chain, zero if $M$ is empty.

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

For any monotone sign with a maximal zero at $m$, that same $m$
serves as a partner. It takes $y$ to $m$ and $x$ strictly above
it, so the sign distinguishes them however many other maximal
zeros it has. Since each pair $m,m^+$ also forces such a zero,
a fixed family distinguishes in context exactly when its maximal
zeros together cover $M$.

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
For the eight CID reports ordered by inclusion, CI, CD, and ID are
all maximal zeros of the same sign, support for the title. Here
$h=1$ even though OR takes three signs.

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

Among the seven birth records, C has only one immediate step up,
to CW. Adding I takes us past CW to CIW because CI implies W.
Likewise I has only IW as its upper cover. CW and IW lead straight
to CIW, while the empty set and W each allow several next steps.

Once we include D and N, a speaker with C alone could also add
divinity or a denial. Only with both present is there just one
step up, from CDN to CDWN. In general a cover in a product advances
one factor by a cover, so a unique step requires every other factor
at its top. The four birth cases thus occur with D and N present,
and D and N contribute one further case each.

OR requires all six cuts. In context CDN and CDWN still need
separate signs because one lies above the other. Grouping the six
cases into two rows with no comparable pair in either shows that
two signs suffice. Together they form one hypothetical verdict.

| One hypothetical verdict | Members of $M$ |
| --- | --- |
| Positive maximal zeros | CDN CIDW CIWN IDN |
| Negative maximal zeros | CDWN IDWN |

The first sign asks whether the title has **both** support and
denial (WDN), the second whether we have CI. Positive and
negative simply name the two outputs here. Neither question has
a historical attribution. W and CW, for instance, give the same
immediate answers, but a partner contributing I makes the second
answer yes only for CW. The two rows together cover $M$, so the
proof guarantees that varying the partner distinguishes all 28
states.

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

The reader must therefore ask about C, I, and the title, up to sign.
Those questions also suffice. C and I are visible immediately, and
the title records N. To recover the remaining two letters the reader
can vary the partner. A partner supplying D alone tests for W through
support for the title, and one supplying W alone tests for D. The
tests still work when the verdict becomes BOTH.

The progression from [16 to 20 to 28 reports](theory.md#constructing-the-classes-without-a-table-of-partners)
measures what the reader asks of the same evidence. For each choice
of D and N the title treats W, CW, IW, and CIW alike. Asking about C
separates the two states that include the child’s birth from the two
that lack it. Asking about I as well distinguishes all four.

Changing the questions leaves the evidence fixed. Changing the
reading of Cyril II’s union and birth passage need not. Replacing
CI by W would preserve the title with D while losing the separate
evidence for identity. Simply withholding I would leave the title
OPEN on CD. Both edits preserve the indexed denial about the origin
of divinity.

## Can the reader first ask what is shared?

Suppose two accounts agree that Mary bore the Word, but only one
argues from the child’s identity. A reader wants to know what they
share **before** bringing in the Word’s divinity. If a report lets
us predict the title verdict under pooling alone and under
restriction alone, will it still serve when we first restrict
the evidence and then pool it?

Consider CI and CIW as rival records of the first account. They
have the same closure because `birth` gives W from CI, so pooling
with any partner gives the same title verdict. Restrict either
record to any subset and the title stays OPEN for want of D.
Now let the second account supply just W. We keep only the direct
grants the two accounts share, then let a third voice contribute D.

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

Could a longer sequence expose a difference that every two-step
comparison like the one above misses? For now the reader may
[pool with any partner](theory.md#the-smallest-report-for-arbitrary-pooling)
or [retain any selection of grants](theory.md#how-much-must-accompany-the-conclusions).
However often the reader alternates the two operations, we need
only keep track of **what survives from the original record and
what survives from later additions**.

Allow every subset of a fixed inventory as direct grants. We now
compare two possible records of the same speaker. Write
$A\cap X$ for the grants in $A$ that survive comparison with $X$,
and $\cup Y$ for adding what $Y$ supplies. Let $v$ give the
observations we want, taking closure only at the end. A summary
suffices for every finite sequence of unions and intersections
**exactly when** records $A,B$ with the same summary satisfy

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

Which grants must the speaker report? Call a grant essential if
adding it to some set changes $v$. For example, adding W to D
changes the title verdict from OPEN to SUPPORTED. We can therefore
tell whether **any** record grants W directly. We retain only W,
discarding even the premises from which we could infer it, and add D.

The same test works for every essential grant. We retain that
grant alone and add the set that made it decisive. Conversely,
if two records agree on every essential grant, they still agree
on those grants after any sequence of unions and intersections.
On a finite inventory we can remove any remaining differences one
grant at a time without affecting the answer. Thus full closure
fails as a summary precisely when an essential grant can be derived
in its absence. Entering that grant directly leaves the closure
unchanged but changes the answer to the test that isolates it.

Among our four grants only W can follow in its absence. The
[finite check](../../tests/test_warrant_contexts.py) finds just CI
and CID as the shorter records in pairs that differ only by a
derivable grant. If we ask whether the Word is divine, we can
ignore this difference. Only D matters, and Cyril’s argument
supplies it from the outset.

For the title, all four grants are essential. Once we have retained
just the grant in question, D tests for W and W tests for D.
Supplying ID tests for C, and supplying CD tests for I. Any two
distinct records therefore give different answers to at least one test.
Where pooling alone took eight messages, the speaker now needs
sixteen and can simply send the whole record.

### What can a whole passage test?

Suppose A goes from granting nothing to identifying the child with
the Word (I). The last test lets us detect the change because we
can supply the child’s birth and the Word’s divinity (CD) while
leaving the identification to A. Can we do that with a citation?

In [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
the editor records all three premises together. If we cite the
whole passage, Cyril supplies the identification even when A says
nothing. Perhaps a sequence of citations could do what this one
passage cannot.

A can still choose any of the sixteen starting records. We now
limit the reader’s choices. At each step the reader may pool
with one registered passage or retain what the current record shares
with it. We take all the passage’s direct grants in CIDW together,
ignoring everything outside those four letters, even a direct
affirmation of the title. We ask only whether the title follows
from the grounds left at the end.

Agreement for every choice of $X$ and $Y$ still suffices. To show
that two records **need** different messages, however, we must
find a pair $X,Y$ the reader can actually reach. Start with the
whole inventory and the empty set, then update the pair as above
using only permitted passages. Records can share a message **exactly
when they agree on every reachable pair**. Every legal sequence acts
through its pair, and every reachable pair comes from such a sequence,
including the empty one. Neither set in the pair need itself be a
passage. The `Permitted` module of [Contextual.Mixed.Observe](../../agda/Contextual.agda)
proves both directions for any fixed family. The message can name
the class of records that agree throughout.

The [finite check](../../tests/test_warrant_contexts.py) finds a minimum
of **12 messages** for the 16 records. Grouping records by their title
answers after at most zero, one, two, and three moves gives respectively
**2, 6, 10 and 12 classes**. Each round separates two records if some
permitted first move takes them to different classes of the preceding
round. A fourth round leaves every class intact, so no continuation
can distinguish the records still grouped together.

A’s silence and his identification alone still give the same
answers. While C is absent, I cannot affect the title. An
intersection cannot introduce C, and the first passage that
supplies C also supplies I, erasing the difference. Both Cyril and
[Chalcedon’s final confession](../../sources/05-chalcedon/case.json#L10-L24)
couple the two grants this way. They are the only registered sources
of C. The argument holds for each fixed choice of D and W. That
gives four pairs of records that can share a message.

So A can send one of twelve messages. He reports which of D and W
he grants and adds one of three details about the child. He lacks C,
grants C without I, or grants both. To see why no shorter report
will do, we can recover each part of that message from the reader’s
answers about the title.

Three passages suffice. Chalcedon (`451`) gives CID, while
[Constantinople II](../../sources/06-one-nature/case.json#L12-L35)
(`553`) gives IW in Anathemas 2–3 and D in Anathema 10. Retaining
D and then adding IW tests D. Retaining IW and then adding D
tests W, since the restriction removes C. Retaining CID and adding D
tests whether C and I were both present, since CID excludes W.
We still need to distinguish a speaker who grants C without I
from one who says nothing about the child’s birth.

### Why does the birth alone take three moves?

Compare an empty record with C alone. To make the title turn on C,
we must supply I without also supplying C. Of the five passage
projections (the empty set, D, DW, CID, and IW), only IW will do.
But IW gives both records an independent route to the title as soon
as D is available. To make C decisive we must subsequently remove W
by intersection, and neither that intersection nor the supply of IW
can introduce D. We need a third move.

Supply Anathemas 2–3 and the records become IW and CIW. Retaining
what each shares with Chalcedon’s final confession leaves I and CI.
Now supply Anathema 10. On ID the title remains OPEN, whereas on
CID it is SUPPORTED. We could also have supplied D at the outset
because Chalcedon would have preserved it.

From any starting record these moves supply I and D, remove W,
and preserve C if present. The title therefore follows exactly
when A granted C. Together with the test for CI this distinguishes
all three answers about the child. Since the reader can also test
D and W separately, all twelve messages are necessary.

Three moves exhaust what four grants can require. On an inventory
of $n>0$ grants, **at most $n-1$ moves suffice to distinguish any
pair that can be distinguished**, without using a passage twice.
Here each passage has a fixed, decidable set of grants. Either
operation is always available on both records, and the reader sees
only the final set of grants or what follows from it. A question
about the history of citations would change the problem.

Read a distinguishing sequence backwards, asking which grants can
still depend on the starting record. A union fixes the grants in
its passage as present. An intersection fixes those outside it as
absent. Delete a move if later moves have already settled every
grant it fixes. Each surviving move settles at least one more,
and at least one grant must remain unsettled for the difference
between the starting records to matter. That leaves room for at
most $n-1$ moves. Repeating an operation with the same passage
would settle nothing new, while using the opposite operation with
it would settle everything and erase the distinction.

With no grants there is only one record. For each positive $n$ the
bound can be attained. Allow just one grant per passage and ask
whether all grants are present. Starting with one grant against
none requires supplying each of the other $n-1$ grants, and those
supplies suffice. In [`Permitted.Inventory`](../../agda/Contextual.agda),
`short-separator` constructs a permitted sequence whose certificate
gives both the length bound (`bound`) and the exclusion of repeated
passage masks (`distinct`).

We could thus isolate C even though Cyril couples it with I.
To isolate I when C is missing, we need a change in what counts
as a passage. As long as every intersection returns a verdict and
the three passages remain available, we recover all sixteen
distinctions exactly when some passage supplies **C without I**.
Otherwise the first supply of C erases the difference in I. Given
such a passage, we can add it, retain CID to remove any W it brought,
then supply D. The title now turns on the original I alone.
Citing Cyril’s birth clause separately would permit that test while
leaving the reading of the whole letter intact.

### When is there enough in common to compare?

A witness identifies the child with the Word and says nothing
else about Mary’s title. Could an editor omit that identification?
Retaining what the witness shares with [Anathemas 2–3 of 553](../../sources/06-one-nature/case.json#L12-L15)
leaves I before the omission and an empty record afterwards. Both
give OPEN. Yet only the first comparison can point to anything
the witnesses affirm together.

Suppose the editor requires at least one shared direct grant in
CIDW before comparing witnesses. Now I still gives OPEN, while the
empty record makes this comparison **unavailable** and ends the
attempt. Pooling remains possible at every live stage, even from
an empty starting record. The change concerns the editor’s grounds
for proceeding and leaves both Cyril and the council untouched.

The [partial response bound](theory.md#what-if-a-reader-cannot-accept-a-test)
distinguishes a missing answer from OPEN. Here an earlier move can
also change whether a later comparison is available. For instance,
once we add Anathemas 2–3 to an empty record, we can compare it
with Chalcedon on the strength of I. But the council supplied that
I. What can the success of the comparison tell us about the
starting witness?

The guarded criterion in [`Contextual`](../../agda/Contextual.agda)
checks the verdict and the availability of further comparisons
after every ordinary sequence of supplies and retentions. Here
*ordinary* means that even an empty intersection gives a verdict.
**When one shared grant suffices, retentions alone reveal every
difference in availability.** Two records give the same guarded
responses exactly when their ordinary verdicts agree after every
permitted sequence, including the empty one, and each **nonempty**
sequence of retentions alone leaves something in both or in neither.
The editor never tests for an empty starting record before naming
a passage.

Consider a comparison with $Z$ after moves both readers completed.
In $(A\cap X)\cup Y$, the grants in $Y$ came from supplies
and survived all subsequent retentions. If even one belongs to $Z$,
both comparisons can proceed. Otherwise we need a grant in
$A\cap X\cap Z$. We can test for one by dropping the supplies
and keeping the retentions in order, including the last one with
$Z$. An earlier refusal in this shorter sequence settles the matter
because further intersections cannot restore a lost grant. Thus
the original attempts stop together or proceed together, and the
ordinary verdicts tell us the answers wherever they proceed.

Conversely, completing a sequence of retentions alone tells the
editor that some grant survived. How can agreement on guarded
answers also guarantee agreement on ordinary verdicts beyond a
refusal? At the first common refusal both ordinary intersections
are empty. Every continuation therefore acts on identical records.
The necessity proof in [`Permitted.Guarded`](../../agda/Contextual.agda)
uses decidable nonemptiness at legal prefixes. Only the proof
continues past a refusal.

For the five passage projections the [finite check](../../tests/test_warrant_contexts.py)
finds **10 classes** by availability alone. Successive intersections
add only I and W to the five possible masks, since CID and IW
isolate I while DW and IW isolate W. Together with D these give
eight possible answers about three individual grants. Only CID
can detect C, and it does so only when both I and D are absent.
That splits two of the eight classes, one for each choice of W.

Availability detects I, the very grant missed by the **12 classes**
of ordinary verdicts in the four pairs lacking C. Together the tests
therefore distinguish all **16 records**. A direct comparison of
every pair under the guarded moves gives the same partition, with
**2, 11 and 16 classes** at depths zero, one, and two.

Why do two moves now suffice when C against silence took three?
The reader can already locate I, W, and D by the comparisons above.
Where I is present, retaining CID and supplying D removes W and
makes C decisive. Where I is absent but D present, supplying IW
and retaining CID does the same. Where both are absent, the very
availability of comparison with CID reveals C. Because a single
message must answer all these tests, the reader can recover every
grant without dividing Cyril’s passage.

CW and IW show why one move can fall short. Both contain W and lack D,
so pooling succeeds on the title exactly when the passage supplies
D. Every available retention leaves the title OPEN, and the same
passages meet both records. Retaining Chalcedon’s CID first leaves
C and I respectively. Only the second can now be compared with
Anathemas 2–3.

### What must the witnesses share?

An editor might find agreement on the child’s identity too slight
a basis for comparing accounts of his birth. Requiring a second
point of agreement makes it harder to predict **when a comparison
can proceed**. Insisting instead on agreement about the birth can
hide **what would follow after a refusal**. These are the two
directions of the preceding argument. In each trial only direct
grants in CIDW count and pooling remains free until a refusal.

**Require two distinct grants.** Compare the empty record with I.
No succession of retentions can give either record two grants, and
the ordinary title verdicts agree throughout every experiment because
any passage supplying C also supplies I. Now supply D from Anathema 10
and retain what each record shares with Chalcedon’s final confession.
Chalcedon preserves D in one case and ID in the other. Although both
ordinary answers are OPEN, only the second comparison can proceed.
The editor has made the omitted identification visible by contributing
the other point of agreement.

The two halves of the agreement can thus come from different
places. At a comparison with $Z$, the grants surviving from the
original record and those supplied later give us

$$
(A\cap X\cap Z)\cup(Y\cap Z).
$$

A **monotone** policy accepts every enlargement of an acceptable
set. Suppose also that whenever a union is acceptable, at least
one part is acceptable. If the first part suffices, agreement on
retentions alone gives the other reader an acceptable first part.
If the second suffices, both readers have it already. Monotonicity
then admits the whole comparison for both. Ordinary verdicts and
retention tests together still determine every guarded response.
Requiring two grants is monotone but fails this extra condition,
since neither I nor D alone would suffice.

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

Adding [Anathema 10 of `553`](../../sources/06-one-nature/case.json#L31-L34)
shows how a supply can separate two records that pass the same
retention tests. With D added, silence becomes D and I becomes ID.
Only the second record now qualifies for comparison with CID.
Both ordinary answers are OPEN for want of a birth. Indeed silence
and I agree on the ordinary title after every sequence in either
family because the only supply of C brings I with it.

The [finite check](../../tests/test_warrant_contexts.py) compares all
256 ordered pairs of the sixteen records. Retentions alone give
two classes in either family. Following all permitted moves until
no further pairs separate gives two availability classes with
Chalcedon alone and three with Anathema 10. The extra passage splits
the records lacking ID according to whether they already contain I.

An editor can thus show what an isolated identification contributes
by citing another council’s affirmation of divinity. Cyril’s whole
passage already supplies both I and D. It is the partial report
that leaves divinity unsaid.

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
grants W, D, and the title itself. Of those three, only D is a direct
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
who instead enters the title directly in both witnesses already has
a common affirmation with `1994` whatever the grounds for W.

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

Because permission can change after the messages go out, the reader
needs both verdicts, before and after withdrawal. The [row theorem](../../agda/Contextual.agda)
applies to that pair of answers. To see whether an old message
conceals a new difference, we can look for the largest failures
of the later proof, the maximal zeros introduced above. This time
we order the direct grant sets themselves by inclusion.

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

The last two columns count messages per speaker. Withholding
`title` changes more verdicts yet costs no extra messages because
no pair can then establish the title. Withholding `birth` leaves
two questions for a reader interested only in later support.
Was W granted, and was D granted? A partner can test either by
supplying the other. To recover both stages, however, the reader
must split the old CI report into CI alone and the four sets
containing W. As with the displayed proof, that gives five birth
reports, each with or without D. Independent denial doubles both
counts and quadruples the changed pairs because either speaker can
supply N without concealing a loss of support.

Asking about C alongside the original title also took twenty messages
with N. The coincidence hides a difference in what the reader learns.
W and CW disagree on C but survive the same vetoes. CI and CIW agree
on C yet separate when a partner supplies D and withholds `birth`.

## Exhaustive check

How often can the speakers prove the title together under the
original rules?
The table counts ordered pairs of private sets with no promise
about either speaker’s verdict or grant count.

| Inputs | States each | Pairs | Messages each | OPEN | SUPPORTED | OPPOSED | BOTH |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CID | 8 | 64 | 8 | 37 | 27 | 0 | 0 |
| CIDN | 16 | 256 | 16 | 37 | 27 | 111 | 81 |
| CIDW | 16 | 256 | 8 | 85 | 171 | 0 | 0 |
| CIDWN | 32 | 1024 | 16 | 85 | 171 | 255 | 513 |

Allowing W raises the number of SUPPORTED pairs from 27 to 171
without adding a message because W fits the existing report CI.
Allowing N leaves the OPEN and SUPPORTED counts intact. Those columns count precisely
the pairs in which both speakers withhold N. For the remaining
pairs, support distinguishes BOTH from OPPOSED.

The [dialogue replay](../../tests/test_inquiry_minimal_pool.py) starts a fresh
dialogue for each ordered pair, declaring both speakers even for
empty sets. It checks the messages against every verdict and the
distinguishing partners against every pair of states at each voice,
counting distinct rows and columns separately. For CID and CIDW it
asks both private questions before pooling. Among pairs with two
OPEN answers it repeats the count for each pair of public grant
counts.

For CIDW the dialogue displays W in 144 of the 256 exchanges.
How often does that display hide an argument from identity?
Comparing the display with provenance on the same pooled inputs
gives 63 proofs by W alone, 27 by CI alone, and **81 exchanges
with both routes**. These account for all 171 supported pairs.
The other 85 are OPEN. At a limit of two proofs per sign, neither
sign was truncated.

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
The numerical minima, the trials with N, and Python’s choice among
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

What should A tell his colleague if she doubts the inference
from identity? Suppose she supplies D alone. If A sends the report
CI, she knows that together they can prove the title under the
original rules. To tell whether the proof survives her objection,
she needs to know whether A granted W directly.

With every subset of CIDW available to either reader, eight
messages per speaker suffice for the original verdict and four
for the later verdict alone. To recover **both the original and
the later verdict**, the listener must distinguish CI from CIW.
That takes ten messages.

Those ten messages also identify the birth proof the dialogue
displays. They still let A report W and CIW alike, concealing
whether he can also argue from identity. Recovering every route takes
sixteen messages, as does answering even the title question if
the reader may freely restrict the evidence before pooling it.

These minima apply to the hypothetical divisions of premises here.
They leave interactive questioning, other grants, and fully attributed
proofs aside. In Cyril’s letter the denial that divinity began with
Mary would count against a title about the origin of divinity.
Whether *Theotokos* identifies whom Mary bore, and whether Cyril
names the Word as the one born independently of the argument from
identity, remain questions for the text.
