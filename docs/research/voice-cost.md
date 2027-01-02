# How many speaker choices identify a clash?

[Investigations](README.md) · [Executable check](../../tests/test_inquiry_voice_cost.py)

Arius and the bishops at Nicaea both write οὐκ ἦν, “he was not.”
Arius says this of the Son before his begetting. The bishops quote
the claim to condemn it. Suppose two readers pool their notes and
we find both the claim and its denial. Did they take opposite sides,
or did one reader try out both premises?

If each premise belongs to just one reader, we can settle the
question by asking whether anyone granted both the claim and its
denial. A yes puts the clash in one reader’s notes. A no tells us
that one reader affirmed what the other denied.

Suppose the notes also say that Christ healed the human intellect.
Elsewhere in the notes we find a maxim of Gregory of Nazianzus.
On this account, whatever Christ did not assume, he did not heal.
We also find the objection that Christ took no human mind. If we
apply the maxim to the intellect, the two premises together give us
grounds to deny that the intellect was healed. Did either reader
have both grounds, or did we bring them together only by pooling
the notes?

Even if we settle each dispute separately, we may still want to know
whether the reader who tried the objection also granted Arius’s
claim. To reconstruct the two sets of notes we have to match the
readers across disputes. Of our five premises, two concern the Son’s
existence before his begetting and three concern the healing of the
intellect. Knowing whether either reader could deny healing unaided
already tells us whether the maxim and the objection went together.

If each premise has one owner, **three more questions about pairs
suffice to reconstruct the two sets of notes**, up to exchanging the
readers’ names. The cost of sharing depends on when we choose the
pairs. If the editor must choose in advance, allowing even one shared
premise raises the minimum to four. Unrestricted sharing takes nine.
If the editor first learns which premises the readers share, three
questions still suffice.

## Whose words are at issue?

I used the [local catalog](../../sources/catalog.json) for the Greek
and glosses and the case notes for context. The linked editions and
variant Arius column remain unconsulted.

