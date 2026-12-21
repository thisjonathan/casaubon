# Case 10 · Who can prove the title?

Cyril’s explanation of the title *Theotokos* contains a denial.
The Word’s divinity did not take its beginning from Mary. How, then,
does an argument about the child she bore warrant the title? In
[case 10](../../sources/10-premises/README.md) the decisive step is
to identify the child with the Word. That identification allows us
to attribute the human birth to the very person the letter calls divine.

The exercise divides one argument from [the Ephesus study](04-ephesus.md)
between two hypothetical speakers. A affirms that Mary bore the child
in his humanity. B affirms the Word’s divinity and provisionally
identifies the child with the Word. Together they can prove the title,
although neither can prove it alone. At the point when the proof first
succeeds, the speakers have no conclusion in common. The empty
[document list](../../sources/10-premises/case.json) matters here.
Neither speaker can draw on the rest of the letter to complete the
argument. The division records no exchange between Cyril and Nestorius.

## What does Cyril deny?

**431 · Cyril of Alexandria, Second letter to Nestorius**  
[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml) · **Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local catalog gloss**

> Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

The transcription and gloss come from the catalog, which reports access
only to the indexed passage. The edition and the
[Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm)
are reference links. Neither external site was consulted here.

If calling Mary *Theotokos* meant that she gave divinity its beginning,
Cyril’s explanation would count against the title. The phrase
τὴν ἀρχὴν τοῦ εἶναι puts a beginning at issue, and the gloss takes
the Word’s divinity to be what did not begin with Mary. Accordingly
the catalog links just one grant to the clause, `!originates(mary,divine)`.
In `431` the affirmative question `originates(mary,divine)` is `OPPOSED`.

