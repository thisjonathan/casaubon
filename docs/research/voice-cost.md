# How many speaker choices identify a clash?

[Investigations](README.md) · [Executable check](../../tests/test_inquiry_voice_cost.py)

Arius and the bishops at Nicaea both write οὐκ ἦν, “he was not.”
Arius says this of the Son before his begetting. The bishops quote
the claim to condemn it. Suppose two readers pool their notes and
we find both the claim and its denial. Did they take opposite sides,
or did one reader try out both premises?

For this dispute alone we could ask whether either reader granted
both the claim and its denial. But suppose the same notes also say
that the human intellect was healed. Elsewhere in the notes a reader
tries the objection that Christ took no human mind. How, then, could
he have healed the intellect? Even if we can sort out each dispute
separately, we still have to discover whether anyone tried that
objection alongside the claim from Arius.

Across the two disputes we have five premises. Knowing whether either
reader could deny healing unaided tells us whether two of those
premises went together. If each premise has one owner, **three more
questions about pairs suffice to reconstruct the two sets of notes**,
up to exchanging the readers’ names. If the editor must choose the
questions in advance, allowing even one shared premise raises the
minimum to four. Unrestricted sharing takes nine. We will see why
three still suffice if the editor first learns what is shared.

## Whose words are at issue?

I used the [local catalog](../../sources/catalog.json) for the Greek
and glosses and the case notes for context. The linked editions and
variant Arius column remain unconsulted.