* [Arius](https://www.fourthcentury.com/urkunde-1/), §4, opening clause,
  Urkunde 1, Theodoret column, GCS 44, pp. 25–26.
  *καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν*.
  Earlier in the letter Arius reports an opponent’s teaching. At the
  [letter’s close](../../sources/01-nicaea/README.md) we take him to
  speak for himself. We isolate the first alternative, begetting.
  On this reading Arius affirms the Son’s prior absence, **P**,
  `priorabsence(word)`. If he were still reporting an opponent, we
  would lose P.
* [325](https://www.fourthcentury.com/urkunde-24/), Closing anathemas, second reported proposition,
  Urkunde 24 after Dossetti. *πρὶν γεννηθῆναι οὐκ ἦν*.
  “Before he was begotten he was not.”
  The condemnation surrounding the excerpt gives **N**,
  `!priorabsence(word)`. Reading the quoted words as assent would
  erase this clash. The resemblance to Arius cannot establish borrowing.

On these readings the two texts give us both sides of the first
dispute. In the second, the denial of healing takes an argument.
How much of it comes from Gregory?

* [Gregory101](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
  Letter 101, Maxim following the objection about a mindless human,
  Early Church Texts, PG 37, cols. 177–189.
  *Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον*.
  “For what is unassumed is unhealed.” The objection suggests applying
  the maxim of Gregory of Nazianzus to the intellect. For it to be
  healed, Christ must have taken a human mind, **R**, `requires(intellect)`.
  The [whole-humanity reading](../studies/12-gregory.md#does-what-is-unassumed-range-over-each-faculty)
  could withhold R, removing the inference used below.

The [letter mapping](../../sources/12-gregory/case.json) also credits
Gregory with affirming that Christ took a human mind, `mind(word)`.
For the argument about healing we take only R from Gregory. Suppose
a reader grants R and adds that the intellect is healed, **H**,
`healed(intellect)`. The same reader now tries the objection that
Christ took no human mind, **M**, `!mind(word)`.

With R and M together, that reader can use the
[healing rule](../../casaubon/corpus.py#L66-L67) to infer the denial
of H, `!healed(intellect)`. The rule cannot run backwards from H and
R to establish that Christ took a human mind. The reader can keep H
even after deriving its denial because the dialogue records each sign
separately. Under the constructive reading in
[Healing.agda](../../agda/Healing.agda), a negation would turn a
proof of the affirmation into a contradiction.

## What does the record preserve?

In the neighbouring study of compression we know who granted each
premise and ask which names we can discard while preserving disagreement
after a speaker withdraws. Here both readers stay. We have lost the
names attached to their premises. What can we recover from the
conclusions we saved?

We call the readers A and B. We assign each of P, N, R, M, and H
independently to A, B, or both.
Sharing means both readers deliberately grant the same premise.
Within the stated limit on sharing, either reader may grant nothing
or take P and N together. These invented readers have no other grants,
books, or phrase readings.

A reader’s **closure** includes the premises and everything that
follows from them. Comparing the two closures tells us which conclusions
both readers reach independently. Since none of the five premises can
be inferred, any of the five that appears in both closures must be
shared. Pooling the notes gives us all five premises and hence both
clashes, however we distribute them.

With no sharing, each premise can go to either reader, giving 32
assignments. The only conclusion we can add to the five premises
is the denial of healing, and for both readers to reach it they
would have to share R and M. All 32 assignments thus give us the
same pooled conclusions and no common conclusion.

Suppose A alone grants Gregory’s requirement R and B alone tries the
objection M. Only the pool can then yield the denial of healing.
If we move R to B, the pool stays the same, but B can now deny healing
unaided.

The **base** record keeps the common and pooled conclusions without
proof labels. To distinguish the two cases we also record whether
*at least one* reader can deny healing unaided, leaving out which
reader. Neither reader can grant the denial directly, and the only
rule for it requires R and M. The extra answer thus tells us whether
anyone granted both R and M.

[The closure theorem](theory.md#one-theorem-about-all-selections)
lets us find the pooled conclusions of whole documents in the reference
edition simply by combining their individual conclusions. Here we
can separate R from M, so the pool can yield a denial of healing
that neither reader can derive alone.

We have also relaxed a condition that let us recover the two positions
on prior absence in [Attribution](attribution.md). There each reader
took at most one sign on that claim. Once we found both signs in the
pool, we knew the readers took opposite sides, up to exchanging names.
Here we still need to find out whether P and N went together and to
match the positions across disputes.

Unless we say otherwise, the editor chooses a fixed list of extra
questions before seeing the base. Each costs one yes/no answer.
We count questions about pairs separately from questions that
identify a reader by name.

* **Pairs.** Does anyone grant both P and N? Such answers let us
  group premises but cannot distinguish a global swap of A and B.
  We want the two sets up to that one swap.
* **Names.** Does A grant P? Here we want both sets with names.
  Once we know the grouping, one named answer on any private premise
  (one with a single owner) settles the names. An entirely shared
  record needs none.

## Why does sharing cost more?

If P belongs to just one reader, we can use it to place every other
private premise. We pair P with each of the other four premises in
turn. A yes puts a private premise with P, and a no puts it with
the other reader. But if both readers grant P, every answer is yes. Whoever
grants the other premise already has P.

What could those four answers hide? In **PN / PRMH** and **PNH / PRM**
the letters before the slash give A’s grants and those after it give
B’s. Only P is shared in each case. B has both Gregory’s requirement R
and the objection M, so B can deny healing in either case. The base
record and all four answers about P are therefore identical.

What changes hands is H, the affirmation of healing. In the first
case B can both affirm and deny healing. In the second A affirms it
and B denies it. Exchanging the names cannot turn a clash in one
reader’s notes into a disagreement between readers.

We can distinguish the cases by asking whether anyone grants M
and H together. Since B alone grants M, a yes places H with B in
the first case and a no places H with A in the second. The base
already tells us that R goes with M, so the answer about MH also
tells us whether H goes with R.

To see how far we can follow such a chain, we draw a point for each
premise and join each queried pair by a line. We include RM because
the base already answers that question. We can erase shared points
and their lines, since every answer touching them is yes. With the
original four questions about P, erasing P leaves just the line RM.
Asking about MH connects H to that line, but we still have no way
to place N relative to the other three.

**Criterion.** For any finite set of independently assigned premises
and two readers, suppose the base identifies the shared set and
otherwise reveals only specified pair answers. Recovery by pairs up
to exchanging names is possible exactly when the remaining points
form at most one connected group (a component). To recover the names
as well, we need a named answer in each component.

Between private points a yes means the same owner and a no means
opposite owners. With just two readers, once we choose an owner for
one point, each answer along a path determines the owner of the next
point. Answers from an actual assignment agree along every route,
so this choice settles the whole component. Even an isolated point
forms a component. A named answer anywhere in the component tells
us which of the two choices to make.

Without a named answer we can exchange A and B throughout that
component. Every pair within it keeps the same answer, and no
queried pair joins it to another private component. Each such choice
doubles the possibilities. If k components lack a named answer,
**each realizable record fits exactly 2ᵏ ordered assignments**.
With pairs alone, ignoring a global swap halves that count whenever
any private point remains, since exchanging names changes the owner
of that point. If every premise is shared, there is just one assignment.

How many pairs must the editor choose before learning which points
to erase? A fixed list must keep the private points connected whenever
at least two survive. With no sharing, joining five separate points
takes at least four lines because each line can reduce the number of
components by at most one. With RM already in the base, three paid
questions complete a tree. For example, PN, NR, and MH let us follow
the path from P through N, R, and M to H. If only R is shared, we
lose both NR and RM and can no longer tell how the owners of P and N
line up with those of M and H.

To survive any one deletion each point needs at least two neighbours,
or losing its only neighbour could isolate it. That takes at least
five lines, since each line supplies two of the ten required ends.
Adding HP to PN, NR, RM, and MH closes the path into a cycle. Erasing
any one point leaves a path through all four others. Since the base
supplies RM, we pay for four questions.

For two deletions each point needs at least three neighbours.
Otherwise we could erase all its neighbours and leave it isolated.
Counting both ends of each line gives at least fifteen ends, hence
at least eight lines. We can use all pairs except PN and RH. Since the
two missing pairs have no point in common, any remaining triple
lacks at most one of its three lines and is still connected. The
base supplies RM, so those eight lines cost seven questions. With
three deletions any pair could be left alone, forcing every line
and hence nine paid questions.

If the editor learns what is shared first, we can choose questions
that join the surviving components. We start with the line RM and
three isolated points. Erasing points cannot increase the number
of components here, since even erasing one end of RM leaves just
one point in its place. With at most four components to join, three
questions suffice, and the case with no sharing needs all three.

What if the editor can ask only whether A grants a particular
premise? The base still gives us RM. P, N, and H each stand apart
and need their own labels when private. When R and M are private,
naming one settles the other. If even one premise may be shared,
a fixed list must name both. Sharing R leaves M isolated, and
sharing M leaves R isolated.

## Exhaustive check

How many different lists of questions achieve each minimum? Each
row includes every assignment up to the stated limit on sharing.
“Base records” counts distinct observations before any paid answer.
“Up to swap” counts assignments that differ only by exchanging A and B
as one. The last two columns give minimum fixed list lengths and, in
parentheses, the number of optimal lists ignoring order.

| Shared at most | Assignments | Base records | Up to swap | Pairs | Named |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 32 | 2 | 16 | 3 (50) | 4 (2) |
| 1 | 112 | 10 | 56 | 4 (6) | 5 (1) |
| 2 | 192 | 23 | 96 | 7 (12) | 5 (1) |
| 3 | 232 | 34 | 116 | 9 (1) | 5 (1) |
| 4 | 242 | 39 | 121 | 9 (1) | 5 (1) |
| 5 | 243 | 40 | 122 | 9 (1) | 5 (1) |

Allowing three shared premises already forces the full list in each
column. The last two rows add only cases with at most one private
premise. The base identifies that premise when it exists, leaving
only the name of its owner to recover.

For all 3⁵ assignments the test checks that forward closure adds
only the denial of H, and adds it exactly when R and M occur together.
For each of 32 exact shared sets it compares the number of assignments
fitting each record with the component prediction for all 2⁹ pair
lists and 2⁵ named lists, including empty lists.

The check stops at those lists and assignments. If a reader could
grant the denial of H directly, we could no longer infer from that
reader’s denial that R and M went together. Allowing omitted premises
or restricting which signs may coexist could also break the argument.

## From the dialogues to the two clashes

How can we tell the two kinds of clash apart when we still have
the speakers’ names? The original dialogues for
[01](../../sources/01-nicaea/dialogue.txt) and
[12](../../sources/12-gregory/dialogue.txt) start without books,
grants, or readings.

In 01 Reader adopts Arius’s letter and Defender adopts the Nicene creed.
On P the letter alone gives SUPPORTED and the council alone gives
OPPOSED. We know the speakers disagree because each can establish
one side independently. Keeping only the two document choices and
the pooled question preserves BOTH.

```text
Reader uses Arius
Defender uses 325
Reader&Defender ? priorabsence(word)
```

In 12 the reader grants R and H, then tries the objection M between
`push` and `pop`. With R and M together the reader can deny the very
healing already affirmed (BOTH). Withdrawing M leaves H unopposed
(SUPPORTED). The shorter exchange preserves both answers. The original
also asks about healing on Gregory’s letter alone. Neither sign follows
from that fragment (OPEN).

```text
Reader + requires(intellect)
Reader + healed(intellect)
push
Reader - mind(word)
Reader ? healed(intellect)
pop
Reader ? healed(intellect)
```

Both replays matched these predictions. The same verdict, BOTH,
marks opposition between two readers in 01 and a clash within one
reader’s notes in 12. We can tell the difference because we know
who granted each premise.

Forward closure and backward certificates share inputs.
[Agda](../../agda/README.md#what-the-check-establishes) checks the
verdicts in the emitted contexts. The graph argument and the
redistribution of premises fall outside that certification.

Recovering who granted N still leaves us dependent on the words
outside the Nicene excerpt. Only the surrounding condemnation tells
us that the bishops reject the claim they quote.

```sh
python3.12 -B -m unittest tests.test_inquiry_voice_cost
```
