# How much must each speaker report for the pooled Marian title?

On their own, neither of two speakers can justify calling Mary
*Theotokos*. Can they complete Cyril’s argument together? Suppose B
identifies Mary’s child with the Word and affirms the Word’s divinity.
If A supplies the child’s human birth, the argument goes through.
If A repeats the identification, the title remains open.
In [case 10](../studies/10-premises.md), A has one premise and B has
two. Even with those counts and both private verdicts in hand, the
reader still needs to know **which** premise A supplies.

When either speaker may have any subset of the three premises, each
needs eight possible messages to let a reader recover even the pooled
verdict on the title alone. Allowing a fourth premise, the Word’s human
birth, leaves the minimum at eight. Whoever supplies that birth directly
leaves a partner just as much to do as someone who supplies both the
child’s birth and his identity with the Word.

This is an instance of the [contextual equivalence theorem](theory.md#the-smallest-report-for-arbitrary-pooling).
Each private state has a row of answers, one for every possible partner.
Two states can share a message exactly when their rows agree.
[Contextual.Pool](../../agda/Contextual.agda) proves both replacement
and the lower bound. The converse problem asks which systems of reports
can arise this way and how many questions suffice to distinguish their
members. For the Marian argument the answer depends on whether the
reader can ask separately about the child’s birth and identity.

## Whom did Mary bear?

In the closing explanation of *Theotokos* in Cyril’s Second letter to
Nestorius, the [indexed Greek excerpt](../../sources/catalog.json#L95-L109)
(`431`, `cyril-birth`) places τὴν ἀρχὴν τοῦ εἶναι under a denial.
On the catalog gloss, what did not take its beginning from Mary was
the Word’s divinity. If the title asserted such an origin, the clause
would count against it. The editor reads the title as identifying the
person Mary bore and records only `!originates(mary,divine)` for this
excerpt. The [indexed source](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted externally.

Where, then, does the affirmative case for the title come from?
The wider mapping for [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
supplies three affirmations. C says that Mary bore the child in his
humanity, `born(child,mary,human)`. I identifies him with the Word,
`sameperson(child,word)`, and D affirms the Word’s divinity, `god(word)`.
Under the [rules](../../casaubon/corpus.py#L68-L77), I allows the birth
in C to be predicated of the Word. The result W, `born(word,mary,human)`,
retains the human respect. W and D together yield `theotokos(mary)`.
The mapping withholds the title itself as a grant. Otherwise even a
speaker with none of C, I or D could settle the positive question,
and we would learn little about where the speakers need one another.

## What could a shorter report hide?

The [original dialogue](../../sources/10-premises/dialogue.txt) divides
the argument between two hypothetical speakers who begin without
documents, grants or readings. A supplies C and B supplies D. Both B
and the pool answer OPEN because neither has grounds for identifying
the child with the Word. Inside a temporary supposition (`push`), B
adds I. Deleting the surrounding moves leaves the three questions
that reveal what the identification has accomplished.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
B ? theotokos(mary)
A ? theotokos(mary)
A&B ? theotokos(mary)
```

As the two steps of the proof predict, the replay gives OPEN, OPEN,
SUPPORTED. B can identify the child but lacks the birth to attribute
to him. A has that birth but lacks the identification and the divinity
premise. Comparing their separate conclusions therefore misses the
proof available when we pool their grants before drawing inferences.
Replacing A’s C with I preserves both grant counts and both private
verdicts, yet the pool now answers OPEN. B already has I. Neither
speaker supplies a birth.

OPEN means that neither sign follows in this fragment. In the original
dialogue A next supplies N, the signed denial `!theotokos(mary)`.
The pool retains its proof of the title, so the verdict becomes BOTH.
The origin of divinity remains OPEN because the exercise imports no
document, including the passage in which Cyril denies that origin.
After `pop` removes both I and N, the pooled title is OPEN again.
The denial N is a premise a speaker can contribute. By contrast,
[Conversation.neither](../../agda/Conversation.agda) constructively
proves that at the earlier stage with I neither speaker could derive
the title alone. That impossibility supplies no denial to the pool.

## Which private states can share a message?

The change from C to I matters because B can supply precisely what C
lacks. To find the shortest adequate report we must allow for every
such partner. Each speaker independently holds any subset of the
indicated grants, including none, and the same grant may occur at
both voices. Each sends one deterministic message based only on that
subset. The codes may differ, but the reader must recover the exact
pooled verdict for every ordered pair without interaction or a
separate report of personal verdicts.

For CID, sending the subset itself gives eight messages, ∅, C, I, D,
CI, CD, ID and CID. The reader need only check whether their union
contains all three letters. Why would seven fail? A would have to use
one message for two different subsets. They must differ on at least
one letter. B can supply exactly the other two letters, leaving
the whole question to turn on the one A’s message conceals. Thus ID
tests for C, CD for I and CI for D. With B fixed, the reader receives
the same two messages in both cases even though only one pool supports
the title. Since A can supply the same tests for B, the lower bound
holds at each voice.

A direct grant of W seems to call for a fourth bit. The local mapping
of the Catholic–Assyrian declaration (`1994`) under
[Union and Marian titles](../../sources/04-ephesus/case.json#L37-L48)
includes both W and the title. The hypothetical trial admits only W
as an extra input. A partner holding D alone can tell W from ∅, since
only W completes the argument. Yet no partner can distinguish W from
CI by asking about the title. In either case the birth step is
complete. All that matters now is whether D is available.

Each speaker can therefore encode W as CI and remove duplicates.
For each choice of D present or absent, the four possible reports
about birth group the private grants as follows.

| Report | Private grants among C, I and W |
| --- | --- |
| ∅ | ∅ |
| C | C |
| I | I |
| CI | CI, W, CW, IW, CIW |

The last row brings together five ways of leaving a partner the same
task. The code discards the difference between a granted and a derived
birth without inferring C or I from W. It still records the contribution
that would be lost if we ignored W altogether. And since a partner
can always withhold W, the three earlier tests still distinguish all
eight reports.

A denial works differently. If N is available independently at either
voice, a partner supplying CID and no denial can expose its presence
in every positive report. Without N the result is SUPPORTED and
with N it is BOTH. Conversely, the earlier partners still expose each
difference in positive support even when a denial is present. Recording
whether either message carries N therefore requires doubling each
speaker’s alphabet, and one extra bit suffices. The minimum is three
fixed bits per speaker without N and four with N.

## How many signs distinguish a system of reports?

For CID a single question about support for the title distinguishes
eight reports across the range of partners. How many signs would it
take if the reader had to identify a report from its answers alone
and combine those answers by coordinatewise OR? The two counts
depend on the same feature of the order on reports.

Pooling two reports gives their join. In general let $L$ be a nonempty
finite join-semilattice, ordered by $x\le y$ when $x\vee y=y$. A sign
is a monotone map to $0<1$. One verdict pairs two independent signs,
affirmation and denial, in the order of increasing evidence. A family
of signs distinguishes **in context** if for every distinct $x,y$ some
partner $z$ gives different vectors at $x\vee z$ and $y\vee z$.
The stronger requirement above asks for join homomorphisms whose
vectors already separate the states.

The critical pairs are easiest to see where there is only one way
up. Let $M$ consist of the elements $m$ with exactly one upper cover
$m^+$, a minimal element strictly above $m$. Write $h$ for the largest
number of members of $M$ in a chain, zero for empty $M$.

**Claim.** The least number of signs is $|M|$ for separating join
homomorphisms and $h$ for contextual distinction by monotone queries.
With freely paired signs these cost $\lceil |M|/2\rceil$ and
$\lceil h/2\rceil$ verdicts respectively.

**Proof.** How much help can a partner give in distinguishing $m$
from $m^+$? If $z\not\le m$, then $m\vee z$ lies strictly above $m$.
By finiteness it lies at or above the unique cover $m^+$, so both joins
coincide. If $z\le m$, the two joins are just $m,m^+$. A monotone sign
that distinguishes this pair must therefore be zero at $m$ and one at
$m^+$, hence one everywhere strictly above $m$. In other words, $m$
must be a **maximal zero** of that sign.

For a join homomorphism a nonempty zero set is downward closed and
closed under joins, so it has a greatest element. If that element is
$m$, the sign can only be the cut $b_m(x)=[x\not\le m]$. Each member
of $M$ thus requires its own cut. Conversely each cut preserves joins,
since a join lies below $m$ exactly when both arguments do. To see that
these cuts suffice, take $x\not\le y$ and choose a maximal $m\ge y$
with $x\not\le m$. Every strict successor of $m$ lies above $x$ by
maximality, hence above $m\vee x>m$. This join is the unique cover
of $m$, so $m$ belongs to $M$ and its cut separates $x$ from $y$.

The same choice of $m$ explains why a general monotone sign can do
more work in context. The partner $m$ leaves $y$ at $m$ and takes
$x$ strictly above it. Any sign having $m$ as a maximal zero now
separates the two joins, however many other maximal zeros it has.
Together with the argument for the critical pairs, this gives a test
for any fixed family of monotone signs. Their maximal zeros must
together contain $M$, and that suffices.

The maximal zeros of one sign form an antichain, so a chain of $h$
members of $M$ requires at least $h$ signs. Grouping the elements of
$M$ by the longest chain length in $M$ ending there gives exactly $h$
antichains, since comparable elements have different lengths. For each
group $G$ the sign $\bigwedge_{m\in G} b_m$ vanishes precisely below
or at members of $G$. Since $G$ is an antichain, its members are
exactly the maximal zeros of the sign. Pairing signs gives the stated
verdict counts. A spare sign may be constantly zero.

**Realization by grants.** Which of these orders could arise from
speakers pooling grants? When the empty grant set is admitted, its
class is a bottom in every contextual quotient. That rules out the
three-element semilattice consisting of two incomparable minimal
elements and their join as the entire quotient.

Conversely, if finite $L$ has a bottom, one fresh input per nonbottom
element suffices. Sending each subset to the join of its elements,
with empty join bottom, takes union to join and reaches every possible
partner. Equal joins consequently give identical rows, while the
separating signs above distinguish unequal joins in context. Each
constructed sign is monotone on input sets, so one rule for each
inclusion-minimal successful set suffices to derive it. The rules go
directly from those inputs to a fresh output sign. This hypothetical
finite program is acyclic and uses no output as a grant. Its vocabulary
may grow with $L$. If both states and partners must be nonempty,
singleton inputs for **all** elements realize any finite $L$ by the
same argument. The singleton semilattice needs no questions. The cut
embedding itself never requires a bottom.

On a four-element chain the three elements below the top form a chain
in $M$. One verdict fails even in context despite its four possible
answers, because each of its two signs can change only once. The eight
CID reports, ordered by inclusion with union as join, pose an easier
problem. Their three members of $M$ are CI, CD and ID, precisely the
partners that tested the three letters. All three are maximal zeros
of the positive title, so one sign suffices in context. Combining
reports by OR still requires three bits. The difficulty with OR is
already apparent when C and ID each leave the title open and their
union proves it.

## Which distinctions does the title leave out?

A speaker can send the same message for W and CW when asked about
the title, although only CW includes the child’s birth. What would
it take to recover everything that follows from the private grants?
With CIDWN available, each private closure is determined
by its letters after adding W whenever CI is present. The title follows
exactly from WD, and N remains independent. Of the eight subsets of
CIW only CI changes under this completion, becoming CIW. Together
with the four choices of D and N this gives $7\cdot 4=28$ states,
ordered by inclusion with join given by completing the union.

In the CIW factor, C and I each have a single way up, to CW and IW
respectively, and each of these in turn has only CIW above it.
The empty set and W each have multiple covers. Since a cover in a
product increases just one factor by a cover, a unique cover requires
all other factors at their tops. D and N contribute one further case
each. All six resulting cuts are indispensable for OR. For contextual
distinction, CDN below CDWN forces two levels, and the two antichains
in the table show how one verdict can accommodate them.

| One hypothetical verdict | Members of $M$ |
| --- | --- |
| Positive maximal zeros | CDN CIDW CIWN IDN |
| Negative maximal zeros | CDWN IDWN |

The first sign tests for **both** support and denial of the title
(WDN), the second for CI. The labels positive and negative pair two
hypothetical outputs in a verdict. Neither has a historical attribution.
W and CW, for instance, give the same immediate bits. A partner
contributing I makes the second bit true only for CW. Since the two
rows together cover $M$, the proof shows that this one verdict
distinguishes all 28 rows of answers across partners.

How far can a reader get with the [registered predicates and rules](../../casaubon/corpus.py)?
A fixed inventory of $n$ signed inputs allows at most $2^n$ private
subsets however many questions we ask. To distinguish all 28 closures
on CIDWN by ordinary atomic verdicts, **three questions are necessary
and sufficient**. The reason lies in three pairs for which a partner
has very little to contribute.

W and CW differ in closure only by C, and W and IW only by I. With W
already available on both sides, no partner can use the missing letter
to make a difference to the Word’s birth. Nor is there a suffering
premise with which to use I. Similarly the empty state and N differ
only by N, which no rule consumes. In each pair the original difference
is the most any partner can expose. The reader must therefore ask
about C, I and the title, up to sign. Those questions suffice because
C and I are visible immediately and the title records N. Partners D
and W test for W and D respectively through support for the title,
even when the verdict becomes BOTH.

This accounts for the [16, 20 and 28 reports](theory.md#constructing-the-classes-without-a-table-of-partners).
For each choice of D and N the title treats W, CW, IW and CIW alike.
Asking about C splits this group in two. Asking about I as well splits
it in four. Each increase measures what the reader wants to recover
from the same evidence.

Changing the reading of Cyril II’s union and birth passage would have
a different effect. Replacing CI by a direct W would preserve the title
with D but lose the separate evidence for identifying the child.
Withholding I without supplying W would leave the title OPEN on CD.
Neither editorial trial alters the indexed denial about the origin
of divinity. The choice of grants precedes closure. Changing the
questions alone leaves that choice fixed.

## Exhaustive check

| Inputs | States each | Pairs | Messages each | OPEN | SUPPORTED | OPPOSED | BOTH |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CID | 8 | 64 | 8 | 37 | 27 | 0 | 0 |
| CIDN | 16 | 256 | 16 | 37 | 27 | 111 | 81 |
| CIDW | 16 | 256 | 8 | 85 | 171 | 0 | 0 |
| CIDWN | 32 | 1024 | 16 | 85 | 171 | 255 | 513 |

CID and CIDW both require eight messages per speaker, although
allowing W raises the number of SUPPORTED pairs from 27 to 171.
Many more pairs can now complete the proof, but every new way of
contributing W fits a report the reader already understands. Adding
N to either inventory leaves the OPEN and SUPPORTED counts intact.
Those are exactly the pairs in which both speakers withhold N.
The remaining pairs require the reader to distinguish OPPOSED from
BOTH, preserving the question of support even in the presence of denial.

The [test](../../tests/test_inquiry_minimal_pool.py) declares both
speakers even for empty subsets and runs a fresh dialogue for each
ordered pair. It compares every answer with the prediction of the
private code, counts distinct full rows and columns separately and
checks the distinguishing partners for every pair of states at each
voice. It stops after the four complete tables. Both checks run
offline from the repository root.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_pool tests.test_structure_join
```

[Pooling.agda](../../agda/Pooling.agda) rules out combining personal
title verdicts alone. For CID, `TitleObservations.reconstruct` shows
how the answers about the three premises recover pooled support, and
the omission trials show why each named question matters. Once W is
admitted, `WordBirthObservations.noOriginalPredictor` shows that even
adding the personal title verdicts to those answers misses the
difference between W and silence. The alphabet bounds and the trials
with N lie outside those Agda results. Forward closure and backward
certificates share inputs. Agda checks the emitted contexts.

The [proof guide](../laws/Conversation.md#which-questions-recover-the-pooled-proof)
leaves open how much a speaker must send if any encoding is allowed.
The [coordinate check](../../tests/test_structure_join.py) tries all
25 ordered pairs of monotone bits on the four-element chain. For CIDWN
it computes the 28 closures from all 32 inputs, reads the two groups
in the hypothetical verdict table, checks their maximal zeros and
compares rows over all 32 partners. Dropping even one maximal zero
loses distinctions. Dropping any individual OR cut merges its index
with its cover. The general bounds are paper proofs.

For the title alone, the decisive comparison is still the one with
a partner who supplies only divinity. The reader must be able to tell
whether the other speaker can supply the Word’s birth. No partner can
make the verdict turn on whether that birth was granted or derived.
That is why admitting W changes what a speaker must notice while
leaving the minimum at eight messages per speaker without N.

These hypothetical distributions establish neither historical
attribution nor a minimum for interactive questioning, other grants
or recovery of the proof itself.
