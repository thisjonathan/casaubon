# Case 10 · Who can prove the title?

Cyril of Alexandria calls Mary *Theotokos*, Mother of God, yet
denies that the divinity of the Word, God’s Son, began with her.
If the title tells us **whom Mary bore**, the claims can stand
together. What connects the birth of a human child to the claim
that the Word is God?

In [case 10](../../sources/10-premises/README.md) two invented readers
divide the argument from [the Ephesus study](04-ephesus.md). A speaks
of the birth, B of the Word. Once B identifies the child with the
Word, we can prove the title from their combined testimony. Could
we then say that both readers agree on the title? At that moment
they have no conclusion in common.

Their [document list](../../sources/10-premises/case.json) is empty
so neither can borrow a missing premise from the letter. The dialogue
records no exchange between Cyril and Nestorius.

## What does Cyril deny?

**431 · Cyril of Alexandria, Second letter to Nestorius**  
[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml) · **Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local catalog gloss**

> Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

The transcription and gloss come from the catalog, which reports
access only to the indexed passage. The edition and the
[Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm)
are reference links. Neither external site was consulted here.

The phrase τὴν ἀρχὴν τοῦ εἶναι puts a beginning at issue. If
*Theotokos* meant that Mary gave divinity its beginning, the clause
would count against the title. The catalog records just one commitment,
or *grant*, here. Following the gloss, `!originates(mary,divine)`
denies that the Word’s divinity began with Mary. The exclamation mark
signals denial, so the affirmative question `originates(mary,divine)`
gets the answer `OPPOSED` in the selection labelled `431`.

