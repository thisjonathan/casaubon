# How many speaker choices identify a clash?

[Investigations](README.md) · [Executable check](../../tests/test_inquiry_voice_cost.py)

If one reader supplies both sides of a dispute, a pooled answer of BOTH
can look just like disagreement between readers. Can an editor restore
the division of the argument by marking which premises went together?

For five premises and two readers, **three fixed pair questions suffice
when every premise has one owner. Allowing one shared premise raises the
minimum to four.** With unrestricted sharing the editor needs nine.
Yet three still suffice if the editor sees what is shared before
choosing the questions.

## Whose words are at issue?

The [local catalog](../../sources/catalog.json) records three passages.
The edition links below identify provenance. I consulted the local
records and case notes only for these readings, leaving external editions
and the variant Arius column unconsulted.

* [Arius](https://www.fourthcentury.com/urkunde-1/), §4, opening clause,
  Urkunde 1, Theodoret column, GCS 44, pp. 25–26.
  *καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν*.
  The [letter’s close](../../sources/01-nicaea/README.md) gives Arius’s
  own position. Isolating the first alternative gives **P**,
  `priorabsence(word)`. Treating it as continued report would lose P.
* [325](https://www.fourthcentury.com/urkunde-24/), Closing anathemas, second reported proposition,
  Urkunde 24 after Dossetti. *πρὶν γεννηθῆναι οὐκ ἦν*.
  The catalog gloss reads “Before he was begotten he was not.”
  The condemnation surrounding the excerpt gives **N**,
  `!priorabsence(word)`. Reading the quoted words as assent would
  erase this clash. Their resemblance cannot establish borrowing.
* [Gregory101](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
  Letter 101, Maxim following the objection about a mindless human,
  Early Church Texts, PG 37, cols. 177–189.
  *Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον*. The catalog gloss reads
  “For what is unassumed is unhealed.” Applying this to intellect gives
  **R**, `requires(intellect)`. The [whole-humanity reading](../studies/12-gregory.md#does-what-is-unassumed-range-over-each-faculty)
  could withhold R, removing the inference used below.

The [letter mapping](../../sources/12-gregory/case.json) affirms
`mind(word)`. **M**, `!mind(word)`, is a trial objection and **H**,
`healed(intellect)`, a reader’s premise. Only R enters from the letter.
The [healing rule](../../casaubon/corpus.py#L66-L67) takes R and M to
`!healed(intellect)`. H and R do not yield assumption. A signed denial
differs from the constructive negation in [Healing.agda](../../agda/Healing.agda).

## What does the record preserve?

[Attribution](attribution.md) recovers an unordered pair from common and
pooled signs under a restriction of one sign at most per reader.
[The closure theorem](theory.md#one-theorem-about-all-selections)
concerns unions of whole documents. Here the editor distributes individual
grants, permits a reader to hold both P and N, and needs to align the
two disagreements across readers. The new question is which fixed
observations survive **any allowed sharing**. The earlier swap symmetry
still applies. It does not give this cost.

Each of P, N, R, M, H goes to A, B or both, with at most the indicated
number shared. Sharing means both readers deliberately grant the same
premise. Either reader may be empty. These hypothetical readers combine
two exercises. No assignment identifies the historical authors with
each other. There are no other grants, books or lexical choices.

The **base** records the intersection of the two signed closures, the
closure of the union of grants, and whether either reader alone derives
the denial of H. It omits proof labels. The pool always has both clashes.
The intersection identifies all shared grants since none of the five
can be inferred here. The extra bit asks whether R and M occur together.
Without it, comparison and pooling alone give just one record for all
32 exclusive assignments, concealing whether the denial needs pooling.

Two separate budgets count one yes/no answer per selected item, fixed
before seeing the base. A **pair** asks whether some reader grants both
specified items. Success means recovery up to a single global swap.
A **named** question asks whether A grants one specified item. Success
here means recovery with names. These are editorial observations outside
the calculus. Once the unordered answer is known, one named answer
on any private grant resolves the swap. An entirely shared record needs none.

## Why does sharing cost more?

A plausible shortcut is to compare everything with P. If P is shared,
every such answer is yes. **PN / PRMH** and **PNH / PRM** then give the
same base and star of comparisons. Yet only the first puts H with a
local derivation of its denial. The two assignments differ even up to swap.

**Criterion.** For any finite set of grants with independent two-reader
ownership, suppose the base identifies the shared set and otherwise
reveals only specified pair answers. Draw an edge for every available
pair, including RM here. Delete the shared vertices. Recovery up to swap
holds exactly when the remaining graph has at most one component.
For named recovery every remaining component must contain a named answer.

Indeed, every edge touching a shared grant always answers yes. On the
remaining edges yes means equal owners and no means opposite owners.
One choice at a vertex therefore determines its whole component by
following paths. Actual records guarantee consistency. Flipping a
component preserves all pair answers and changes no named answer unless
it contains one. Thus if k components lack a named answer, **each
realizable record fits exactly 2ᵏ ordered assignments**. With only pair
questions a global swap halves this number whenever any private grant
remains. With no private vertices there is just one assignment.

Thus a fixed graph must stay connected whenever at least two vertices
survive an allowed deletion. With no sharing a tree suffices. With one
possible deletion a cycle suffices and every vertex needs degree two
or more. With two deletions minimum degree three forces at least eight
edges on five vertices. The complete graph minus PN and RH works since
every remaining triple is connected. With three deletions any pair can
be left alone, forcing every edge. RM is already paid for in the base.
For example, PN, NR, MH and HP complete a cycle through RM.

If sharing is known first, each additional edge can join two components.
The five private vertices start with four components and deleting vertices
from the single-edge graph never increases that count. This proves the
worst cost of three after disclosure. For names alone,
P, N and H each need a label, plus one end of RM. Allowing either end
to be shared forces labels on both in a fixed list.

## Exhaustive check

Parentheses count optimal lists without regard to order. Base records
count distinct observations before any paid answer.

| Shared at most | Assignments | Base records | Up to swap | Pairs | Named |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 32 | 2 | 16 | 3 (50) | 4 (2) |
| 1 | 112 | 10 | 56 | 4 (6) | 5 (1) |
| 2 | 192 | 23 | 96 | 7 (12) | 5 (1) |
| 3 | 232 | 34 | 116 | 9 (1) | 5 (1) |
| 4 | 242 | 39 | 121 | 9 (1) | 5 (1) |
| 5 | 243 | 40 | 122 | 9 (1) | 5 (1) |

The test exhausts all 3⁵ assignments, checking forward closure against
the single conditional. For each of 32 exact shared sets it compares
the multiplicity of every record with the graph prediction for all 2⁹ pair lists and
2⁵ named lists, including empty lists. It stops there. A direct denial
of H, omitted grants or a restriction on which signs may coexist could
break the reduction. The calculation leaves the reading of Nicaea’s
anathema fixed. Even a complete assignment cannot restore its missing
quotation frame.

## From the dialogues to the two clashes

The originals for [01](../../sources/01-nicaea/dialogue.txt) and
[12](../../sources/12-gregory/dialogue.txt) start without books, grants
or readings. In 01 the separate answers on P are SUPPORTED and OPPOSED.
This deletion retains the pooled BOTH.

```text
Reader uses Arius
Defender uses 325
Reader&Defender ? priorabsence(word)
```

In 12 the explicit H questions give BOTH inside the objection,
SUPPORTED after discharge and OPEN for the letter alone in this fragment.
This reduction retains the first two.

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

```sh
python3.12 -B -m unittest tests.test_inquiry_voice_cost
```
