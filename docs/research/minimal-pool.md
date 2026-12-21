# How much must each speaker report for the pooled Marian title?

Two speakers each leave *Theotokos* open. One has a single premise,
the other has two. Does that tell us whether their premises together
prove the title? In [case 10](../studies/10-premises.md) the answer
depends on **which** premise the first speaker supplies. Even a reader
interested only in the final verdict needs eight possible messages from
each speaker for the three positive premises.

The [contextual equivalence theorem](theory.md#the-smallest-report-for-arbitrary-pooling)
identifies the least report with a row of answers against all possible
partners. [Contextual.Pool](../../agda/Contextual.agda) proves replacement
and the lower bound. The eight messages are an instance. The converse
raises a different question. Which systems of messages can arise this
way, and how many questions must a reader ask to distinguish them?
For the Marian premises the answer depends on whether the reader can
ask about the child and the identity separately.

## Whom did Mary bear?

In the closing explanation of *Theotokos* in Cyril’s Second letter to
Nestorius, the [indexed Greek excerpt](../../sources/catalog.json#L95-L109)
(`431`, `cyril-birth`) places τὴν ἀρχὴν τοῦ εἶναι under a denial.
The catalog gloss takes the Word’s divinity to be what did not take
its beginning from Mary. If the title asserted such an origin, the
clause would count against it. The editor records only
`!originates(mary,divine)` for this excerpt and reads the title as
identifying the person born. The [indexed source](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted externally.

The three affirmations come from the wider mapping for
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15). C is
`born(child,mary,human)`, I is `sameperson(child,word)` and D is
`god(word)`. The [rules](../../casaubon/corpus.py#L68-L77) combine C
and I to infer W, `born(word,mary,human)`, preserving the human respect.
W and D yield `theotokos(mary)`. The mapping withholds the title as
a grant. Giving it directly would let even a speaker without C, I or D
settle the positive question.

## What could a shorter report hide?

The [original dialogue](../../sources/10-premises/dialogue.txt) starts
without documents, grants or readings. A gives C and B gives D. B and
the pool answer OPEN. Inside `push`, B adds I. The following deletion
of surrounding moves retains the three questions at that point.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
B ? theotokos(mary)
A ? theotokos(mary)
A&B ? theotokos(mary)
```

The replay gives OPEN, OPEN, SUPPORTED as predicted. Replacing A’s C
with I preserves both grant counts and both private verdicts but gives
OPEN in the pool. Repeating B’s identity grant cannot supply a birth.
Comparison of separate conclusions misses the original proof because
pooling joins grants before inference.

In the original, A next supplies N, the signed denial
`!theotokos(mary)`. The title becomes BOTH and origin remains OPEN.
The exercise imports no document, including Cyril’s denial about origin.
After `pop` the pool again gives OPEN for the title. OPEN means neither
sign follows in this fragment. N differs from the constructive proof
in [Conversation.neither](../../agda/Conversation.agda) that a solo
derivation of the title at the earlier stage is impossible.

## Which private states can share a message?

Each speaker independently takes any subset of the indicated grants,
including none. A grant may occur at both voices. Each sends one
deterministic message based only on that subset. A reader must recover
the exact pooled verdict from the two messages for every ordered pair.
The speakers may use different codes. There is no interaction or
additional report of personal verdicts.

For CID the messages are ∅, C, I, D, CI, CD, ID and CID. A reader
takes their union and tests for all three letters. To see why even
seven messages fail, consider any two different subsets at A. B can
supply exactly the other two premises besides a letter on which they
differ. For instance ID tests C, CD tests I and CI tests D. Only the
subset containing the chosen letter now gives support. If A sent the
same message in both cases the reader would see identical inputs.
Exchanging A and B gives the other lower bound.

What if W itself can be granted? The Catholic–Assyrian declaration
(`1994`) has both W and the title in the local mapping for
[Union and Marian titles](../../sources/04-ephesus/case.json#L37-L48).
This hypothetical variation admits W alone as an extra input.
It might seem to require a fourth bit. Yet for this one question each
speaker can replace W by CI in the message and remove duplicates.
Either contribution completes the birth step with every partner.
For each choice of D present or absent, the four birth reports are

| Report | Private grants among C, I and W |
| --- | --- |
| ∅ | ∅ |
| C | C |
| I | I |
| CI | CI, W, CW, IW, CIW |

This substitution does not infer C or I from W. It discards the
difference between a granted and a derived birth. Ignoring W altogether
fails with D opposite W versus D opposite ∅. The original three tests
still separate all eight reports since the partner can withhold W.

Allowing N independently at either voice doubles each alphabet. The
reader also needs to know whether either message carries N. A partner
with CID and no denial distinguishes its absence from its presence by
SUPPORTED versus BOTH. Differences in positive support remain visible
even with a denial. Thus three fixed bits per speaker suffice and are
necessary without N, four with N.

## How many signs distinguish a system of reports?

Write $L$ for a nonempty finite join-semilattice, ordered by
$x\le y$ when $x\vee y=y$. A sign is a monotone map to $0<1$.
One verdict pairs two independent signs, affirmation and denial, in
the order of increasing evidence. A family distinguishes **in context**
if distinct $x,y$ give different vectors at $x\vee z,y\vee z$ for some
partner $z$. A stronger requirement asks that the vectors themselves
identify the states and combine by coordinatewise OR.

Let $M$ consist of the elements $m$ with exactly one upper cover $m^+$
(a minimal element strictly above $m$). Write $h$ for the largest
number of members of $M$ in a chain, zero for empty $M$.

**Claim.** The least number of signs is $|M|$ for separating join
homomorphisms and $h$ for contextual distinction by monotone queries.
With freely paired signs these cost $\lceil |M|/2\rceil$ and
$\lceil h/2\rceil$ verdicts respectively.

**Proof.** For each $m$ the cut $b_m(x)=[x\not\le m]$ preserves joins
because a join lies below $m$ exactly when both arguments do.
For $x\not\le y$, choose a maximal $m\ge y$ with $x\not\le m$.
Every strict successor of $m$ lies above $m\vee x>m$, so this join
is its unique cover. Thus the cuts indexed by $M$ separate every pair.

Now consider any monotone sign distinguishing $m$ from $m^+$ after
joining a partner $z$. If $z\not\le m$, then $m\vee z$ already lies
above $m^+$ by finiteness, and both joins coincide. Otherwise the
two joins are just $m,m^+$. The sign must therefore have $m$ as a
**maximal zero**, since it is one everywhere strictly above $m$.
For a join homomorphism the nonempty zero set is downward closed and
closed under joins, hence has a greatest element. Only $b_m$ can do
this job. This proves the first minimum.

For a general monotone sign the maximal zeros form an antichain.
Covering $M$ needs at least $h$ such antichains. Grouping its elements
by the longest chain length in $M$ ending there gives exactly $h$,
since comparable elements have different lengths. For each group $G$
take the sign $\bigwedge_{m\in G} b_m$. Its zeros are precisely the
elements below some member of $G$. For the earlier $x,y,m$, the partner
$m$ leaves $y$ at $m$ and takes $x$ strictly above it. The group
containing $m$ separates these joins. This also proves a test for any
fixed family of monotone signs. It suffices and is necessary that their
maximal zeros together contain $M$. A spare sign may be constantly zero.

**Realization by grants.** With the empty grant set admitted, every
contextual quotient has a bottom, the class of that set. Thus the
three-element semilattice consisting of two incomparable minimal
elements and their join cannot occur as the entire quotient.
Conversely, for finite $L$
with bottom, one fresh input per nonbottom element suffices. A subset
maps onto its join, with empty join bottom, and union maps to join.
Every partner is reachable. Equal joins give identical rows and the
separation proof distinguishes unequal joins. Each constructed sign
can be implemented by one rule per inclusion-minimal successful input
set, directly from those inputs to a fresh output sign. This finite
program is acyclic and uses no output as a grant. Its vocabulary may
grow with $L$. With only nonempty
states and partners, singleton inputs for **all** elements realize
any finite $L$ by the same proof. The singleton semilattice needs no
questions. The cut embedding itself never requires a bottom.

On a four-element chain the three elements below the top form a chain
in $M$. One verdict fails even in context, despite its four possible
answers. Each sign can change only once. In contrast, for CID the
eight reports form the subset lattice under union. Its three members
of $M$ are CI, CD and ID. The positive title has exactly these maximal
zeros. One sign suffices in context, while three OR bits are necessary.
Indeed C and ID both leave the title open and their union proves it.

## Which distinctions does the title leave out?

With CIDWN available, each private closure is determined by its letters
after adding W whenever CI is present. The title follows exactly from
WD, and N remains independent. Of the eight subsets of CIW only CI
changes under this completion. Thus there are $7\cdot 4=28$ states,
ordered by inclusion with join given by completing the union.

In the CIW factor, C and I each have a single way up, to CW and IW
respectively. CW and IW each have only CIW above them. The empty set
and W each have multiple covers. In a product a cover increases just
one factor by a cover, so a unique cover requires all other factors
at their tops. D and N contribute one further case each. The resulting
six cuts are indispensable for OR. They fit into two antichains,
and CDN below CDWN forces two levels.

| One hypothetical verdict | Members of $M$ |
| --- | --- |
| Positive maximal zeros | CDN CIDW CIWN IDN |
| Negative maximal zeros | CDWN IDWN |

The first sign tests for **both** support and denial of the title
(WDN), the second for CI. These are two abstract outputs with no
historical attribution. For example W and CW give the same immediate
bits. Adding I makes the second bit true only for CW. By the proof,
this one verdict distinguishes all 28 rows.

The [registered predicates and rules](../../casaubon/corpus.py) impose
a sharper restriction. A fixed inventory of $n$ signed inputs has at
most $2^n$ private subsets regardless of the number of queries.
For ordinary atomic verdicts on CIDWN,
**three questions are necessary and sufficient**. W and CW differ in
closure only by C, W and IW only by I, and the empty state and N only
by N. In each pair the same difference is the most any partner can
expose. W already supplies the birth, no suffering premise is available,
and no rule consumes N. Consequently the questions must include C, I
and the title, up to sign. They suffice because C and I are visible
immediately, the title records N, and partners D and W test for W and
D respectively, even when the verdict becomes BOTH.

This explains the [16, 20 and 28 reports](theory.md#constructing-the-classes-without-a-table-of-partners).
The title treats W, CW, IW and CIW alike. Asking about C splits that
group in two and asking about I as well splits it in four, independently
for each choice of D and N. In Cyril II’s union and birth passage,
replacing CI by a direct W would preserve the title with D but lose
the separate evidence for identifying the child. Withholding I without
supplying W would leave the title OPEN on CD. Neither editorial trial
alters the indexed denial about the origin of divinity. The choice of
grants precedes closure, and changing the questions alone leaves that
choice fixed.

## Exhaustive check

| Inputs | States each | Pairs | Messages each | OPEN | SUPPORTED | OPPOSED | BOTH |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CID | 8 | 64 | 8 | 37 | 27 | 0 | 0 |
| CIDN | 16 | 256 | 16 | 37 | 27 | 111 | 81 |
| CIDW | 16 | 256 | 8 | 85 | 171 | 0 | 0 |
| CIDWN | 32 | 1024 | 16 | 85 | 171 | 255 | 513 |

The [test](../../tests/test_inquiry_minimal_pool.py) declares both
speakers even for empty subsets. It runs a fresh dialogue per cell,
counts distinct full rows and columns separately, and compares every
answer with the private code above. It checks the distinguishing
partners for every pair of states at each voice, stopping after the
four complete tables. From the repository root the offline command is

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_pool tests.test_structure_join
```

[Pooling.agda](../../agda/Pooling.agda) rules out combining personal
title verdicts alone. `TitleObservations.reconstruct` characterizes
CID, and its omission trials show why each named question matters.
`WordBirthObservations.noOriginalPredictor` shows why the old questions
even with personal titles miss W. The [proof guide](../laws/Conversation.md#which-questions-recover-the-pooled-proof)
leaves arbitrary encodings open. The distinguishing partners answer
that question and explain how an indispensable new observation can
leave the minimum alphabet unchanged.

The [coordinate check](../../tests/test_structure_join.py) tests all
25 ordered pairs of monotone bits on the four-element chain. It computes
the 28 closures from all 32 inputs, reads the two groups above, checks
their maximal zeros and compares rows over all 32 partners. Dropping
even one maximal zero loses distinctions. Dropping any individual OR cut merges
its index with its cover. The general bounds are paper proofs.

The alphabet bounds and trials with N are outside those Agda results.
Forward closure and backward certificates share inputs. Agda checks
the emitted contexts. These hypothetical distributions establish
neither historical attribution nor a minimum for interactive questioning,
other grants or recovery of the proof itself.
