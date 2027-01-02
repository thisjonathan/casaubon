# Case 10 · Who can prove the title?

Two imaginary readers, A and B, put their premises together and prove
that Mary is *Theotokos*, Mother of God. In the very next turn
A denies the title. Has A contradicted B?

The [Ephesus study](04-ephesus.md) follows Cyril of Alexandria’s
defence of the title in his second letter to Nestorius. Cyril
himself denies that the divinity of the Word, God’s Son, began
with Mary. In [case 10](../../sources/10-premises/README.md) we
divide the argument for the title between A and B. Once we
distinguish Cyril’s denial from A’s, we can ask how far B gets
without A’s help and what the joint proof tells us about who
supplied the premises.

## What does Cyril deny?

When Cyril of Alexandria calls Mary *Theotokos*, Mother of God,
does he mean that the divinity of the Word, God’s Son, began
with her?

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
took its beginning (τὴν ἀρχὴν τοῦ εἶναι) from Mary. If the title
made Mary the source of divinity, Cyril’s explanation would
count against it.

The catalog assigns this excerpt a single premise, or *grant*,
`!originates(mary,divine)`. The exclamation mark signals denial.
That is why the affirmative question `originates(mary,divine)`
gets the answer `OPPOSED` in `431`, the editor’s selection for Ephesus.

On the [editorial reading](../../sources/README.md#where-the-interpretation-enters),
the title tells us **whom Mary bore**. The clause names the Word
without identifying him as Mary’s child. Although Cyril discusses
the title, the editor leaves it out of the grants to see whether
it follows. The answer to `theotokos(mary)` in `431` is `SUPPORTED`.
All three premises of the proof come from the wider mapping
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).

## Where the speakers need each other

Could either of two imaginary readers, A and B, prove on their
own that Mary is Mother of God? We divide the three premises of
the editor’s argument between them. Their [document list](../../sources/10-premises/case.json)
is empty, so neither can appeal to Cyril’s second letter to
Nestorius to fill a gap. The dialogue records no exchange
between Cyril and Nestorius.

