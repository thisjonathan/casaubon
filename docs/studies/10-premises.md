# Case 10 · Who can prove the title?

How can A and B justify calling Mary *Theotokos* when neither can
do so alone? In [case 10](../../sources/10-premises/README.md) pooling
first changes what they can say about the child. A supplies the fact
of his human birth and B identifies him with the Word. Together they
can attribute that birth to the very person B calls divine.

The exercise divides one argument from [the Ephesus study](04-ephesus.md)
between two hypothetical speakers. Its [document list](../../sources/10-premises/case.json)
is empty. The division of premises is a construction. It records no
exchange between Cyril and Nestorius.

## What does Cyril deny?

**431 · Cyril of Alexandria, Second letter to Nestorius**  
[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml) · **Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local catalog gloss**

> Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

The catalog reports access only to the indexed passage. The transcription
and gloss above come from that record. The edition and the
[Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm)
are reference links. Neither external site was consulted here.

The phrase τὴν ἀρχὴν τοῦ εἶναι puts a beginning at issue. If the title
meant that Mary gave divinity its beginning, the clause would count
against it. Its sole linked grant is `!originates(mary,divine)`.
The affirmative question `originates(mary,divine)` is `OPPOSED` in `431`.

The [editorial reading](../../sources/README.md#where-the-interpretation-enters)
asks instead whom Mary bore. Although the letter discusses the title,
the mapping leaves it out of the grants. The answer to `theotokos(mary)`
is `SUPPORTED` by inference. All three positive premises come from the
wider mapping [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The quoted denial alone supplies none of them.

## Where the speakers need each other

A grants `born(child,mary,human)`. The slots of
[`born(Person,Person,Nature)`](../../casaubon/corpus.py#L37-L42) name the
child, mother and respect. A lacks both the identity of the child with
the Word and the Word’s divinity. B grants `god(word)` and temporarily
assumes `sameperson(child,word)`, but lacks the child’s birth.

The [two rules](../../casaubon/corpus.py#L68-L77) explain the gain from
pooling. At `birth`, B’s identity premise lets A’s claim about the child
become `born(word,mary,human)`. Only the subject’s name changes. At
`title`, B’s `god(word)` combines with that joint result to yield
`theotokos(mary)`. The birth remains human throughout.

For grants G, let C(G) be their [signed closure](../../casaubon/dialogue.py#L111-L140).
Just before the denial, comparison finds no common conclusion in
C(A) ∩ C(B). Even C(A) ∪ C(B) contains only the three premises.
The [pooled question](../dialogues/README.md#commands) computes C(A ∪ B)
for one turn. It contains all five claims because the rules can now
draw on both speakers. Neither speaker acquires the other’s grants.

## Replay the original

These commands locate the clause, check the two questions and replay the
[complete transcript](../../sources/10-premises/dialogue.txt#L1-L16) from
the repository root.

```sh
python3.12 -B -m casaubon catalog --document 431 'ἀρχὴν'
python3.12 -B -m casaubon source 431 'originates(mary,divine)'
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon run 10
```

The original and each trial below begin with no documents, commitments
or lexical readings. The signs `+` and `-` report the signed claim’s
status **before** commitment. All four commitments in the original
report `OPEN` at that point.

| Lines | Change | Answers in query order |
| --- | --- | --- |
| 2–6 | A grants the child’s birth and B grants divinity | B and the pool both get `OPEN` for the title |
| 7–11 | Inside `push`, B adds identity | B `OPEN`, A `OPEN`, pool `SUPPORTED` |
| 12–14 | A adds `!theotokos(mary)` | Pool gets `BOTH` for the title and `OPEN` for `originates(mary,divine)` |
| 15–16 | `pop` removes identity and the denial | Pool gets `OPEN` for the title |

A’s temporary denial leaves the positive proof intact. The pool can
prove both signs of the title, yet neither sign of origin. The exercise
never imported Cyril’s denial about origin. `OPEN` concerns only the
selected fragment and rules. It leaves the wider historical question
undecided.

### What does discharge remove?

If `pop` merely withdrew A’s objection, the title would still follow.
In fact it restores the grants of line 6. Without B’s identity premise
even the first inference fails. This counterfactual from the
[case notes](../../sources/10-premises/README.md#why-this-matters-to-the-first-study)
moves line 8 just before `push`, so only the denial expires.

Each block here and below runs in a fresh `python3.12 -B dialogue.py`
session at the repository root. Comments give expected answers.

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

Lines 3, 4 and 8–11 isolate the three perspectives before the denial.

```text
A + born(child,mary,human)     # OPEN
B + god(word)                  # OPEN
B + sameperson(child,word)     # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

Lines 3, 4, 8 and 11 suffice for the pooled proof alone. The grants
declare both speakers and there is no scope to restore.

The [test](../../tests/test_study_10.py) keeps the three questions and
tries all eight subsets of the commitments. The solo questions declare
both speakers even when a grant is deleted. Only the full set supports
the pooled title. All seven proper subsets leave it `OPEN`. This minimum
holds for deletions from the original proof. Allowing a new premise
changes the minimum, as the next trial shows.

## Two controls with the same pooled grants

**Divided premises.** In this hypothetical trial A
grants the intermediate conclusion directly. B supplies divinity alone.

```text
A + born(word,mary,human)      # OPEN
B + god(word)                  # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

**Shared premises.** Here each speaker grants both premises.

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

These are the complete signed sets. Both pools prove the same title.
Only the second pair can each give the proof independently.

The [conversation proof note](../laws/Conversation.md#two-routes-to-the-title)
tests whether independent support also requires common premises.
In its hypothetical trial A adopts `431` and B grants the title directly.
They share no grant, yet the title belongs to the intersection. In
the original dialogue neither rule applies until the premises are pooled.
In the note each already has a complete proof.

## How many witnesses does a coalition need?

Two contributions can come from one hand. The
[document search](../research/hidden-bridges.md) keeps each of the 22
mappings intact. The deletion test above separates three premises.
Neither count tells us which minimal arguments survive if one editor
owns several independently removable premises.

In this hypothetical trial A and B keep their parts of the reduced
dialogue. Each letter after `#` names a unit we can withdraw. B's two
grants travel together. One editor E can supply identity (I), divinity
(D) and the Word’s human birth (W) separately. I and D deliberately
repeat B's grants so we can test whether the proof needs B as their
supplier. W bypasses the identification. It follows the example of
[`1994`, Union and Marian titles](../../sources/04-ephesus/case.json#L41-L48)
in granting that birth directly. Importing the whole
[declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
would also grant the title. Only the local mapping was consulted.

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

Each subset starts afresh. The declarations keep the question legal
even with all six commitments deleted. The full pool gives SUPPORTED.
We retain a successful set only if **every proper subset** fails.
In the second row E supplies all three editorial grants or none.

| Units | Subsets | SUPPORTED | All minimal coalitions |
| --- | ---: | ---: | --- |
| ABIDW | 32 | 17 | AB, BW, DW, AID |
| ABE | 8 | 5 | E, AB |

All other pools give OPEN in this fragment. No subset supplies a denial.
AB needs both witnesses without editorial help. BW uses B’s divinity
with the editor’s direct birth. DW needs the editor alone. AID still
needs A’s child premise and both editorial contributions, even though
a shorter proof exists elsewhere. Removing W leaves E with just I and D,
so E loses the title while AB still proves it. Counting DW as two
witnesses would mistake the number of premises for the number of people.

What disappears when we compare the two sides? Here C means the child’s
human birth and T the title. Each side first pools its own grants.
The common consequences include any common grants. The last column
contains only signs absent from **both** separate closures.

| Left and right | Common grants | Common consequences | Left alone | Right alone | Pooled only |
| --- | --- | --- | --- | --- | --- |
| A and B | ∅ | ∅ | C | I, D | W, T |
| AB and E | I, D | I, D, W, T | C | ∅ | ∅ |

AB infers W where E grants it. Their agreement on T conceals that
difference. [WordBirthObservations.reconstruct](../../agda/Pooling.agda)
explains the two routes for **two** voices restricted to these four
positive premises. Divinity must accompany either W or the pair C and I.
The theorem does not assign the grants to authors. The three-voice
[subset check](../../tests/test_foundations_coalitions.py) compares
each Python replay with that condition and checks the complete signed
closures. It exhausts both rows without truncation.

**Does the displayed proof need B?** In the full hypothetical trial,
`A&B&E ? theotokos(mary)` pairs E’s direct grant of the Word’s human
birth with B’s `god(word)`. Asking `E&B&A ? theotokos(mary)` next
credits E with both premises. For a repeated local grant the
[interpreter](../../casaubon/dialogue.py#L185-L193) keeps the first
supplier in the question, even though B committed earlier.

Both answers are `SUPPORTED` with the same complete signed closure
{C, I, D, W, T}. For every subset above, reversing the question leaves
the same set of grants, and the rules consult only those signs. The
minimal coalitions therefore stay fixed. E alone suffices even when
the displayed proof cites B. The order tells us nothing further about
whom Cyril says Mary bore.

```sh
python3.12 -B -m unittest tests.test_foundations_coalitions
```

## How much does a reply save?

The [contextual equivalence theorem](../research/theory.md#the-smallest-report-for-arbitrary-pooling)
identifies what each speaker must disclose **before hearing the other**.
Two states can share a message exactly when every partner gives the
same pooled answer with either. [Pool.lower](../../agda/Contextual.agda)
proves necessity for separate encoders. The [title calculation](../research/minimal-pool.md)
is an instance. A reply can depend on the first message, so the theorem
alone gives no lower bound on the length of that exchange.

Suppose **both speakers must learn the exact pooled verdict**. Each
privately chooses any subset of CID, with W and the signed denial N
(`!theotokos(mary)`) independently available as optional extensions
of the vocabulary. Empty and overlapping choices are legal. Both know
the vocabulary and rules. Neither starts with the other's grants or
solo answer. In both protocols we count total bits in the worst case,
with deterministic, error-free communication. Simultaneous messages
have fixed widths and cross unseen. In an interactive binary tree the
bits already exchanged determine who speaks next or whether to stop.
Timing and silence convey nothing.

**Interaction saves two bits.** Without N, 6 simultaneous bits fall to
4 interactive bits with 15 leaves. With N, 8 simultaneous bits fall to
6 interactive bits with 45 leaves. A leaf is a completed transcript.
Both minima hold whether or not W can be granted directly.

For this observation alone W fills both the C and I positions in a
report. Either W or CI suffices for the birth step with every partner.
This coding licenses no inference from W back to C or I. In the reduced
dialogue A sends `100` in CID order. B need only answer whether both
missing positions are filled. With ID the reply is `1` (SUPPORTED).
With D alone it is `0` (OPEN). A learns the result without needing
to distinguish ID from CID.

### Could more turns save another bit?

More generally, suppose the positive sign holds exactly when the
two reports together cover all $n \ge 1$ positions. Every subset is
available at each voice. A separate negative sign, when allowed, is
the OR of two independent denial bits. Then the simultaneous minimum
is $2n$ bits and the interactive minimum is $n+1$ bits. Allowing the
denial adds **two bits to each minimum**.

For the simultaneous bound, a partner covering everything except one
position tests that position. A partner without a denial tests the
other's denial bit, even when the positive sign holds. Thus each
speaker must distinguish every report, since the other could otherwise
receive the same message with the same private input and need different
answers. Exchanging the reports suffices.

For interaction A sends the whole report first. B answers two questions
in order, omitting each bit already settled by A's report.

1. Does B cover every gap? A full report settles this in advance.
2. If N is allowed, does B deny the title? A's own denial already
   settles the pooled negative sign whenever A gives it.

Both can read the result from the transcript. With $m=2^n$ there
are $2(m-1)+1$ transcripts for the positive question alone. Each
incomplete first report permits both replies and the full report
requires none. An independent denial triples this count, since A can
deny outright or leave B two possible replies.

For a lower bound allowing **any number of turns**, arrange the input
pairs in a matrix. Each transcript selects a rectangle of rows and
columns. Initially all pairs are possible and each bit restricts only
the sender's side. Within a leaf A's output is constant along each row
and B's along each column. Since both must be right, the whole rectangle
has one verdict. For each verdict its zero-one indicator matrix is
therefore a sum of disjoint rectangle indicators, each of rank one
(a column times a row). Over the field of two elements the **sum of
the verdict ranks** bounds the number of leaves from below.

Index rows by the set X missing at A and columns by the set Y present
at B, in the same order of increasing size. Success means
$X \subseteq Y$. Its matrix is upper triangular with diagonal ones,
of rank $m$. Failure has a zero row at empty X, so rank at most $m-1$.
Since the two matrices sum to the all-ones matrix of rank one, failure
has rank at least $m-1$ as well.

With denial, each such matrix $M$ gives two verdict matrices. In blocks
ordered by absence then presence of N, the no-denial matrix has just
one nonzero block, $M$ at top left. The denial matrix has $M$ in the
other three blocks and zero at top left. Swapping its block columns
and adding the top block row to the bottom gives two diagonal copies
of $M$. Thus the ranks triple in total. The protocol attains both leaf
bounds, $2m-1$ and $3(2m-1)$. These exceed $m$ and $4m$ respectively
for $m \ge 2$. A tree of depth $d$ has at most $2^d$ leaves, proving
both worst-case minima. Restricting to inputs without W already forces
these bounds.

The saving concerns a verdict. It cannot tell us whether Cyril granted
the birth directly. Reading his closing denial as N would require the
additional identification of bearing the Word with giving divinity
its beginning. Adding N to the three affirmations would yield BOTH.
The catalog instead links the denial to origin, leaving the inferred
title SUPPORTED in `431`. The communication argument changes no mapping.

The [offline test](../../tests/test_structure_protocol.py) starts each
pair with `use none`, `A uses none` and `B uses none`, adds the chosen
commitments and asks `A&B ? theotokos(mary)`. It replays all 32 × 32
pairs once and restricts that matrix for the smaller vocabularies.
It checks both message counts, every decoded answer and the rank and
depth bounds. Dropping B's last bit can hide either support or denial.
The general argument above is a paper proof.

```sh
python3.12 -B -m unittest tests.test_structure_protocol
```

## What the proofs cover

In [Conversation.agda](../../agda/Conversation.agda#L84-L145), `pooled`
builds the distributed proof and `neither` maps a purported solo proof to
the empty type. That constructive negation of derivability differs from
A’s signed denial on line 12. [Answer 93](../../agda/Sessions.agda#L1437-L1439)
checks the original pooled support. [Answers 95–96](../../agda/Sessions.agda#L1466-L1479)
cover conflict and open origin. [Answers 89 and 97](../../agda/Sessions.agda#L1336-L1342)
reuse the same absence proofs because `pop` restores the earlier grants.

Forward closure and backward certificates use the same grants and rules.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The scope variation and controls are Python replays. These checks cannot
establish the historical reading of the title.