On the [editorial reading](../../sources/README.md#where-the-interpretation-enters),
the title identifies the person Mary bore. To see whether it follows,
the editor omits the title from the grants even though the letter
discusses it. The answer to `theotokos(mary)` in `431` is `SUPPORTED`
by inference. All three premises come from the wider mapping
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The quoted denial supplies none of them.

## Where the speakers need each other

A grants that Mary bore the child in his humanity,
`born(child,mary,human)`. The three places in
[`born(Person,Person,Nature)`](../../casaubon/corpus.py#L37-L42)
tell us who was born, to whom and in what respect. B grants that
the Word is God, `god(word)`. Even if we accept everything both
speakers have said, we still lack a reason to think that the child
A speaks of is the person B calls divine.

Now B grants for the sake of argument that the child and the Word
are the same person, `sameperson(child,word)`. B still says nothing
about a birth. And A still has only the account of the birth, since
each speaker’s commitments are private. Neither can draw on the
other’s grants when answering alone.

Already the first of the [two rules](../../casaubon/corpus.py#L68-L77)
needs both speakers. By `birth`, B’s identification lets us put the
Word’s name in the first place of A’s statement, giving
`born(word,mary,human)`. The mother is still Mary and the birth is
still human. The rule `title` combines this first joint conclusion
with B’s affirmation that the Word is God to yield `theotokos(mary)`.

Imagine giving each speaker a page just before A objects to the
title. On it we write the speaker’s grants and everything that
follows from them, keeping affirmations and denials distinct.
For grants G this list is called the [signed closure](../../casaubon/dialogue.py#L111-L140),
written C(G). Here A and B stand for the grants on the two pages.

No entry appears on both pages. In symbols, the intersection C(A) ∩ C(B)
is empty. Even copying every entry from either page into one list,
C(A) ∪ C(B), gives us just the three premises. A
[pooled question](../dialogues/README.md#commands) lets us **reason
from the combined list** for one turn. The five claims in C(A ∪ B)
include two we could find on neither page, the Word’s human birth
and Mary’s title.

## Replay the original

The [complete transcript](../../sources/10-premises/dialogue.txt#L1-L16)
shows how long the joint proof lasts. From the repository root these
commands locate the clause, check the two questions in `431` and replay
case 10.

```sh
python3.12 -B -m casaubon catalog --document 431 'ἀρχὴν'
python3.12 -B -m casaubon source 431 'originates(mary,divine)'
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon run 10
```

The original and the trials below begin with no documents, commitments
or choices about how to read ambiguous words. A `+` affirms a claim
and a `-` denies it. Each move first reports whether the speaker
already has grounds for the claim or its opposite. All four reports
are `OPEN` in the original. The table follows the subsequent questions
(`?`), with `A&B` asking what the pair can establish together.

| Lines | Change | Answers in query order |
| --- | --- | --- |
| 2–6 | A grants the child’s birth and B grants divinity | B and the pool both get `OPEN` for the title |
| 7–11 | Inside `push`, B adds identity | B `OPEN`, A `OPEN`, pool `SUPPORTED` |
| 12–14 | A adds `!theotokos(mary)` | Pool gets `BOTH` for the title and `OPEN` for `originates(mary,divine)` |
| 15–16 | `pop` removes identity and the denial | Pool gets `OPEN` for the title |

On line 12 A denies the very title the pair has just proved. The
pooled question added nothing to A’s page, where the title was
still open. Since A’s objection withdraws none of the premises of
the proof, the pool can now both affirm and deny the title (`BOTH`).

Cyril’s denial concerns the origin of divinity. Without that clause
the pool has grounds for neither answer about origin (`OPEN`).
The difference from `OPPOSED` in `431` marks the limits of the
selected evidence and rules, leaving the wider historical question
undecided.

### What does discharge remove?

The move `push` marks the start of a temporary supposition. At `pop`
the speakers recover the commitments they had at `push`. B’s
identification and A’s objection both disappear, so the proof breaks
at the birth step and the pool returns to the answer of line 6.

If only A’s objection expired, the proof should survive. The
[case notes](../../sources/10-premises/README.md#why-this-matters-to-the-first-study)
suggest moving line 8 just before `push` to see whether it does.
Each dialogue block here and below runs in a fresh `python3.12 -B dialogue.py`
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

Both versions give `BOTH` before discharge. Afterwards only the one
that keeps the identification gives `SUPPORTED`. To see what else
the proof needs, we can keep lines 3, 4 and 8–11 of the original.
This leaves the three commitments in force and puts the same question
to B, A and the pool.

```text
A + born(child,mary,human)     # OPEN
B + god(word)                  # OPEN
B + sameperson(child,word)     # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

Lines 3, 4, 8 and 11 suffice for the pooled proof. The grants declare
both speakers and there is no scope to restore. Keeping the two solo
questions lets us go further. They declare both speakers even if we
delete every grant, so the pooled question remains legal.

The [test](../../tests/test_study_10.py) asks all three questions for
each of the eight subsets of commitments. Neither speaker ever proves
the title alone. Without the birth or the identification the pool
cannot say that Mary bore the Word. Without divinity it cannot pass
from that birth to the title. Hence all seven proper subsets give
`OPEN` for the pool. All three premises are indispensable **if we can
only delete moves**. What if A can name the Word as the one born
of Mary from the start?

## Two controls with the same pooled grants

**Divided premises.** In this hypothetical trial A grants the Word’s
human birth directly, dispensing with the first inference and hence
with B’s identification. A still needs B to supply divinity,
just as B needs A to supply the birth.

```text
A + born(word,mary,human)      # OPEN
B + god(word)                  # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

**Shared premises.** When each speaker grants both premises, the pool
gains nothing. The difference appears in the two solo answers.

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

The right column gives the complete signed closure in each trial.
Even knowing everything the pool can prove, we could never tell
which speakers need each other. The intersection distinguishes them
by keeping only what appears on both speakers’ pages.

Must speakers who agree on the title share a premise? In the
[conversation proof note](../laws/Conversation.md#two-routes-to-the-title),
A adopts `431` and infers the title, while B grants it outright.
They share a conclusion without a single common grant. Even when
two speakers use the same words, the meaning each gives them can
make it hard to tell whether they share a premise.

## Who concedes that the Son is God?

At the close of [Oration 29, §13](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1451-L1459),
Gregory of Nazianzus seems to give his opponents the very premise
B supplies. He writes *θεὸν μὲν εἶναι τὸν υἱὸν ὁμολογοῦσιν* (“they
admit that the Son is God”). But the concession comes under pressure,
and the answering *ὁμώνυμον δὲ* (“but a namesake”) restricts what
Gregory says they allow the Son to share with the Father. They concede
the name. Gregory has just argued in his own voice that what properly
bears the name is God by nature.

The objection in [§14](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1461-L1468)
makes a stronger reading tempting. After Gregory’s side asks whether
the Son is God only as a painted animal is an animal, the voice turns
at *τί γὰρ κωλύει, φασί* (“for what prevents it, they say”). The
objectors ask whether two things can be homonyms *καὶ κυρίως ἀμφότερα λέγεσθαι*
(“and both be properly so called”). On their analogy a land animal and
a fish can each quite properly be called a dog. Taking “properly” as
assent to Gregory’s criterion would give both sides the same premise.
Yet the example works precisely because the name can fit both creatures
for different reasons. [Gregory’s reply](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1526-L1544)
presses the inequality he attributes to his opponents. Neither creature
is less a dog, whereas they give the Son second place in honour.

We have the exchange as Gregory stages it, without an independent
account from his opponents. In a hypothetical replay B takes Gregory’s
side and grants `god(word)`, with `word` naming the Son and `god`
understood in Gregory’s stronger sense. A stands for the objectors.
Using `~` lets A mention the stronger claim without granting or denying
it, though it leaves their positive account of naming unrepresented.
A’s premise about the Word’s human birth comes entirely from the
divided control above. Neither voice in these chapters is arguing
for Mary’s title.

```sh
python3.12 -B -m casaubon.patristics oration-29 13
python3.12 -B -m casaubon.patristics oration-29 14
python3.12 -B dialogue.py <<'END'
A + born(word,mary,human)
B + god(word)
A ~ god(word)
A ? god(word)
B ? god(word)
A ? theotokos(mary)
A&B ? theotokos(mary)
END
```

Only the two moves about divinity vary across fresh sessions.
Each speaker either reports (`~`) or grants (`+`) the claim.

| A | B | A on divinity | B on divinity | A on the title | Pool on the title |
| --- | --- | --- | --- | --- | --- |
| `~` | `+` | OPEN | SUPPORTED | OPEN | SUPPORTED |
| `+` | `+` | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| `+` | `~` | SUPPORTED | OPEN | SUPPORTED | SUPPORTED |
| `~` | `~` | OPEN | OPEN | OPEN | OPEN |

The first two rows show what hangs on the sense of the concession.
If the objectors grant divinity in Gregory’s sense, A can prove the
title without B. Yet the only conclusion both can reach is `god(word)`,
since B still lacks the birth. In the third row A can again prove
the title alone, this time with no conclusion in common with B.

All three readings give the same pooled answer. Given the Word’s
human birth, either speaker can supply divinity. Only when both
merely report the claim does the proof fail. This is the direct
birth case of [WordBirthObservations.reconstruct](../../agda/Pooling.agda#L272-L279).
Any redistribution preserving the union of grants leaves its closure
fixed. To judge who made the concession we must return to the exchange.

The Greek excerpts follow the local *De Filio (Orat. 29)*, §§13–14,
without changes. The English glosses are
my tentative renderings. The [XML header](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L6-L80)
dates Arthur James Mason’s print edition to 1899 and the digital
publication to 2014. Neither dates the oration. Only the local XML
was consulted for the Greek. The [reader guide](../../sources/_texts/first1k/README.md)
identifies the key `oration-29` and credits
[Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg009/tlg2022.tlg009.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## How many witnesses does a coalition need?

B supplies two premises in the original proof. Should we count
that as one contribution or two? In the
[document search](../research/hidden-bridges.md) each of the 22
mappings stands or falls as a whole, so `431` supplies all three
premises together. Our deletion test lets us withdraw each separately.
A reader who accepts part of an editor’s account falls between
these extremes.

Suppose A and B keep their parts of the reduced dialogue and an
editor E offers further evidence. Each letter after `#` marks a unit
we can withdraw. B’s grants travel together, while E offers identity
(I), divinity (D) and the Word’s human birth (W) separately. I and D
repeat B’s grants on purpose. If the proof survives the loss of B,
we can ask which of B’s premises it still needs.

With W the editor can dispense with the identification altogether.
The precedent for granting the Word’s human birth directly comes from
the local mapping of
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

The full pool gives `SUPPORTED`. We call a successful selection
minimal if **every proper subset** fails. Each selection starts
afresh, with the declarations keeping the question legal even when
all six commitments are deleted. In the first row we can withdraw
I, D and W separately. In the second we can only withdraw E’s whole
contribution.

| Units | Subsets | SUPPORTED | All minimal coalitions |
| --- | ---: | ---: | --- |
| ABIDW | 32 | 17 | AB, BW, DW, AID |
| ABE | 8 | 5 | E, AB |

AB is minimal in both rows because without editorial help the
original witnesses need each other. BW and DW explain the difference.
Both use the editor’s direct grant of the birth. In BW divinity
comes from B, while in DW the editor supplies that premise too.
Counting DW as two witnesses would turn one editor into two people.
When we count by witness, E alone suffices.

AID is minimal even though DW is shorter. Without W the editor
needs A’s account of the birth, and A needs both I and D from the
editor. No contribution can be spared. Withholding W thus leaves E
unable to prove the title alone, while AB still proves it. Since no
subset supplies a denial, every unsuccessful pool gives `OPEN` in
this fragment.

Now give A and B a single page on which to record what they can
establish together. How much of it could E write independently?
Here C stands for the child’s human birth and T for the title.
Each side first pools its own grants. Common consequences include
common grants. The last column keeps only claims absent from **both**
separate pages.

| Left and right | Common grants | Common consequences | Left alone | Right alone | Pooled only |
| --- | --- | --- | --- | --- | --- |
| A and B | ∅ | ∅ | C | I, D | W, T |
| AB and E | I, D | I, D, W, T | C | ∅ | ∅ |

What A and B could establish only together, AB and E can each
establish independently. Even their agreement on W conceals a
difference in grounds. AB infers the Word’s human birth from C
and I, while E grants it directly. That is why W appears beside T
among the common consequences but only I and D are common grants.

Both routes figure in
[WordBirthObservations.reconstruct](../../agda/Pooling.agda).
For **two** voices restricted to these four positive premises,
the title is supported exactly when divinity accompanies either W
or the pair C and I. The theorem leaves the authorship of the grants
unspecified. For the three voices of our trial, the
[subset check](../../tests/test_foundations_coalitions.py) compares
each Python replay with that condition and checks the complete signed
closures across both rows of the coalition table without truncation.

**Does the displayed proof need B?** In the full trial
`A&B&E ? theotokos(mary)` pairs E’s grant of the Word’s human birth
with B’s `god(word)`. Yet `E&B&A ? theotokos(mary)` credits E with both.
Although B made the commitment earlier, the
[interpreter](../../casaubon/dialogue.py#L185-L193) credits the first
supplier of a repeated local grant in the order of the question.
The function `_context` takes the speakers in that order.

Both answers are `SUPPORTED` with the same complete signed closure
{C, I, D, W, T}. Reversing the question preserves the grants for
every subset above. Since the rules consult only those signs, the
minimal coalitions stay fixed. Seeing B named in one proof tells
us how that proof was chosen. To find out whether we need B we
have to try the argument without B.

```sh
python3.12 -B -m unittest tests.test_foundations_coalitions
```

## How much does a reply save?

Suppose neither speaker can see the other’s page. Exchanging their
private answers would tell them too little. In the original dialogue
B’s identification changes the pooled verdict on Mary’s title while
both private answers remain `OPEN`. How much of each page must the
other speaker learn?

For messages sent **before hearing the other**, the
[contextual equivalence theorem](../research/theory.md#the-smallest-report-for-arbitrary-pooling)
gives a test. Two pages can have the same summary exactly when any
possible partner gets the same pooled answer with either page.
[Pool.lower](../../agda/Contextual.agda) proves necessity for separate
encoders. The [title calculation](../research/minimal-pool.md) is an
instance. The theorem alone gives no lower bound on the length of a
conversation in which B can tailor a reply to A’s message.

Each speaker privately chooses any subset of the child’s birth (C),
identity (I) and divinity (D). We can also allow the Word’s birth
(W) and, independently, a denial of the title (N, `!theotokos(mary)`).
The choices may be empty or overlap. Both speakers know the rules
and vocabulary, but neither knows the other’s grants or solo answer.

In the reduced dialogue, with N excluded, A can send `100` in CID order.
Each position takes one bit, a yes or a no. A has C and needs I
and D. Now B can answer in a single bit whether both gaps are filled.
With ID the reply is `1` (SUPPORTED), whereas with D alone it is `0`
(OPEN). A need never learn whether B also grants C, since ID and CID
give A the same answer.

Even if we allow W, three positions still suffice for the positive
question. With every possible partner W settles the birth step as
fully as CI, so a speaker with W can mark both C and I as covered.
This shortcut for reporting the verdict licenses no inference from
W back to C or I.

We count the total bits sent in the worst case. Both speakers must
learn the exact verdict without error, following a deterministic
procedure. Simultaneous messages have fixed widths and cross unseen.
In an interactive exchange the bits so far determine who speaks next
or whether to stop. Timing and silence convey nothing. Drawing a
branch for each possible next bit gives a binary tree whose leaves
are the completed transcripts.

**Interaction saves two bits.** Without N, 6 simultaneous bits fall to
4 interactive bits with 15 leaves. With N, 8 simultaneous bits fall to
6 interactive bits with 45 leaves. Both minima hold whether or not W
can be granted directly.

### Could more turns save another bit?

B’s reply is short because a single answer covers all of A’s gaps.
Suppose more generally that the positive sign holds exactly when the
two reports together cover all $n \ge 1$ positions, with every subset
available to each speaker. Without a denial the simultaneous minimum
is $2n$ bits and the interactive minimum is $n+1$ bits. Allowing a
separate negative sign given by the OR of two independent denial bits
adds **two bits to each minimum**.

Why must simultaneous messages distinguish every report? Whenever
two reports differ at a position, a partner who covers everything
except that position needs a different answer for each report.
If both produced the same message, the partner would have to give
different answers on the same private input and message. Likewise
a partner without a denial can detect a difference in the other’s
denial bit even when the positive sign holds. Exchanging the full
reports meets the resulting bound.

In the interactive protocol A sends the whole report first. B then
answers the following questions in order, omitting each bit that
A’s report has already settled.

1. Does B cover every gap? A full report settles this in advance.
2. If N is allowed, does B deny the title? A’s own denial already
   settles the pooled negative sign whenever A gives it.

Both speakers can read the result from the transcript. Among the
$m=2^n$ possible first reports on the positive question, only the
full report needs no reply. Each incomplete report admits both
replies, giving $2(m-1)+1$ transcripts in all. An independent denial
triples the count because A can deny outright or leave B two possible
replies.

To rule out a shorter exchange with **any number of turns**, imagine
a table of pooled verdicts with a row for each possible page of A’s
and a column for each of B’s. Given the transcript so far, A’s next
bit depends only on A’s page, so it can eliminate only whole rows.
B’s bit can eliminate only whole columns. The remaining cells form
a rectangle, all combinations of the surviving rows and columns.

At a leaf A sees the same page and transcript across a given row,
so A’s answer is constant there. B’s answer is likewise constant
down each column. Since both must be right, the whole rectangle
has one verdict. We can therefore bound the number of transcripts
by asking how many such rectangles it takes to cover the table.

For each verdict make a matrix by writing 1 wherever it occurs and
0 elsewhere. Its *rank* is the smallest number of rows from which
we can obtain all the rows by addition, counting 1 plus 1 as 0
(arithmetic in the field of two elements). A nonempty rectangle
has rank one because all its nonzero rows are identical. Its
indicator is a column times a row. Adding the indicators of the
disjoint leaf rectangles for one verdict recovers its matrix, each
rectangle adding at most one to the rank. Thus the **sum of the
verdict ranks** bounds the number of leaves from below.

For the positive question, index rows by the set X missing at A and
columns by the set Y present at B, using the same order of increasing
size. Success means $X \subseteq Y$. The first 1 in each row falls
where Y equals X, since no earlier set contains X. This gives an
upper triangular matrix with diagonal ones. In any sum of distinct
rows the earliest 1 survives, so no row can be made by adding
others. The rank is $m$.

When X is empty, failure is impossible. That zero row in the failure
matrix limits its rank to $m-1$. Yet subtracting the failure matrix
from the all-ones matrix of rank one recovers
the full-rank success matrix, so failure must have rank at least
$m-1$.

An independent denial splits each such matrix $M$ into two verdict
matrices. Ordering each speaker’s inputs by absence then presence
of N puts the only nonzero block of the no-denial matrix, $M$, at
top left. In the denial matrix $M$ occupies the other three blocks,
with zero at top left. Swapping the block columns of the denial
matrix and adding its top block row to the bottom gives two diagonal
copies of $M$. Together the two verdict matrices thus contribute
three times the original rank.

The protocol attains both lower bounds on leaves, $2m-1$ and
$3(2m-1)$. These exceed $m$ and $4m$ respectively for $m \ge 2$.
Since a tree of depth $d$ has at most $2^d$ leaves, saving even one
more bit in the worst case would leave too few transcripts in either
case. Inputs without W already force these bounds.

The saving depends on asking for the verdict alone. Just as A need
never learn whether B also grants C, the verdict for `431` cannot
tell us whether the editor granted the Word’s birth directly.
The verdict does depend on which denial we record. Counting
Cyril’s closing clause as N would equate bearing the Word with
giving divinity its beginning. Added to the three affirmations,
N would yield BOTH. The catalog assigns the denial to origin,
leaving the inferred title SUPPORTED in `431`.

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

Proving that A cannot establish the title puts no denial on A’s
page. In [Conversation.agda](../../agda/Conversation.agda#L84-L145),
`pooled` builds the proof from both speakers’ contributions, while
`neither` rules out a proof by either alone. A lacks the premise
about divinity and B the one about birth. Formally, `neither` maps
a purported proof to the empty type, which has no inhabitants.
This constructive negation concerns derivability. A’s denial on
line 12 is a further commitment.

We can follow the distinction through the certificates for the
original exchange. [Answer 93](../../agda/Sessions.agda#L1437-L1439)
checks the pooled support before A objects. Once A has objected,
[answers 95–96](../../agda/Sessions.agda#L1466-L1479) cover the conflict
over the title and the open question of origin. The effect of discharge
is visible in [answers 89 and 97](../../agda/Sessions.agda#L1336-L1342),
which reuse the same absence proofs because `pop` restores the earlier
grants.

The interpreter works forward from the grants and the certificate
generator works backward from the question, using the same grants
and rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The scope variation and controls are Python replays.

What would we lose by saying that A and B agree to call Mary
*Theotokos*? We would credit each with the very step for which
they need each other. Only together can they say that Mary bore the
Word in his humanity. Given the Word’s divinity, that step warrants
the title without making Mary the source of divinity. Whether the
title bears this reading in Cyril’s letter remains a question for
the text.