* [Arius](https://www.fourthcentury.com/urkunde-1/), §4, opening clause,
  Urkunde 1, Theodoret column, GCS 44, pp. 25–26.
  *καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν*.
  The [letter’s close](../../sources/01-nicaea/README.md) gives Arius’s
  own position. Isolating the first alternative, begetting,
  gives us the claim Arius affirms, **P**, `priorabsence(word)`.
  If he were still reporting an opponent, we would lose P.
* [325](https://www.fourthcentury.com/urkunde-24/), Closing anathemas, second reported proposition,
  Urkunde 24 after Dossetti. *πρὶν γεννηθῆναι οὐκ ἦν*.
  “Before he was begotten he was not.”
  The condemnation surrounding the excerpt gives **N**,
  `!priorabsence(word)`. Reading the quoted words as assent would
  erase this clash. The resemblance to Arius cannot establish borrowing.

On these readings we take both sides of the first dispute directly
from the texts. In the second dispute we have to ask who could
draw an inference from a letter and an objection.

* [Gregory101](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
  Letter 101, Maxim following the objection about a mindless human,
  Early Church Texts, PG 37, cols. 177–189.
  *Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον*.
  “For what is unassumed is unhealed.” The objection suggests applying
  the maxim of Gregory of Nazianzus to the intellect. For it to be
  healed, Christ must have taken a human mind, **R**, `requires(intellect)`.
  The [whole-humanity reading](../studies/12-gregory.md#does-what-is-unassumed-range-over-each-faculty)
  could withhold R, removing the inference used below.

Although the [letter mapping](../../sources/12-gregory/case.json) affirms
`mind(word)`, we take only R from Gregory. A reader tries the objection
that Christ took no human mind, **M**, `!mind(word)`, while granting
that the intellect is healed, **H**, `healed(intellect)`. The
[healing rule](../../casaubon/corpus.py#L66-L67) takes R and M together
to the denial of H, `!healed(intellect)`. It cannot run backwards
from H and R to establish that Christ took a human mind. A signed
denial can stand alongside an affirmation. Constructive negation in
[Healing.agda](../../agda/Healing.agda) would turn a proof of the
affirmation into a contradiction.

## What does the record preserve?

In the neighbouring study of compression we know who granted each
premise and ask which names we can discard while preserving disagreement
after a speaker withdraws. Here both readers stay. We have lost the
names attached to their premises and want to recover the two sets of
notes.

We assign each of P, N, R, M, and H independently to A, B, or both.
Sharing means both readers deliberately grant the same premise.
Within the stated limit on sharing, either reader may grant nothing
or take P and N together. These invented readers have no other grants,
books, or phrase readings.

A reader’s **closure** includes the premises and everything that
follows from them. Comparing the two closures tells us which conclusions
both readers reach independently. Among the five premises this identifies
exactly the shared ones, since none can be inferred. Pooling the notes
always gives us all five premises and hence both clashes. With no
sharing, all 32 assignments look alike on these two observations.

Suppose A alone grants Gregory’s requirement R and B alone tries the
objection M. Only the pool can then yield the denial of healing.
If we move R to B, the pool stays the same, but B can now deny healing
unaided.

The **base** record keeps the common and pooled conclusions
without proof labels and adds whether *at least one* reader can deny
healing unaided. It leaves out which reader. Since neither reader can
grant the denial directly and the only rule for it requires R and M,
that extra answer tells us for free whether anyone granted both.

[The closure theorem](theory.md#one-theorem-about-all-selections)
concerns selections of whole documents. Here we distribute individual
premises, so we can separate R from M. We also allow a reader to grant
both P and N. In [Attribution](attribution.md) we could recover the
two positions on prior absence from the common and pooled signs, up to
exchanging names, because each reader took at most one sign on that
claim. Here we need a way to tell whether P and N went together
and to match the positions across disputes.

Before seeing the base, the editor chooses extra questions. Each costs
one yes/no answer. We count the two kinds separately.

* **Pairs.** Does anyone grant both P and N? Such answers let us
  group premises but cannot distinguish a global swap of A and B.
  We want the two sets up to that one swap.
* **Names.** Does A grant P? Here we want both sets with names.
  Once we know the grouping, one named answer on any private premise
  (one with a single owner) settles the names. An entirely shared
  record needs none.

## Why does sharing cost more?

Suppose we pair P with each of the other four premises in turn.
If only A grants P, a yes tells us that A also grants the other
premise. But if both readers grant P, every answer is yes. Whoever
grants the other premise already has P.

Consider **PN / PRMH** and **PNH / PRM**, with A’s grants first.
Only P is shared in each case. B has both Gregory’s requirement R
and the objection M, so B can deny healing in either case. The base
record and all four answers about P are therefore identical.

What changes hands is H, the affirmation of healing. In the first
case B can both affirm and deny healing. In the second A affirms it
and B denies it. Exchanging the names cannot turn a clash in one
reader’s notes into a disagreement between readers. The pair MH
distinguishes the two cases because B alone grants M. Asking whether
anyone grants M and H together gives us a yes in the first case
and a no in the second.

We can see which questions still help by drawing a point for each
premise and joining each queried pair by a line. We include RM because
the base already answers that question. We can erase shared points
and their lines, since every answer touching them is yes. With the
original four questions about P, erasing P leaves just the line RM.
Asking about MH connects H to that line.

Between private points a yes means the same owner and a no means
opposite owners. With just two readers, once we choose an owner for
one point, each answer along a path determines the owner of the next
point. Answers from an actual assignment agree along every route.

**Criterion.** For any finite set of independently assigned premises
and two readers, suppose the base identifies the shared set and
otherwise reveals only specified pair answers. Recovery up to swap
is possible exactly when the remaining points form at most one
connected group (a component). For named recovery each component
needs a named answer.

Even an isolated point forms a component. Within any component
lacking a named answer we can exchange A and B without changing a
single observation. Each such choice doubles the possibilities, so
if k components lack a named answer, **each realizable record fits
exactly 2ᵏ ordered assignments**. With pairs alone, ignoring a global
swap halves that count whenever any private point remains. Otherwise
there is just one assignment.

A fixed list must keep the private points connected whenever at least
two survive. With no sharing, joining five separate points takes four
lines. With RM already in the base, three paid questions complete
a tree. For example, PN, NR, and MH let us follow the path from
P through N, R, and M to H. If only R is shared, we lose both NR and RM
and can no longer tell how the owners of P and N line up with those
of M and H.

To survive any one deletion each point needs at least two neighbours,
or losing its only neighbour could isolate it. That takes at least
five lines, since each line supplies two of the ten required ends.
Adding HP to PN, NR, RM, and MH closes the path into a cycle. Erasing
any one point leaves a path through all four others. Since the base
supplies RM, we pay for four questions.

For two deletions each point needs three neighbours. Counting both
ends of each line gives at least fifteen ends, hence at least eight
lines. All pairs except PN and RH work because every remaining triple
is connected. With three deletions any pair could be left alone,
forcing every line and hence nine paid questions.

If the editor learns what is shared first, RM starts us with at most
four components. Erasing points from this single-line diagram cannot
increase that number. Each new line can join two components, so three
questions suffice and the case with no sharing needs all three.

With named questions alone, P, N, and H each stand apart and need
their own labels when private. When R and M are private, naming one
settles the other. Allow either to be shared and a fixed list must
name both, since either could be left alone.

## Exhaustive check

“Base records” counts distinct observations before any paid answer.
“Up to swap” counts assignments that differ only by exchanging A and B
as one. The last two columns give minimum list lengths and, in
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

The test checks forward closure against the single conditional for
all 3⁵ assignments. For each of 32 exact shared sets it compares
the number of assignments fitting each record with the component
prediction for all 2⁹ pair lists and 2⁵ named lists, including empty
lists. It stops there. A direct denial of H could make the extra
base answer misleading about RM. Allowing omitted premises or
restricting which signs may coexist could also break the argument.

## From the dialogues to the two clashes

The originals for [01](../../sources/01-nicaea/dialogue.txt) and
[12](../../sources/12-gregory/dialogue.txt) start without books, grants,
or readings. In 01 the letter alone affirms P (SUPPORTED) and the
council alone denies it (OPPOSED). Keeping only the two document
choices and the pooled question preserves BOTH.

```text
Reader uses Arius
Defender uses 325
Reader&Defender ? priorabsence(word)
```

In 12 one reader gets BOTH on healing while trying the objection
between `push` and `pop`. Withdrawing M leaves H unopposed (SUPPORTED).
The shorter exchange preserves both answers. The original also asks
about healing on the letter alone. Neither sign follows from that
fragment (OPEN).

```text
Reader + requires(intellect)
Reader + healed(intellect)
push
Reader - mind(word)
Reader ? healed(intellect)
pop
Reader ? healed(intellect)
```

Both replays matched these predictions. Forward closure and backward
certificates share inputs. [Agda](../../agda/README.md#what-the-check-establishes)
checks emitted contexts. The graph argument and redistribution are
outside that certification.

Recovering who granted N still leaves us dependent on the words
outside the Nicene excerpt. Only the surrounding condemnation tells
us that the bishops reject the claim they quote.

```sh
python3.12 -B -m unittest tests.test_inquiry_voice_cost
```
