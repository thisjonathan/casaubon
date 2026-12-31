# How many speaker choices identify a clash?

[Investigations](README.md) · [Executable check](../../tests/test_inquiry_voice_cost.py)

Arius and the bishops at Nicaea both write οὐκ ἦν, “he was not.”
Arius says this of the Son before his begetting. The bishops quote
the claim to condemn it. Suppose two readers pool their notes and
we find both the claim and its denial. Did they take opposite sides,
or did one reader try out both premises?

For five premises, **three questions about which pairs went together
suffice to reconstruct the two sets of notes** if each premise has
one owner. Allow one shared premise and the minimum rises to four.
Unrestricted sharing takes nine unless the editor sees what is shared
before choosing the questions. Then three still suffice.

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

Both sides here come directly from a text. To see how a clash can
also depend on who puts two premises together, consider a second letter.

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

The neighbouring study of compression asks whose names an editor can
discard while preserving disagreement after a speaker withdraws.
Here both readers stay. Which premises did each contribute across
the two disputes?

We assign each of P, N, R, M and H independently to A, B or both.
Sharing means both readers deliberately grant the same premise.
Within the stated limit on sharing, either reader may grant nothing
or take P and N together. These invented readers have no other grants,
books or phrase readings.

A reader’s **closure** includes the premises and everything that
follows from them. Comparing the two closures gives the conclusions
both readers reach independently. Among the five premises this
identifies exactly the shared ones, since none can be inferred.
Pooling the premises before drawing conclusions always gives both
clashes.

With no sharing, all 32 assignments therefore look alike. Yet if A
alone grants R and B alone grants M, only the pool can deny H.
The **base** record keeps the common and pooled conclusions without
proof labels and adds whether either reader alone can deny H. This
answers one pair question for free, since denial requires just R and M.

[The closure theorem](theory.md#one-theorem-about-all-selections)
asks when pooling whole documents adds a conclusion. Splitting R from
M shows why distributing individual premises matters here.
[Attribution](attribution.md) recovers an unordered pair of positions
from common and pooled signs when each reader takes at most one sign
on a claim. Even knowing the sides in each dispute separately would
leave us to match them across disputes.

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

Suppose we compare everything with P. If only A grants P, the answers
identify all of A’s premises. If both grant P, every answer is yes.
Consider **PN / PRMH** and **PNH / PRM**, with A’s grants first.
In both, P is shared and B can deny H. Only in the first can B
also affirm healing.
In the second, A affirms it and B denies it. No swap can remove
that difference. The pair MH would reveal it.

Draw a point for each premise and join each queried pair by a line,
including RM here. Erase shared points and their lines, since every
answer touching them is yes. Between private points a yes means the
same owner and a no means opposite owners. Starting with one owner,
we can therefore follow the lines to determine every owner we can
reach. Answers from an actual assignment agree along every route.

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
this tree. To survive one deletion each point needs at least two
neighbours, or losing its only neighbour could isolate it.
Five lines suffice in a cycle, with PN, NR, MH and HP completing the
circuit through RM.

For two deletions each point needs three neighbours. Counting both
ends of each line gives at least fifteen ends, hence at least eight
lines. All pairs except PN and RH work because every remaining triple
is connected. With three deletions any pair could be left alone,
forcing every line and hence nine paid questions.

If the editor learns what is shared first, RM starts us with at most
four components. Erasing points from this single-line diagram cannot
increase that number. Each new line can join two components, so three
questions suffice and the case with no sharing needs all three.

With named questions alone, P, N and H each stand apart and need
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
premise, which the base already identifies.

The test checks forward closure against the single conditional for
all 3⁵ assignments. For each of 32 exact shared sets it compares
the number of assignments fitting each record with the component
prediction for all 2⁹ pair lists and 2⁵ named lists, including empty
lists. It stops there. A direct denial of H could make the extra
base answer misleading about RM. Allowing omitted premises or
restricting which signs may coexist could also break the argument.

## From the dialogues to the two clashes

The originals for [01](../../sources/01-nicaea/dialogue.txt) and
[12](../../sources/12-gregory/dialogue.txt) start without books, grants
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