A grants that Mary bore the child in his humanity,
`born(child,mary,human)`. The three places in
[`born(Person,Person,Nature)`](../../casaubon/corpus.py#L37-L42)
tell us who was born, to whom, and in what respect. B grants that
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

Imagine giving each speaker a page just before A objects to the
title. On it we write the speaker’s private commitments and everything
that follows from them, keeping affirmations and denials distinct.
For grants G this list is called the
[signed closure](../../casaubon/dialogue.py#L111-L140), written C(G).
Here A and B stand for the grants on the two pages.

The argument already needs both speakers at the birth step.
A cannot identify the child as the Word, and B has said nothing
about a birth. Neither page gets beyond its initial grants.
The intersection C(A) ∩ C(B), the conclusions we can attribute
to **each speaker independently**, is empty. Copying every entry
from the two pages onto one sheet gives us just the three premises,
the union C(A) ∪ C(B).

A [pooled question](../dialogues/README.md#commands) lets us reason
from those premises together for one turn. We can now put B’s
identification to work on A’s account of the birth. The resulting
list C(A ∪ B) has five entries. The two new ones, the Word’s human
birth and Mary’s title, belong to the joint argument. Neither
speaker’s private page changes.

## Replay the original

The [complete transcript](../../sources/10-premises/dialogue.txt#L1-L16)
shows how long A and B can prove Mary’s title together. From the
repository root these commands locate Cyril’s clause, check the
questions of origin and title in `431`, and replay case 10.

```sh
python3.12 -B -m casaubon catalog --document 431 'ἀρχὴν'
python3.12 -B -m casaubon source 431 'originates(mary,divine)'
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon run 10
```

The original and the trials below begin with no documents, commitments,
or choices about how to read ambiguous words. A `+` affirms a claim
and a `-` denies it. Before adding either commitment, Casaubon
reports whether the speaker already has grounds for the claim or
its opposite. All four reports are `OPEN` in the original. Neither
answer follows from that speaker’s premises under the rules in use.

The table follows the questions (`?`), with `A&B` asking what the
pair can establish together. Between `push` and `pop` the speakers
can try out premises temporarily.

| Lines | Change | Answers in query order |
| --- | --- | --- |
| 2–6 | A grants the child’s birth and B grants divinity | B and the pool both get `OPEN` for the title |
| 7–11 | Inside `push`, B adds identity | B `OPEN`, A `OPEN`, pool `SUPPORTED` |
| 12–14 | A adds `!theotokos(mary)` | Pool gets `BOTH` for the title and `OPEN` for `originates(mary,divine)` |
| 15–16 | `pop` removes identity and the denial | Pool gets `OPEN` for the title |

Just before A’s denial on line 12, both private answers are
still `OPEN`. A can deny the title without contradicting either
speaker’s private commitments. Since A withdraws nothing from
the joint proof, the pool now has grounds both to affirm and
to deny the title (`BOTH`).

It matters here that A objects to the title itself. Cyril denies
that Mary gave divinity its beginning. Neither speaker has supplied
that clause, so on the question of origin the pool has grounds for
neither answer (`OPEN`). The difference from `OPPOSED` in `431` marks
the limits of the selected evidence and rules, leaving the wider
historical question undecided.

### What does discharge remove?

In the original dialogue B identifies Mary’s child with the Word
and A denies Mary’s title, Mother of God. Both moves fall within
a temporary supposition. At `pop` the speakers recover the commitments
they had at `push`. Without the identification they can no longer
infer that Mary bore the Word. The pooled answer on the title
returns to `OPEN`, as on line 6.

If only A’s objection expired, the proof should survive. The
[case notes](../../sources/10-premises/README.md#why-this-matters-to-the-first-study)
suggest moving B’s identification on line 8 just before `push`
to see whether it does.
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

Once A’s objection expires, the pooled answer changes from `BOTH`
to `SUPPORTED`. B’s identification now survives, so the proof does too.

## Reduce the proof by deletion

Can we drop a premise and still prove that Mary is Mother of God?
In lines 3, 4, and 8–11 of the original dialogue, A grants that
Mary bore the child in his humanity. B affirms the Word’s divinity
and identifies the child with the Word.

We begin with all three grants (`+`). The verdict beside each
grant describes the speaker’s position **before** making it.
Here `OPEN` means that the rules gave the speaker grounds neither
to affirm nor to deny the claim. We then ask (`?`) whether each
speaker alone and the two together (`A&B`) can prove the title.

```text
A + born(child,mary,human)     # OPEN
B + god(word)                  # OPEN
B + sameperson(child,word)     # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

Lines 3, 4, 8, and 11 suffice for the pooled proof. The three
grants declare both speakers, as the pooled question requires,
and there is no temporary supposition to discharge. We keep
the two solo questions because they too declare the speakers.
That way the pooled question remains legal even if we delete
every grant.

The [test](../../tests/test_study_10.py) asks all three questions for
each of the eight subsets of commitments. Neither speaker ever proves
the title alone. Without the birth or the identification the pool
cannot say that Mary bore the Word. Without divinity it cannot pass
from that birth to the title. Hence all seven proper subsets give
`OPEN` for the pool. All three premises are indispensable **if we can
only delete moves**.

## Two controls with the same pooled grants

If two readers can prove together that Mary is Mother of God,
can we cite each of them for the title? In two hypothetical
dialogues we give A and B the same two premises between them
and vary who grants them.

**Divided premises.** In the reduced dialogue A needed B to
identify Mary’s child with the Word. Here A grants directly
that Mary bore the Word in his humanity. We can drop the
identification, though A still needs B’s premise that the Word
is God.

In both dialogues, `OPEN` beside a grant (`+`) means that the
speaker could establish neither the claim nor its denial before
making that grant. The questions (`?`) ask whether the title now
follows for B and A separately and for both together (`A&B`).

```text
A + born(word,mary,human)      # OPEN
B + god(word)                  # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

**Shared premises.** We give each speaker both premises. Now
each can make the whole argument independently.

```text
A + born(word,mary,human)      # OPEN
B + god(word)                  # OPEN
A + god(word)                  # OPEN
B + born(word,mary,human)      # OPEN
B ? theotokos(mary)            # SUPPORTED
A ? theotokos(mary)            # SUPPORTED
A&B ? theotokos(mary)          # SUPPORTED
```

The intersection lists what each speaker can establish independently.
The pooled closure lists everything that follows when we reason
from their premises together.

| Hypothetical control | Intersection | Pooled closure |
| --- | --- | --- |
| Split | Empty | Both inputs and `theotokos(mary)` |
| Shared | Both inputs and `theotokos(mary)` | Both inputs and `theotokos(mary)` |

Only in the second trial can we cite both speakers independently
for the title. The pooled conclusions give us no way to tell the
trials apart.

Even speakers who agree on the title may share no premises.
In [Two routes to the title](../laws/Conversation.md#two-routes-to-the-title),
A adopts the Ephesus selection `431` and infers the title, while B
grants it outright. But how do we tell whether two speakers grant
the same premise when both use the same words?

## Who concedes that the Son is God?

Gregory of Nazianzus argues that whoever properly bears the
name *God* is God by nature. At the close of [Oration 29, §13](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1451-L1459),
he writes of his opponents *θεὸν μὲν εἶναι τὸν υἱὸν ὁμολογοῦσιν*
(“they admit that the Son is God”). If we stopped here, we might
credit them with the very premise B supplies in the argument
for calling Mary Mother of God.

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

Could the objectors themselves supply B’s premise about divinity?
We return to the trial in which A grants that Mary bore the
Word in his humanity. That premise comes entirely from our
example, since neither voice in these chapters is arguing for
Mary’s title.

In this hypothetical replay B takes Gregory’s side and grants
`god(word)`, with `word` naming the Son and `god` understood in
Gregory’s stronger sense. A stands for the objectors. We first
let A mention the stronger claim (`~`) without granting or denying
it. This leaves the objectors’ positive account of naming
unrepresented.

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

Each row starts a fresh session in which A grants the Word’s
human birth. In the first two rows B grants divinity while we
try the two readings of the objectors’ reply. Does A merely
report the claim (`~`) or grant it (`+`)? The last two rows are
controls in which B merely reports the claim.

| A | B | A on divinity | B on divinity | A on the title | Pool on the title |
| --- | --- | --- | --- | --- | --- |
| `~` | `+` | OPEN | SUPPORTED | OPEN | SUPPORTED |
| `+` | `+` | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| `+` | `~` | SUPPORTED | OPEN | SUPPORTED | SUPPORTED |
| `~` | `~` | OPEN | OPEN | OPEN | OPEN |

What turns on the meaning of “properly”? In the first row A
needs B’s grant to prove the title. If the objectors
accept Gregory’s criterion, A can finish the proof alone. Even
then, the only conclusion common to both speakers is `god(word)`.
B still lacks the birth.

Between the second and third rows B goes from granting divinity
to reporting it. The speakers lose their one common premise.
The pool loses nothing, since A still grants divinity. Any
redistribution that preserves the union of grants leaves its
closure unchanged.

The direct birth case of
[WordBirthObservations.reconstruct](../../agda/Pooling.agda#L272-L279)
shows why the pooled answer changes only in the last row.
Given the Word’s human birth, a grant of divinity from either
speaker suffices. As long as B grants it, the pooled verdict
cannot tell us how far the objectors’ concession extends.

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

In the third row of the trial above, A grants the Word’s divinity
while B merely reports it. What if we set B’s whole testimony
aside? The question is harder in the reduced dialogue about
Mary’s title, where our two invented readers share no premises.
A grants only that Mary bore the child in his humanity. B identifies
the child with the Word and grants the Word’s divinity.

The deletion test let us withdraw either of B’s premises
separately. Setting B aside as a witness costs us both at once.
The [search for arguments across documents](../research/hidden-bridges.md)
faces the same choice. It keeps each of the 22 mappings intact,
so all three premises from `431` stand or fall together.

Suppose an editor E repeats B’s grants of identity (I) and
divinity (D). A and E can now make the original argument without
B. We have replaced a witness while keeping every premise.
If E also grants the Word’s human birth (W) directly, can we
dispense even with the identification?

In the dialogue below each letter after `#` marks a unit we can
withdraw. B’s two grants carry the same letter because we always
take them together. We single out W from the local mapping of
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

The full pool gives `SUPPORTED`. Which smaller coalitions suffice?
In the first row we can accept I, D, and W separately. For example,
BW combines B’s two premises with E’s direct account of the Word’s
birth. In the second row we must accept or set aside E’s whole
account.

We call a successful selection minimal if **every proper subset**
fails. Each selection starts afresh, with the declarations keeping
the question legal even when all six commitments are deleted.

| Units | Subsets | SUPPORTED | All minimal coalitions |
| --- | ---: | ---: | --- |
| ABIDW | 32 | 17 | AB, BW, DW, AID |
| ABE | 8 | 5 | E, AB |

In DW the editor supplies both premises for the title. We can
omit the identification because W gives us directly what we
would otherwise have to infer from A’s account of the birth
and I. In BW we need only B’s premise about divinity. The
identification comes with it but does no work in the proof.
Counting DW as two witnesses would turn one editor into two
people. When we count by witness, E alone suffices.

Without W we need A’s account of the birth together with
identity and divinity. B supplies both, so AB is minimal
in either row. If we set B aside too, we need I
and D from the editor. That makes AID minimal even though DW
is shorter. No contribution to AID can be spared.
Since no subset supplies a denial, every unsuccessful pool gives
`OPEN` in this fragment.

AB and E each suffice for the title. How much of their argument
do they share? We first compare A’s private page with B’s. Then
we give A and B a single page for everything they can establish
together and compare that page with E’s.
Here C stands for the child’s human birth and T for the title.
Common consequences include common grants. The last column shows
what follows when we pool the two sides but is absent from **both**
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
In the [interpreter](../../casaubon/dialogue.py#L185-L193), the
function `_context` takes the speakers in the order of the question.
It credits the first supplier of a repeated local grant in that order,
even though B made the commitment earlier.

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

To decide whether the proof of Mary’s title needed B, we could
inspect every speaker’s premises. Suppose instead that A and B
can each see only their own page. How much must they tell each
other to find out whether together they can prove the title?

Exchanging their private answers would tell them too little.
In the original dialogue both answers remain `OPEN` when B
identifies the child with the Word, yet that is the very moment
the joint proof becomes possible.

For messages sent **before hearing the other**, the
[contextual equivalence theorem](../research/theory.md#the-smallest-report-for-arbitrary-pooling)
gives a test. Two pages can have the same summary exactly when any
possible partner gets the same pooled answer with either page.
[Pool.lower](../../agda/Contextual.agda) proves necessity for separate
encoders. The [title calculation](../research/minimal-pool.md) is an
instance. The theorem alone gives no lower bound on the length of a
conversation in which B can tailor a reply to A’s message.

Each speaker privately chooses any subset of three premises.
Mary bore the child in his humanity (C), the child is the Word
(I), and the Word is God (D). We can also allow a direct grant
that Mary bore the Word in his humanity (W) and, independently,
a denial of the title (N, `!theotokos(mary)`).
The choices may be empty or overlap. Both speakers know the rules
and vocabulary, but neither knows the other’s grants or solo answer.

In the reduced dialogue, with N excluded, A has C and needs I
and D. A can say this in three bits, one yes or no for each
premise in CID order. The message is `100`, with 1 for yes.
Now B can answer in a single bit whether both gaps are filled.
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

Once A has reported which premises of the argument for Mary’s
title are missing, B can say in one bit whether B supplies them
all. Could the two speakers save another bit by taking more
turns and sending shorter messages?

Suppose more generally that each of two speakers can cover any
subset of $n \ge 1$ positions. The positive sign holds exactly
when their reports together cover every position. Without a denial
the simultaneous minimum is $2n$ bits and the interactive minimum
is $n+1$ bits. If each speaker can independently deny the claim (N),
the negative sign holds exactly when at least one does. This OR of
two denial bits adds **two bits to each minimum**.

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

To rule out a shorter exchange with **any number of turns**, we
will count how many different transcripts the speakers need.
Each transcript must give both speakers the right answer for
every pair of inputs that could have produced it.

Imagine a table of pooled verdicts with a row for each possible
page of A’s and a column for each of B’s. Given the transcript so
far, A’s next bit depends only on A’s page, so it can eliminate
only whole rows.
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
A tree of depth $d$ has at most $2^d$ leaves. Saving one bit would
leave depth $n$ without denial and $n+2$ with it, allowing only
$2^n=m$ and $2^{n+2}=4m$ leaves respectively.

For Mary’s title the three positions are the child’s human birth
(C), the child’s identity with the Word (I), and the Word’s
divinity (D). Each speaker can grant any subset of the three,
so the lower bounds apply with $n=3$ even when neither grants W.
Allowing a direct grant of the Word’s human birth (W) costs
nothing extra because we can report it by marking both C and I.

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
pair with `use none`, `A uses none`, and `B uses none`, adds the chosen
commitments, and asks `A&B ? theotokos(mary)`. It replays all 32 × 32
pairs once and restricts the resulting matrix for the smaller
vocabularies. It checks both message counts, every decoded answer,
and the rank and depth bounds. Dropping B’s last bit can hide either
support or denial.

```sh
python3.12 -B -m unittest tests.test_structure_protocol
```

## What the proofs cover

If A cannot prove that Mary is Mother of God, does that give us
grounds to say that A denies the title? In counting the bits we
allowed A to deny the title independently of anything either
speaker could prove about the birth. The original exchange shows
why the denial needs a place of its own.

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

Did A contradict B? We can attribute the denial on line 12 to A.
To credit B with the affirmation we would have to borrow A’s
account of the birth. The joint proof on line 11 gives us as
little warrant to claim agreement as the conflict on line 13
gives us to claim disagreement. Whether the title bears the
editor’s reading in Cyril’s letter remains a question for the text.
