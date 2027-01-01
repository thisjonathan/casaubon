# Case 10 · Who can prove the title?

Cyril of Alexandria calls Mary *Theotokos*, Mother of God, yet
denies that the divinity of the Word, God’s Son, began with her.
If the title tells us **whom Mary bore**, the claims can stand
together. What entitles us to say that the child Mary bore in
his humanity was the Word himself?

The [Ephesus study](04-ephesus.md) follows the argument through
Cyril’s letter. In [case 10](../../sources/10-premises/README.md)
we divide the work between two invented readers. Together they
can prove the title at a point when they have no conclusion in
common. To see how much each needs the other, we have to look
one step earlier, at what each can say about the birth.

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

In the catalog gloss, “that is, his divinity” tells us what
Cyril means here by “the nature of the Word”. The opening
“Not as though” rules out the suggestion that this divinity
took its beginning (τὴν ἀρχὴν τοῦ εἶναι) from Mary. If *Theotokos*
meant that Mary gave divinity its beginning, Cyril’s own
explanation would count against the title.

The catalog assigns this excerpt a single premise, or *grant*,
`!originates(mary,divine)`. The exclamation mark signals denial.
That is why the affirmative question `originates(mary,divine)`
gets the answer `OPPOSED` in the selection labelled `431`.

On the [editorial reading](../../sources/README.md#where-the-interpretation-enters),
the title identifies the person Mary bore. Naming the Word as
the one whose divinity is in question still leaves us to establish
that he was Mary’s child. Although the letter discusses the title,
the editor leaves it out of the grants to see whether it follows.
The answer to `theotokos(mary)` in `431` is `SUPPORTED` by inference.
All three premises of the proof come from the wider mapping
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The quoted denial supplies none of them.

## Where the speakers need each other

Suppose we give A the account of the birth and leave it to B to
say who the Word is. Their [document list](../../sources/10-premises/case.json)
is empty, so neither can borrow a missing premise from the letter.
The dialogue records no exchange between Cyril and Nestorius.

A grants that Mary bore the child in his humanity,
`born(child,mary,human)`. The three places in
[`born(Person,Person,Nature)`](../../casaubon/corpus.py#L37-L42)
tell us who was born, to whom and in what respect. B grants that
the Word is God, `god(word)`. We now know whom B calls God, but
what reason have we to put the Word’s name where A has written
`child`?

B supplies just that reason by granting, for the sake of argument,
that the child and the Word are the same person,
`sameperson(child,word)`. With this identification we can apply
the first of the [two rules](../../casaubon/corpus.py#L68-L77),
`birth`, to A’s account. Only the name in the first place changes.
In `born(word,mary,human)` the mother is still Mary and the birth
is still human. Now B’s earlier claim that the Word is God tells
us why we can call Mary Mother of God. The rule `title` combines
that claim with the Word’s human birth to give `theotokos(mary)`.

The speakers already need each other at the first step. A can
say that Mary bore the child but cannot identify him as the Word.
B can make the identification but has said nothing about a birth.
To whom, then, can we attribute the conclusion that Mary bore
the Word?

Imagine giving each speaker a page just before A objects to the
title. On it we write the speaker’s private commitments and
everything that follows from them, keeping affirmations and denials
distinct. For grants G this list is called the
[signed closure](../../casaubon/dialogue.py#L111-L140), written C(G).
Here A and B stand for the grants on the two pages.

If we want a conclusion we can attribute to **each speaker
independently**, we must find it on both pages. Their intersection
C(A) ∩ C(B) is empty. Even copying every entry from either page
onto a single sheet gives us just the three premises, the union
C(A) ∪ C(B).

A [pooled question](../dialogues/README.md#commands) lets us reason
from those premises together for one turn. We can now put B’s
identification to work on A’s account of the birth. The resulting
list C(A ∪ B) has five entries. The two new ones, the Word’s human
birth and Mary’s title, belong to the joint argument. Neither
speaker’s private page changes.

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

Why does A still get `OPEN` just before denying the title on
line 12, when the pair has just proved it? Asking the pooled
question left A’s own page unchanged. A’s objection in turn
withdraws none of the premises of the joint proof, so the pool
now has grounds both to affirm and to deny the title (`BOTH`).

It matters here that A objects to the title itself. Cyril denies
that Mary gave divinity its beginning. Neither speaker has supplied
that clause, so on the question of origin the pool has grounds for
neither answer (`OPEN`). The difference from `OPPOSED` in `431` marks
the limits of the selected evidence and rules, leaving the wider
historical question undecided.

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

Suppose we had only the page from the pool. Its three entries,
the Word’s human birth, his divinity and Mary’s title, make up the
complete signed closure in **either** trial. To decide whether we
can cite both speakers independently for the title, look at the
intersection in the middle column. Only in the shared trial does
the title appear on both private pages.

Even then, agreement on the title tells us little about its grounds.
In the [conversation proof note](../laws/Conversation.md#two-routes-to-the-title),
A adopts `431` and infers the title, while B grants it outright.
They share a conclusion without a single common grant. Even when
two speakers use the same words for a premise, we still have to
ask whether they mean the same thing by them.

## Who concedes that the Son is God?

At the close of [Oration 29, §13](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1451-L1459),
Gregory of Nazianzus writes *θεὸν μὲν εἶναι τὸν υἱὸν ὁμολογοῦσιν*
(“they admit that the Son is God”). If we stopped here, we might
credit his opponents with the very premise B supplies in the
argument about Mary. Gregory has just argued in his own voice
that what properly bears the name is God by nature.

The sentence continues, however, and the *μὲν* in the admission
has its answer in *ὁμώνυμον δὲ* (“but a namesake”). Both parts
belong to Gregory’s account of what his opponents concede under
pressure. As he tells it, they allow the Son to share only the
name with the Father.

The objection in [§14](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1461-L1468)
gives us a reason to consider a stronger reading. Gregory’s side
asks whether the Son is God only as a painted animal is an animal.
At *τί γὰρ κωλύει, φασί* (“for what prevents it, they say”) the
objectors answer with a question of their own. Can two things be
homonyms *καὶ κυρίως ἀμφότερα λέγεσθαι* (“and both be properly so called”)?
A land animal and a fish, they argue, can each quite properly be
called a dog.

If “properly” carries the force Gregory gives it in §13, the
objectors have conceded his premise. Yet their example allows
the name to fit both creatures for different reasons.
[Gregory’s reply](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1526-L1544)
turns on a further difficulty for the analogy. Neither creature
is less a dog, whereas the objectors, as he represents them,
give the Son second place in honour. We have the exchange as
Gregory stages it, without an independent account from his opponents.

To see what depends on the concession, return to the divided
trial. A still grants the Word’s human birth. That premise comes
entirely from our example, since neither voice in these chapters
is arguing for Mary’s title. In this hypothetical replay B takes
Gregory’s side and grants `god(word)`, with `word` naming the Son
and `god` understood in Gregory’s stronger sense. A stands for the
objectors. With `~` we let A mention the stronger claim without
granting or denying it. This leaves the objectors’ positive account
of naming unrepresented.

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

To decide whether A needs B, compare the first two rows. In both,
B supplies the divinity premise and the pool proves Mary’s title.
If A merely reports the claim, the proof depends on B. If we read
the objectors’ “properly” as assent to Gregory’s criterion, A can
finish the proof alone. Even on that reading, the only conclusion
common to both speakers is `god(word)`. B still lacks the birth.

The third row shows how little A’s success tells us about agreement.
When B merely reports the claim, A’s proof survives although the
speakers have no conclusion in common. Only in the last row, where
neither grants divinity, does the pooled proof fail.

This is the direct birth case of
[WordBirthObservations.reconstruct](../../agda/Pooling.agda#L272-L279).
Given the Word’s human birth, a grant of divinity from either speaker
suffices. Any redistribution preserving the union of grants leaves
its closure fixed. The pooled verdict therefore cannot tell us how
far the objectors’ concession extends.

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

Once A grants both the Word’s human birth and his divinity in
the hypothetical trial, we can dispense with B altogether. In
the original dialogue, withdrawing B’s testimony would cost us
two premises at once, the Word’s divinity and the identification
of the child. Should those premises count as one contribution or two?

The deletion test let us withdraw them separately. At the other
extreme, the [document search](../research/hidden-bridges.md)
takes each of the 22 mappings as a whole. In that search we
accept or set aside all three premises from `431` together.

A reader who accepts only part of an editor’s account falls between
these extremes. Suppose A and B keep their parts of the reduced
dialogue and an editor E offers further evidence. Each letter
after `#` marks a unit we can withdraw. B’s grants travel together,
while E offers identity (I), divinity (D) and the Word’s human
birth (W) separately. I and D repeat B’s grants on purpose. If
the proof survives the loss of B, we can ask which of B’s premises
it still needs.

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

Without editorial help A and B still need each other, which is
why AB is minimal in both rows. To see why the rows differ, follow
the editor’s direct grant of the birth, W. In BW it is B who supplies
divinity, whereas in DW the editor supplies that premise too.
Counting DW as two witnesses would turn one editor into two people.
When we count by witness, E alone suffices.

Withhold W and E can no longer prove the title alone, though AB
still proves it. The editor now needs A’s account of the birth,
and A needs both I and D from the editor. That makes AID minimal
even though DW is shorter. No contribution to AID can be spared.
Since no subset supplies a denial, every unsuccessful pool gives
`OPEN` in this fragment.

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

We could tell whether B was needed because we could see every
speaker’s page. Suppose A and B in the original dialogue can
see only their own pages and want to find out whether together
they can prove the title. Exchanging their private answers would
tell them too little. Both answers remain `OPEN` when B identifies
the child with the Word, yet that is the very moment the joint
proof becomes possible.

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

When B can wait to hear from A, we can shorten the exchange.
A sends the whole report first. B then answers the following
questions in order, omitting each bit that A’s report has
already settled.

1. Does B cover every gap? If A covers all the positions, there
   is no gap to fill.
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

In counting the bits we allowed A to deny the title independently
of anything either speaker could prove about the birth. The
original exchange shows why the denial needs a place of its own.
In [Conversation.agda](../../agda/Conversation.agda#L84-L145),
`pooled` builds the proof from both speakers’ contributions, while
`neither` rules out a proof by either alone. A lacks the premise
about divinity and B the one about birth. Formally, `neither` maps
a purported proof to the empty type, which has no inhabitants.
This constructive negation concerns derivability. Proving that A
cannot establish the title puts no denial on A’s page. A adds
that commitment on line 12.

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

If we said that A and B agreed to call Mary *Theotokos*, we would
credit each with the very step for which they need each other.
Only together can they say that Mary bore the Word in his humanity.
Given the Word’s divinity, that step warrants the title without
making Mary the source of divinity. Whether the title bears this
reading in Cyril’s letter remains a question for the text.

The editor finds all three premises in Cyril’s letter. We could
divide them between A and B because we chose what to give each
reader. If we keep each document’s selected evidence together,
the question becomes whether the witnesses themselves divide
the work. Could we establish Mary’s title by reading several
documents together when none of them could establish it alone?
