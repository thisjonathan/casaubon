# Case 10 · Who can prove the title?

How can Cyril call Mary *Theotokos* when he expressly denies that
the Word’s divinity took its beginning from her? On the reading
examined in [case 10](../../sources/10-premises/README.md), the title
turns on whom Mary bore. The argument begins with the child’s human
birth. Identifying the child with the Word allows us to attribute
that birth to the very person the letter calls divine.

The exercise divides this argument from [the Ephesus study](04-ephesus.md)
between two hypothetical speakers. A affirms that Mary bore the child
in his humanity, while B affirms the Word’s divinity. When B provisionally
identifies the child with the Word, the speakers can prove the title
together even though neither can prove it alone. At that moment they
have no conclusion in common.

The [document list](../../sources/10-premises/case.json) is empty
so that neither speaker can draw on the rest of the letter to supply
a missing premise. The division of the argument records no exchange
between Cyril and Nestorius.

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

If calling Mary *Theotokos* meant that she gave divinity its beginning,
Cyril’s explanation would count against the title. What, then, falls
under the denial? The phrase τὴν ἀρχὴν τοῦ εἶναι puts a beginning
at issue. On the local gloss, Cyril denies that the Word’s divinity
began with Mary. The catalog accordingly links just one grant to the
clause, `!originates(mary,divine)`. In `431` the affirmative question
`originates(mary,divine)` is therefore `OPPOSED`.