The [editorial reading](../../sources/README.md#where-the-interpretation-enters)
takes the title to identify whom Mary bore. Although Cyril discusses
the title, the editor leaves it out of the grants so that we can ask
how it follows. The answer to `theotokos(mary)` in `431` is `SUPPORTED`
by inference. All three positive premises come from the wider mapping
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The quoted denial supplies none of them. Dividing those premises lets
us see exactly where the argument would fail for each speaker.

## Where the speakers need each other

A’s sole commitment, `born(child,mary,human)`, tells us that Mary
bore the child in his humanity. The three places in
[`born(Person,Person,Nature)`](../../casaubon/corpus.py#L37-L42) specify
the child, the mother and the respect in which the birth is affirmed.
A has no grounds for identifying the child with the Word or for
affirming the Word’s divinity. B grants `god(word)` and, for the
duration of a supposition, `sameperson(child,word)`. Even then B
has said nothing about a birth.

The first of the [two rules](../../casaubon/corpus.py#L68-L77) already
requires both speakers. By `birth`, B’s identification allows us to
name the Word as the subject of the birth A affirms. In
`born(word,mary,human)` only the subject’s name has changed. The
birth remains human. Now `title` combines this joint conclusion with
B’s `god(word)` to yield `theotokos(mary)`.

The difference lies in whether we apply the rules before or after
combining the grants. The [signed closure](../../casaubon/dialogue.py#L111-L140)
of a set of grants G, written C(G), includes the grants themselves
and everything that follows from them. It keeps affirmations and
denials distinct.

Just before A’s denial, comparison finds nothing in C(A) ∩ C(B).
Even a list of everything either speaker can establish, C(A) ∪ C(B),
contains only the three premises. The [pooled question](../dialogues/README.md#commands)
brings the premises together **before** applying the rules. Its answer
draws on all five claims in C(A ∪ B), including the Word’s human birth
and Mary’s title. The pool lasts for one turn. Neither speaker acquires
the other’s commitments.

## Replay the original

The [complete transcript](../../sources/10-premises/dialogue.txt#L1-L16)
lets us follow the title as the speakers introduce and then
withdraw a supposition. From the repository root these commands
locate the clause, check the two questions in `431` and replay case 10.

```sh
python3.12 -B -m casaubon catalog --document 431 'ἀρχὴν'
python3.12 -B -m casaubon source 431 'originates(mary,divine)'
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon run 10
```

The original and each trial below start without documents, commitments
or lexical readings. On a `+` or `-` move the speaker first learns the
status of the signed claim **before** commitment. All four such reports
in the original are `OPEN`. The questions in the table show what follows
once the speaker has made the commitment.

| Lines | Change | Answers in query order |
| --- | --- | --- |
| 2–6 | A grants the child’s birth and B grants divinity | B and the pool both get `OPEN` for the title |
| 7–11 | Inside `push`, B adds identity | B `OPEN`, A `OPEN`, pool `SUPPORTED` |
| 12–14 | A adds `!theotokos(mary)` | Pool gets `BOTH` for the title and `OPEN` for `originates(mary,divine)` |
| 15–16 | `pop` removes identity and the denial | Pool gets `OPEN` for the title |

On line 12 A denies the very title the pool has just proved. For A
alone the question was still open. Adding the denial leaves every
premise of the joint argument in place. That is why the pool now
proves both signs of the title (`BOTH`) while it can prove neither
sign of origin (`OPEN`). The exercise never
imported Cyril’s denial about origin. Here `OPEN` marks the limits of
the selected fragment and rules, leaving the wider historical question
undecided.

### What does discharge remove?

If `pop` merely withdrew A’s objection, the title would still follow.
Instead the pool returns to the answer of line 6. The supposition
opened by `push` included B’s identification as well as A’s denial,
so restoring the earlier grants removes the grounds for the very
first inference.

The counterfactual in the
[case notes](../../sources/10-premises/README.md#why-this-matters-to-the-first-study)
moves line 8 just before `push`. Only the denial now expires. Each
dialogue block here and below runs in a fresh `python3.12 -B dialogue.py`
session at the repository root. Comments give the expected answers.

```dialogue
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
push
A - theotokos(mary)
A&B ? theotokos(mary)          # BOTH
pop
A&B ? theotokos(mary)          # SUPPORTED
```

## Reduce the proof by deletion

Before discharge the pooled verdict is `BOTH` in each version.
Afterwards only the version that retains the identification gives
`SUPPORTED`. To see what sustains the proof while the identification
stands, we can set aside
the objection and keep lines 3, 4 and 8–11. The last three moves
ask the same question of B, A and the pool.

```text
A + born(child,mary,human)     # OPEN
B + god(word)                  # OPEN
B + sameperson(child,word)     # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

For the pooled proof alone, lines 3, 4, 8 and 11 suffice. The grants
declare both speakers and there is no scope to restore. Keeping the
two solo questions has a further advantage. They declare both speakers
even when a deletion leaves one or both without a grant.

The [test](../../tests/test_study_10.py) therefore keeps all three
questions through all eight subsets of the commitments. Neither speaker
ever proves the title alone. The pool succeeds only with the full set,
leaving the title `OPEN` in all seven proper subsets. Three premises
are indispensable if all we may do is delete moves from this proof.
But what if A can already name the Word as the one born of Mary?

## Two controls with the same pooled grants

**Divided premises.** In this hypothetical trial A grants directly
what the two speakers had to infer together. B supplies divinity
alone. The proof is shorter, yet each still needs the other.

```text
A + born(word,mary,human)      # OPEN
B + god(word)                  # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

**Shared premises.** Giving each speaker both premises leaves the
pool exactly as it was. The change appears in the two solo answers.

```text
A + born(word,mary,human)      # OPEN
B + god(word)                  # OPEN
A + god(word)                  # OPEN
B + born(word,mary,human)      # OPEN
B ? theotokos(mary)            # SUPPORTED
A ? theotokos(mary)            # SUPPORTED
A&B ? theotokos(mary)          # SUPPORTED
```

| Hypothetical control | Intersection | Pooled closure |
| --- | --- | --- |
| Split | Empty | Both inputs and `theotokos(mary)` |
| Shared | Both inputs and `theotokos(mary)` | Both inputs and `theotokos(mary)` |

The table gives the complete signed sets. Even a reader who knew
everything the pool could prove would have no way to tell these pairs
apart. In the first row the title appears only when we combine the
premises. In the second it belongs to the intersection because each
speaker can give the proof independently.

It might seem that independent support in turn requires common
premises. In the hypothetical trial in the
[conversation proof note](../laws/Conversation.md#two-routes-to-the-title),
A adopts `431` and so infers the title, while B grants the title
directly. They share no grant, yet the title belongs to the
intersection. In the original dialogue neither rule could apply until
the speakers pooled their premises. Here each already has a complete
proof, and their agreement leaves open how each came by it.

## How many witnesses does a coalition need?

Two contributions can come from one hand. The
[document search](../research/hidden-bridges.md) keeps each of the 22
mappings intact, whereas the deletion test treats the three premises
of the argument as separately removable. Neither count tells us how
many witnesses we need when one editor can supply several premises
and we can withdraw each of them separately.

In this hypothetical trial A and B retain their parts of the reduced
dialogue. Each letter after `#` names a unit we can withdraw. B’s two
grants travel together, while the editor E can supply identity (I),
divinity (D) and the Word’s human birth (W) separately. The duplication
of B’s grants in I and D is deliberate. It lets us distinguish needing
a premise from needing B to supply it.

With W the editor can bypass the identification altogether. The model
for this choice is the direct grant of the Word’s human birth in
[`1994`, Union and Marian titles](../../sources/04-ephesus/case.json#L41-L48).
Importing the whole
[declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
would also grant the very title whose proof is at issue. Only the
local mapping was consulted.

```dialogue
use none
A uses none
B uses none
E uses none
A + born(child,mary,human)    # A
B + god(word)                 # B
B + sameperson(child,word)    # B
E + sameperson(child,word)    # I
E + god(word)                 # D
E + born(word,mary,human)     # W
A&B&E ? theotokos(mary)
```

The full pool gives SUPPORTED. To find out whom we could do without,
we count a successful set as minimal only if **every proper subset**
fails. Each subset starts afresh, with the declarations keeping the
question legal even when all six commitments are deleted. The first
row allows the separate withdrawal of I, D and W. In the second E
supplies all three editorial grants or none.

| Units | Subsets | SUPPORTED | All minimal coalitions |
| --- | ---: | ---: | --- |
| ABIDW | 32 | 17 | AB, BW, DW, AID |
| ABE | 8 | 5 | E, AB |

AB appears in both rows because the two original witnesses need
each other in the absence of editorial help. The difference between
the rows is clearest in DW. Like BW, it joins the editor’s direct
grant of the birth to a grant of divinity. In BW that second grant
comes from B. In DW both come from E. Counting DW as two witnesses
would turn one editor into two people.

AID shows why minimality matters. Although DW is shorter, AID cannot
spare A’s premise about the child or either of the editor’s two
contributions. Without W the editor has only I and D and loses the
title, while AB still proves it. Since no subset supplies a denial,
every pool that falls short of support gives OPEN in this fragment.

We can now compare AB as a pair with the editor working alone. Here
C stands for the child’s human birth and T for the title. Each side
first pools its own grants. Common consequences include common grants,
while the last column records only signs absent from **both** separate
closures.

| Left and right | Common grants | Common consequences | Left alone | Right alone | Pooled only |
| --- | --- | --- | --- | --- | --- |
| A and B | ∅ | ∅ | C | I, D | W, T |
| AB and E | I, D | I, D, W, T | C | ∅ | ∅ |

W and T move together from the last column to the column of common
consequences. What A and B could establish only together, AB and E
can each establish independently. Yet even their agreement on W
conceals a difference in the argument. AB infers the Word’s human
birth from C and I, while E grants it directly.

[WordBirthObservations.reconstruct](../../agda/Pooling.agda) explains
both routes for **two** voices restricted to these four positive
premises. The title is supported exactly when divinity accompanies
either W or the pair C and I. The theorem leaves the authorship of
the grants unspecified. In the three-voice trial the
[subset check](../../tests/test_foundations_coalitions.py) compares
each Python replay with that condition and checks the complete signed
closures, exhausting both rows of the coalition table without truncation.

**Does the displayed proof need B?** In the full hypothetical trial,
`A&B&E ? theotokos(mary)` pairs E’s direct grant of the Word’s human
birth with B’s `god(word)`. Yet E alone suffices. Asking
`E&B&A ? theotokos(mary)` next credits E with both premises because
the [interpreter](../../casaubon/dialogue.py#L185-L193) keeps the first
supplier of a repeated local grant in the question, even though B
committed earlier.

Both answers are `SUPPORTED` with the same complete signed closure
{C, I, D, W, T}. Reversing the question preserves the set of grants
for every subset above. Since the rules consult only those signs,
the minimal coalitions stay fixed. The order explains the credit B
receives in one proof. It tells us nothing further about whom Cyril
says Mary bore.

```sh
python3.12 -B -m unittest tests.test_foundations_coalitions
```

## How much does a reply save?

A and B can learn the pooled answer without settling who deserves
credit for each premise. Their solo answers, however, tell them too
little. In the original dialogue both still leave the title open
when B’s identification makes the pooled proof possible. How much of
what each privately grants must the other learn?

The [contextual equivalence theorem](../research/theory.md#the-smallest-report-for-arbitrary-pooling)
answers this question for messages sent **before hearing the other**.
Two private states can share a message exactly when every possible
partner gets the same pooled answer with either. [Pool.lower](../../agda/Contextual.agda)
proves necessity for separate encoders. The [title calculation](../research/minimal-pool.md)
is an instance. Once B has heard from A, however, B need only resolve
what A has left unsettled. The theorem alone gives no lower bound on
the length of that exchange.

Suppose **both speakers must learn the exact pooled verdict**. Each
privately chooses any subset of CID. We may extend the vocabulary
independently by W and by the signed denial N (`!theotokos(mary)`).
Empty and overlapping choices are legal. Both speakers know the rules
and vocabulary, but neither starts with the other’s grants or solo
answer.

We count the total bits exchanged in the worst case, requiring
deterministic, error-free communication. Simultaneous messages have
fixed widths and cross unseen. In an interactive binary tree the bits
already exchanged determine who speaks next or whether to stop.
Timing and silence convey nothing.

**Interaction saves two bits.** Without N, 6 simultaneous bits fall to
4 interactive bits with 15 leaves. With N, 8 simultaneous bits fall to
6 interactive bits with 45 leaves. A leaf is a completed transcript.
Both minima hold whether or not W can be granted directly.

The reduced dialogue illustrates the saving. With the three original
premises available, A sends `100` in CID order. B now need only say
whether both missing positions are filled. With ID the reply is `1`
(SUPPORTED), whereas with D alone it is `0` (OPEN). A learns the
answer without having to distinguish ID from CID.

The option of granting W directly costs nothing extra because W and
CI settle the birth step equally well with every partner. For the
purpose of reporting this verdict alone, W fills both the C and I
positions. That convention licenses no inference from W back to C
or I.

### Could more turns save another bit?

The reason the reply can be so short is that B can answer for all
of A’s gaps at once. More generally, suppose the positive sign holds
exactly when the two reports together cover all $n \ge 1$ positions,
with every subset available to each speaker. Without a denial the
simultaneous minimum is $2n$ bits and the interactive minimum is
$n+1$ bits. If we allow a separate negative sign given by the OR of
two independent denial bits, we add **two bits to each minimum**.

To see why simultaneous messages must distinguish every report,
consider two reports that differ at one position, possibly among
others. A partner who covers everything except that position needs
different answers for the two reports. If both reports produced the
same message, the partner would have to tell them apart with the
same private input. Likewise a partner without a denial can detect
a difference in the other’s denial bit even when the positive sign
holds. Exchanging the full reports meets the resulting bound.

In the interactive protocol A sends the whole report first. B then
answers the following questions in order, omitting each bit that
A’s report has already settled.

1. Does B cover every gap? A full report settles this in advance.
2. If N is allowed, does B deny the title? A’s own denial already
   settles the pooled negative sign whenever A gives it.

Both speakers can read the result from the transcript. Of the $m=2^n$
possible first reports on the positive question, each incomplete one
admits both replies, while the full report requires none. That gives
$2(m-1)+1$ transcripts. An independent denial triples the count because
A can deny outright or leave B two possible replies.

To rule out a shorter exchange with **any number of turns**, we need
a lower bound on the number of leaves. In a matrix of input pairs,
the pairs still possible after any transcript form a rectangle.
We start with the whole matrix and each bit restricts only the
sender’s side. At a leaf, A has the same private input and transcript
along a given row, so A’s answer is constant there. B’s answer is
likewise constant down each column. Since both must be right, the
entire rectangle has one verdict.

For each verdict the zero-one matrix marking where it occurs is
therefore a sum of indicators of disjoint leaf rectangles. Each
nonempty rectangle has rank one, since its indicator is a column
times a row. Its contribution to the rank is at most one. Over the
field of two elements the **sum of the verdict ranks** thus bounds
the number of leaves from below.

For the positive question, index rows by the set X missing at A and
columns by the set Y present at B, using the same order of increasing
size. Success means $X \subseteq Y$, so its matrix is upper triangular
with diagonal ones and has rank $m$. Failure has a zero row at empty
X, giving rank at most $m-1$. Conversely, subtracting the failure
matrix from the all-ones matrix of rank one recovers the full-rank
success matrix. Failure must therefore have rank at least $m-1$.

An independent denial splits each such matrix $M$ into two verdict
matrices. Ordering each speaker’s inputs by absence then presence of
N puts the only nonzero block of the no-denial matrix, $M$, at top
left. In the denial matrix $M$ occupies the other three blocks, with
zero at top left. Swapping its block columns and adding the top block
row to the bottom gives two diagonal copies of $M$. Together the two
verdict matrices thus contribute three times the original rank.

The protocol attains both lower bounds on leaves, $2m-1$ and
$3(2m-1)$. These exceed $m$ and $4m$ respectively for $m \ge 2$.
Since a tree of depth $d$ has at most $2^d$ leaves, saving even one
more bit in the worst case would leave too few transcripts in either
case. Inputs without W already force these bounds.

The saving concerns only the verdict. Just as A in the reduced
dialogue need never learn whether B also grants C, we cannot tell
from the verdict whether Cyril granted the Word’s human birth
directly. To count his closing denial as N we would have to identify
bearing the Word with
giving divinity its beginning. Adding N to the three affirmations
would yield BOTH. The catalog links the denial to origin, leaving the
inferred title SUPPORTED in `431`. The communication argument changes
no mapping.

The general bound is a paper proof. For the title, the
[offline test](../../tests/test_structure_protocol.py) starts each
pair with `use none`, `A uses none` and `B uses none`, adds the chosen
commitments and asks `A&B ? theotokos(mary)`. It replays all 32 × 32
pairs once and restricts the resulting matrix for the smaller
vocabularies. It checks both message counts, every decoded answer
and the rank and depth bounds. Dropping B’s last bit can hide either
support or denial.

```sh
python3.12 -B -m unittest tests.test_structure_protocol
```

## What the proofs cover

There is a difference between showing that A cannot prove the title
and giving A grounds to deny it. In
[Conversation.agda](../../agda/Conversation.agda#L84-L145), `pooled`
builds the distributed proof, while `neither` maps a purported proof
by either speaker alone to the empty type. This constructive negation
of derivability leaves A’s own commitments untouched. The signed
denial on line 12 is a further commitment.

The certificates follow that distinction through the original exchange.
[Answer 93](../../agda/Sessions.agda#L1437-L1439) checks the pooled
support before A objects. [Answers 95–96](../../agda/Sessions.agda#L1466-L1479)
cover the ensuing conflict over the title and the open question of
origin. [Answers 89 and 97](../../agda/Sessions.agda#L1336-L1342)
reuse the same absence proofs because `pop` restores the earlier grants.

Forward closure and backward certificates use the same grants and
rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The scope variation and controls are Python replays.

On the reading with which we began, the first thing the speakers
can say together that neither can say alone is that Mary bore the
Word in his humanity. The title follows from that joint conclusion.
To count it as something both speakers already held in common would
erase the very step that made their collaboration necessary. Whether
the title should be read this way in Cyril’s letter remains a question
for the text.