On the [editorial reading](../../sources/README.md#where-the-interpretation-enters),
the title identifies whom Mary bore. Although the letter discusses
the title, the editor deliberately omits it from the grants to see
whether it follows. The answer to `theotokos(mary)` in `431` is
`SUPPORTED` by inference. All three positive premises of that inference
come from the wider mapping
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The quoted denial supplies none of them.

## Where the speakers need each other

A’s sole commitment, `born(child,mary,human)`, affirms that Mary
bore the child in his humanity. The three places in [`born(Person,Person,Nature)`](../../casaubon/corpus.py#L37-L42)
name the child, the mother and the respect in which the birth is
affirmed. Nothing in A’s account identifies the child with the Word
or establishes the Word’s divinity. B supplies both claims, granting
`god(word)` outright and `sameperson(child,word)` for the duration
of a supposition. Even then B has said nothing about a birth.

The first of the [two rules](../../casaubon/corpus.py#L68-L77) already
requires both speakers. By `birth`, B’s identification allows us to
name the Word as the subject of the birth A affirms. In the resulting
claim, `born(word,mary,human)`, only the subject’s name has changed.
The birth remains human. The rule `title` can now combine this joint
conclusion with B’s `god(word)` to yield `theotokos(mary)`.

We can see why comparison misses both steps by considering all
that follows from each speaker’s commitments. For a set of grants G,
the [signed closure](../../casaubon/dialogue.py#L111-L140), written C(G),
contains the grants themselves and everything that follows from them,
keeping affirmations and denials distinct. With A and B standing for
the speakers’ respective grants just before A objects to the title,
the intersection C(A) ∩ C(B) is empty. Even C(A) ∪ C(B), the list of
everything either can establish alone, contains only the three
premises.

A [pooled question](../dialogues/README.md#commands) brings the grants
together **before** applying the rules. The first inference can now supply
the missing premise for the second, so the five claims in C(A ∪ B) include
both the Word’s human birth and Mary’s title. The pool lasts for one
turn. Neither speaker acquires the other’s commitments.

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

The original and each trial below start without documents, commitments
or lexical readings. On a `+` or `-` move the speaker learns the status
of the signed claim **before** making the commitment. All four such
reports in the original are `OPEN`. The table gives the answers to the
questions asked after the commitments take effect.

| Lines | Change | Answers in query order |
| --- | --- | --- |
| 2–6 | A grants the child’s birth and B grants divinity | B and the pool both get `OPEN` for the title |
| 7–11 | Inside `push`, B adds identity | B `OPEN`, A `OPEN`, pool `SUPPORTED` |
| 12–14 | A adds `!theotokos(mary)` | Pool gets `BOTH` for the title and `OPEN` for `originates(mary,divine)` |
| 15–16 | `pop` removes identity and the denial | Pool gets `OPEN` for the title |

On line 12 A denies the very title the pool has just proved. The
question was still open for A alone, and the objection withdraws
none of the premises on which the joint proof rests. The pool can
therefore prove both signs of the title (`BOTH`).

A denies the title, whereas Cyril denies that Mary gave divinity
its beginning. Since the exercise never imported Cyril’s denial,
the pool can prove neither sign of the claim about origin (`OPEN`).
Here `OPEN` marks the limits of the selected fragment and rules,
leaving the wider historical question undecided.

### What does discharge remove?

If `pop` merely withdrew A’s objection, the proof of the title would
survive. Why, then, does the pool return to the answer of line 6?
B identified the child with the Word inside the same supposition
in which A later denied the title. Restoring the grants in force at
`push` thus removes a premise of the very first inference.

In the counterfactual from the
[case notes](../../sources/10-premises/README.md#why-this-matters-to-the-first-study),
line 8 moves just before `push`, so that only the denial expires.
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

Before discharge the pooled verdict is `BOTH` in each version.
Afterwards only the version that retains the identification gives
`SUPPORTED`. To isolate the argument while that premise still stands,
we can set aside the objection and keep lines 3, 4 and 8–11. The last
three moves put the same question to B, A and the pool.

```text
A + born(child,mary,human)     # OPEN
B + god(word)                  # OPEN
B + sameperson(child,word)     # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

For the pooled proof alone, lines 3, 4, 8 and 11 suffice. The grants
declare both speakers and there is no scope to restore. The two solo
questions earn their place when we begin to delete commitments.
They declare both speakers even if one or both have no grants left,
so the pooled question remains legal throughout.

The [test](../../tests/test_study_10.py) keeps all three questions
for each of the eight subsets of commitments. Neither speaker ever
proves the title alone, and the pool succeeds only with the full set.
In all seven proper subsets the pooled answer is `OPEN`. All three
premises are indispensable so long as we can only delete moves.
But what if A can already name the Word as the one born of Mary?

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

The table gives the complete signed sets. A reader who knew everything
the pool could prove would still have no way to tell the two pairs
apart. The intersection distinguishes them because it records what
each speaker can establish independently. In the first row the title
appears only when we combine the premises. In the second it already
belongs to both speakers’ conclusions.

Must speakers who agree on the title share some premise after all?
In the hypothetical trial in the
[conversation proof note](../laws/Conversation.md#two-routes-to-the-title),
A adopts `431` and so infers the title, while B grants it directly.
The title belongs to the intersection even though the speakers share
no grant. The pooled answer alone concealed whether the speakers
agreed. Their agreement in turn leaves open how each came by the
conclusion.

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

Crediting A as well as B creates exactly one shared conclusion,
`god(word)`. Transferring the grant to A instead leaves the intersection
empty, yet A can still prove the title alone. B lacks the birth in
every row. Only when both merely report the claim does the pooled
proof fail. This is the direct birth case of
[WordBirthObservations.reconstruct](../../agda/Pooling.agda#L272-L279).
Once the birth is available, either supplier of divinity suffices.
More generally, any redistribution preserving the union of grants
leaves its closure fixed. Recovering who could dispense with a partner
requires looking at the speakers separately.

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

A single witness can supply several premises. In the
[document search](../research/hidden-bridges.md) each of the 22
mappings stands or falls as a whole. At the other extreme, the
deletion test lets us withdraw each of the three premises separately.
How does the count of indispensable contributions bear on the number
of witnesses when we can accept part of an editor’s account?

In this hypothetical trial A and B retain their parts of the reduced
dialogue. Each letter after `#` marks a unit we can withdraw. B’s two
grants travel together, whereas the editor E can supply identity (I),
divinity (D) and the Word’s human birth (W) separately. I and D
deliberately duplicate B’s grants so that we can ask whether the proof
needs a particular premise or needs B to supply it.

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

The full pool gives SUPPORTED. A successful set is minimal only if
**every proper subset** fails. Each subset starts afresh, with the
declarations keeping the question legal even when all six commitments
are deleted. What changes between the rows is whether we can withdraw
I, D and W separately or must take all three grants from E together.

| Units | Subsets | SUPPORTED | All minimal coalitions |
| --- | ---: | ---: | --- |
| ABIDW | 32 | 17 | AB, BW, DW, AID |
| ABE | 8 | 5 | E, AB |

AB appears in both rows because without editorial help the two
original witnesses need each other. BW and DW show why the rows differ.
Both use the editor’s direct grant of the birth. In BW the grant of
divinity comes from B, whereas in DW the editor supplies that premise
too. Counting DW as two witnesses would turn one editor into two
people. When we count by witness, E alone suffices.

Why count AID as minimal when DW is shorter? In AID the editor
needs A’s account of the child’s birth, and A in turn needs both I
and D from the editor. No member can be spared. Withholding W thus
leaves E unable to prove the title alone, while AB still proves it.
Since no subset supplies a denial, every pool that falls short of
support gives OPEN in this fragment.

Treating AB as a single party allows us to compare what the two
witnesses can establish together with what E can establish alone.
Here C stands for the child’s human birth and T for the title.
Each side first pools its own grants. Common consequences include
common grants, while the last column records only signs absent from
**both** separate closures.

| Left and right | Common grants | Common consequences | Left alone | Right alone | Pooled only |
| --- | --- | --- | --- | --- | --- |
| A and B | ∅ | ∅ | C | I, D | W, T |
| AB and E | I, D | I, D, W, T | C | ∅ | ∅ |

W and T move together from the last column to the column of common
consequences. What A and B could establish only together, AB and E
can each establish independently. Their agreement extends even to
the Word’s human birth, though the grounds differ. AB infers W from
C and I, while E grants W directly.

Both routes figure in
[WordBirthObservations.reconstruct](../../agda/Pooling.agda).
For **two** voices restricted to these four positive premises,
the title is supported exactly when divinity accompanies either W
or the pair C and I. The theorem leaves the authorship of the grants
unspecified. For the three voices of our trial, the
[subset check](../../tests/test_foundations_coalitions.py) compares
each Python replay with that condition and checks the complete signed
closures across both rows of the coalition table without truncation.

**Does the displayed proof need B?** Although E alone suffices,
`A&B&E ? theotokos(mary)` in the full hypothetical trial pairs E’s
grant of the Word’s human birth with B’s `god(word)`. Asking
`E&B&A ? theotokos(mary)` next credits E with both premises. B made
the commitment earlier, but the [interpreter](../../casaubon/dialogue.py#L185-L193)
credits the first supplier of a repeated local grant in the order
of the question.

Both answers are `SUPPORTED` with the same complete signed closure
{C, I, D, W, T}. Reversing the question preserves the grants for
every subset above, and since the rules consult only those signs,
the minimal coalitions stay fixed. The order explains why B receives
credit in one proof. It tells us nothing further about whom Cyril
says Mary bore.

```sh
python3.12 -B -m unittest tests.test_foundations_coalitions
```

## How much does a reply save?

If all A and B want to know is whether the pool proves the title,
they can leave the attribution of the premises unsettled. They cannot
simply exchange their private verdicts. In the original dialogue B’s
identification changes the pooled answer while the title remains open
for each speaker alone. How much of what each privately grants must
the other learn?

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
The choices may be empty or overlap. Although both speakers know the
rules and vocabulary, neither starts with the other’s grants or solo
answer.

To compare the two forms of exchange we count the total bits sent
in the worst case, requiring deterministic, error-free communication.
Simultaneous messages have fixed widths and cross unseen. In an
interactive binary tree the bits already exchanged determine who
speaks next or whether to stop. Timing and silence convey nothing.

**Interaction saves two bits.** Without N, 6 simultaneous bits fall to
4 interactive bits with 15 leaves. With N, 8 simultaneous bits fall to
6 interactive bits with 45 leaves. A leaf is a completed transcript.
Both minima hold whether or not W can be granted directly.

With the grants of the reduced dialogue, A sends `100` in CID order.
B can now answer in a single bit whether both missing positions
are filled. With ID the reply is `1` (SUPPORTED), whereas with D
alone it is `0` (OPEN). A need never learn whether B also grants
the child’s human birth, since ID and CID give A the same answer.

Granting W directly costs nothing extra. With every possible partner
W settles the birth step as fully as CI, so for the sole purpose of
reporting this verdict W fills both the C and I positions. That
convention licenses no inference from W back to C or I.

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

To rule out a shorter exchange with **any number of turns**, we need
a lower bound on the number of leaves. The input pairs still possible
after a given transcript form a rectangle in the matrix of input pairs.
We start with the whole matrix, and each bit restricts only the
sender’s side. At a leaf,
A sees the same private input and transcript everywhere along a given
row of the rectangle, so A’s answer is constant there. B’s answer is
likewise constant down each column. Since both must be right, the
entire rectangle has one verdict.

For each verdict, the zero-one matrix marking where it occurs is
therefore a sum of indicators of disjoint leaf rectangles. Each
nonempty rectangle contributes at most one to the rank of the sum,
for its indicator is a column times a row and thus has rank one.
Over the field of two elements the **sum of the verdict ranks**
consequently bounds the number of leaves from below.

For the positive question, index rows by the set X missing at A and
columns by the set Y present at B, using the same order of increasing
size. Success means $X \subseteq Y$, so the success matrix is upper
triangular with diagonal ones and has rank $m$. When X is empty,
failure is impossible. The resulting zero row gives the failure
matrix rank at most $m-1$. Yet subtracting that matrix from the
all-ones matrix of rank one recovers the full-rank success matrix,
so failure must have rank at least $m-1$.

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
never learn whether B also grants C, a reader who knows only the
verdict cannot tell whether the mapping of Cyril’s letter grants the
Word’s human birth directly. To count Cyril’s closing denial as N
we would have to identify bearing the Word with giving divinity its
beginning.
Adding N to the three affirmations would yield BOTH. The catalog
links the denial to origin, leaving the inferred title SUPPORTED
in `431`. The communication argument changes no mapping.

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

A’s inability to prove the title alone gives A no grounds to deny it.
In [Conversation.agda](../../agda/Conversation.agda#L84-L145), `pooled`
builds the proof from the two speakers’ contributions, while `neither`
maps a purported proof by either speaker alone to the empty type.
This constructive negation of derivability leaves A’s own commitments
untouched. The signed denial on line 12 is a further commitment.

We can follow the distinction through the certificates for the
original exchange. [Answer 93](../../agda/Sessions.agda#L1437-L1439)
checks the pooled support before A objects. Once A has objected,
[answers 95–96](../../agda/Sessions.agda#L1466-L1479) cover the conflict
over the title and the open question of origin. The effect of discharge
is visible in [answers 89 and 97](../../agda/Sessions.agda#L1336-L1342),
which reuse the same absence proofs because `pop` restores the earlier
grants.

Forward closure and backward certificates use the same grants and
rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The scope variation and controls are Python replays.

On the reading with which we began, the first thing A and B can say
together that neither can say alone is that Mary bore the Word in
his humanity. With B’s affirmation of the Word’s divinity, that
joint conclusion warrants the title. Mary can be
called *Theotokos* on account of whom she bore without giving
divinity its beginning. To count the title among the conclusions
A and B already shared would erase the step at which each first
needed the other. Whether the title should be read this way in
Cyril’s letter remains a question for the text.
