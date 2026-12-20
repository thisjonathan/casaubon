# Can the same witnesses distinguish readings when editors disagree?

[Research](README.md) · [Witness selection](witnesses.md) · [Executable check](../../tests/test_observations.py)

Two fragments suffice when the mappings are fixed. Suppose instead
that we leave all the other fragments alone and let an editor withhold
**any one grant from the mapping of Constantinople II**. Which witnesses
would we choose before learning the editor's decision?

**Three are necessary. There are 28 smallest selections.** One is
Alexandria (`362`), Chalcedon (`451`) and Constantinople III (`681`).
Seven of the 28 still use Constantinople II (`553`). The other 21 do
without it. The exercise measures dependence on editorial choices.
Some of the omissions are much harder to defend historically than others.

## The clause that changes the minimum

In the [mapping of 553](../../sources/06-one-nature/case.json),
anathema 10 supplies `crucified(word,human)`. The rule `cross` derives
suffering in the flesh. The question of suffering in divinity remains
open. Withholding just this grant leaves both answers open.

The [two smallest pairs](witnesses.md#why-two-become-five) both use
`553`. Their other member, `681` or `2014`, does not separate the two
readings of suffering. Neither pair survives this omission. No other
pair can work across all assignments because the original mapping is
itself among them. The triple above works in every assignment. Its
first member separates the two senses of hypostasis, its second covers
suffering, and its third covers wills. The last two together separate
all three readings of nature.

The test enumerates all selections of size zero through three under
the baseline and each of 15 single omissions. With the editor's choice
known in advance, 15 of these 16 assignments still admit a pair.
Only withholding the crucifixion premise raises the minimum to three.
This identifies the particular inference a historian would have to
defend to retain the original minimum. Withdrawing a premise is a
test of dependence and leaves the source text untouched.

## What does a collection let us observe?

Let $P$ consist of the eleven unordered comparisons **within** the
seven phrases. For a document $d$, let $B_d$ be the subset on
which its two verdicts differ. A selection $S$ separates precisely

$$
B(S) = \bigcup_{d\in S} B_d.
$$

Two readings of a given phrase are equivalent when no selected
document separates them. The empty selection ties all readings of
each phrase. We never compare a reading of *will* to one of *nature*.
More distinctions mean a finer partition. No grants are pooled.

The realizable separation sets form a finite lattice under inclusion.
The join is union. The meet of two sets $X,Y$ is

$$
X\wedge Y = \bigcup_{d\, :\, B_d\subseteq X\cap Y} B_d.
$$

Every term in this union lies below both sets. Conversely any realizable
lower bound is a union of such terms. This gives a greatest lower bound
even when the intersection itself has no realizing selection.

The [Agda proof](../../agda/Observations.agda) works for arbitrary
documents and comparisons. In `Family`, a document fits a profile when
every pair it distinguishes belongs to that profile. The two directions
`restrict` and `extend` show that a selection stays within a profile
exactly when every selected document fits it. The proofs of `greatest`
and `least` establish the bounds for meet and join. The finite counts
below come from a separate executable check.

### An obstruction to distributivity

Let $X=B(451)$, $Y=B(431)$ and $Z=B(\{\mathrm{Vincent14},681\})$,
using single keys for singleton selections. The letters U, F and N
stand for union, fusion and number. Each nature comparison applies to
both phrasings.

| Selection | Nature comparisons separated | Other distinctions |
| --- | --- | --- |
| X | U–F, U–N | Suffering |
| Y | None | Suffering |
| Z | U–F, U–N, F–N | Both will phrases |

No nonempty set of distinctions obtainable from the documents consists
solely of U–F and U–N or a subset of them. Thus $X\wedge Z$ is empty.
But $Y\subsetneq X\subseteq Y\cup Z$. It follows that
$X\wedge(Y\vee Z)=X$ while $(X\wedge Y)\vee(X\wedge Z)=Y$.
The failure depends on which distinctions travel together in the corpus.

### Does keeping less evidence simplify the lattice?

| Observation at each document | Realizable sets of distinctions | Pairs distinguished by all documents taken together |
| --- | ---: | ---: |
| Both evidence coordinates | 20 | 11 |
| Affirmative evidence only | 30 | 9 |
| Negative evidence only | 44 | 11 |

Discarding a coordinate can never separate a previously tied pair on
a **fixed** selection. It can make two selections that once gave the
same partition give different partitions. For example, `362` and
`Tert25` each separate both hypostasis phrases with four verdicts.
With only positive evidence, `Tert25` separates the readings of
“one hypostasis” alone. Its opposition to three essences becomes
indistinguishable from silence about three personal subsistences.
The 30 positive-only states are closed under intersection as well as
union, so that lattice is distributive.

Nine keys contribute no distinctions even with full verdicts. This
includes `Augustine5`. Redundancy depends on the questions asked.
None of the seven phrases asks about the Spirit's origin.

## A family of mappings for Augustine

The [case 13 study](../studies/13-procession.md#augustine5--augustine-de-trinitate)
distinguishes the count in *unum principium* from the participants
supplied by context. The [source notes](../../sources/13-procession/README.md)
suggest two assignments. Each is a complete list of grants for this trial.

```python
from casaubon.observations import assess
from casaubon.registry import DOCS

family = {
    "count": ["count(principles,one)"],
    "context": DOCS["Augustine5"].claims,
}
result = assess("proceeds(spirit,word)", family)
print(dict(result.verdicts))
```

| Question | Count | Context | Consequence across these two assignments |
| --- | --- | --- | --- |
| One principle | Supported | Supported | Robust |
| Two principles | Opposed | Opposed | Its denial is robust |
| The Spirit proceeds from the Son | Open | Supported | Possible, without an opposing witness |
| The Spirit is created | Open | Open | Underdetermined |

The classification follows signs. A claim is robust if every mapping
supplies affirmative evidence and possible if any does. It is contested
if one supplies affirmative evidence and a **different** one supplies
opposing evidence. BOTH contributes to each sign, so a robust conclusion
can also be contested. Underdetermined means OPEN throughout. The API
retains the individual verdicts and the labels of supporters and opponents.
It does not decide which assignments a scholar ought to admit.

## A limit on the equivalence relation

Consider just `553` as mapped and a variant withholding `!fusion`.
Under the baseline, F and N tie at OPPOSED. With the denial withheld,
the rule for U lacks a premise and U and F tie at OPEN. U and N
remain distinguishable in both versions.

Consequently “can tie under some mapping” fails transitivity. A
partition for each editorial choice cannot in general be replaced by
one partition of all possible ties. A scholar seeking a guaranteed
distinction must check the **same** pair across every admitted choice.

### When do local ties combine?

Fix one pair of readings. If every selected document has a mapping
that ties the pair, can an editor make them tie across the whole selection?
Yes, provided the choices can be made independently. A witness to each
local tie supplies its own mapping. Collecting those choices gives a
single assignment on which all the documents tie. This is
[`Independent.combine`](../../agda/Observations.agda).

One editorial convention may instead govern two passages. Suppose
the first passage ties the readings only under convention A, and the
second only under B. Each can tie in isolation. The two together always
distinguish the pair if a single convention must govern both. The
`Correlated` example checks this counterexample in Agda. A study that
silently allowed different conventions at the two passages would lose
a guaranteed distinction.

## What wording would distinguish all three readings for Vincent?

The [Chalcedon study](../studies/05-chalcedon.md#ask-the-same-question-twice)
finds that a denial of division would complete the weak union reading
for `Vincent14`. Would that still work for a reader who hesitates over
*non confundendo*? And would completing the proof leave three different
answers to “one nature”?

In Vincent of Lérins, *Commonitorium* XIV, analogy of soul and flesh,
the [local excerpt](../../sources/catalog.json#L285-L301) credited to
[The Latin Library](https://thelatinlibrary.com/vicentius.html) reads
*uniendo se homini, non confundendo*. The catalog gloss gives “uniting
himself to humanity, without confusion”. All four trial mappings retain
`union`. Two editorial choices vary independently.

* Does “without confusion” warrant the technical denial `!fusion`?
  The [error-correction study](error-correction.md#what-does-one-latin-clause-contribute)
  considers keeping the description while withholding that grant.
* Does *absque ulla sui conversione* warrant `!changed`? The
  [source note](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
  points out that *sui* limits the denial to the Word himself. The
  predicate has no place to record that restriction.

Keeping both grants gives the [registered mapping](../../sources/05-chalcedon/case.json#L28-L37).
With or without `!changed`, the initial answers for U (`united`),
F (`fusion`) and N (`count(natures,one)`) are OPEN, OPPOSED, OPEN
when `!fusion` is retained and OPEN, OPEN, OPEN when it is withheld.
“One nature” is our trial question. OPEN describes only this fragment
under the current rules.

### What could an additional clause supply?

The five candidates are exactly the grants linked to
[`chalcedon-natures`](../../sources/catalog.json#L156-L174), `451`,
Definition, final confession, four adverbs
([Early Church Texts, Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).
This gives a finite comparison in which the count and each qualification
can be tested separately. Only the local catalog and studies were consulted
for these excerpts. The links identify the editions.

| Label | Wording in the comparison | Hypothetical grant |
| --- | --- | --- |
| f | ἀσυγχύτως | `!fusion` |
| d | ἀδιαιρέτως | `!divided` |
| t | ἐν δύο φύσεσιν | `count(natures,two)` |
| c | ἀτρέπτως | `!changed` |
| s | ἀχωρίστως | `!separated` |

Each subset represents additional evidence that **all four editors**
would accept on the stated terms. A repeated grant costs one place in
the proposed set and leaves an existing answer unchanged. Each mapping
is closed separately. No trial imports the document `451` or pools
the editors' grants. The [single-target search](../completions/README.md)
asks when a sign follows. Here a set succeeds if verdicts differ within
every mapping. More evidence can erase a difference.

The [finite check](../../tests/test_foundations_target.py) covers all
32 subsets, including the empty set, across four mappings. Adjacent
letters mean joint additions. Commas separate inclusion-minimal alternatives.

| Readings distinguished | Minimal additions | Successful subsets out of 32 |
| --- | --- | ---: |
| U–F | f | 16 |
| U–N | t, fd | 20 |
| F–N | f | 8 |
| All three | fd | 4 |

### Why are two grants necessary?

Without f, the editor retaining only `union` leaves U and F tied at
OPEN whatever else is offered. With f, F is OPPOSED and U is either
OPEN or SUPPORTED. For F and N, t always makes both OPPOSED under
the registered mapping. Without t, N stays OPEN, so f is necessary
and sufficient to separate F from N across the family.

For U and N alone, t suffices because U never receives a denial here.
Without t the only way to separate them is to support U. The sole
[rule for U](../../casaubon/corpus.py#L74-L75) needs `union`,
`!fusion` and `!divided`. The editor starting with `union` alone
therefore needs both f and d. Neither c nor s supplies either premise.
Thus all three differ **exactly when f and d are present and t is
absent**. The two optional qualifications give four successes. The
unique smallest set gives SUPPORTED, OPPOSED, OPEN in every mapping.

For a historian the two conditions ask whether Vincent, in his own
voice, explicitly excludes both a blending of what is united and a
division of Christ in that same union. A refusal of separation alone
would leave the second question unanswered in this vocabulary. The
test assumes independent grounds for reading the first exclusion as
a denial of fusion. Repeating the disputed words may leave that very
choice open. No such additional passage is asserted here. A clear
count of two would itself be valuable evidence even though it would
make two readings equally opposed. The calculation distinguishes
answers without deciding Vincent's intended sense.

### Can the distinction disappear in one move?

This hypothetical [dialogue](../dialogues/README.md) begins in a fresh
`python3.12 -B dialogue.py` session with no documents, grants or readings.
T uses explicit formulas for the most cautious mapping. The comments
give the observed answers.

```text
T + union
T - divided
T ? united                # OPEN
T - fusion
T ? united                # SUPPORTED
T ? fusion                # OPPOSED
T ? count(natures,one)    # OPEN
T + count(natures,two)
T ? fusion                # OPPOSED
T ? count(natures,one)    # OPPOSED
```

Deleting moves 1–3 and 5 isolates the loss of the F–N distinction
in a fresh session. Both questions are still asked before and after
the count.

```text
T - fusion
T ? fusion
T ? count(natures,one)
T + count(natures,two)
T ? fusion
T ? count(natures,one)
```

The denial of fusion persists. Exact-count exclusion adds a denial
of one nature. In [Agda answer 40](../../agda/Sessions.agda#L571-L579)
for `451`, the signed denial of division and constructive proof that
its affirmation cannot be derived are separate terms. Agda checks
that emitted context. The Vincent trials are Python computations and
the minimality argument above depends on the specified candidates.

```sh
python3.12 -B -m unittest tests.test_foundations_target
```

## Reproduction

```sh
python3 -B -m unittest tests.test_observations
(cd agda && agda --no-libraries Observations.agda)
```

The [implementation](../../casaubon/observations.py) accumulates distinct
unions one witness at a time. The shortest representative of a union
suffices for every later extension. A bound on the number of states
raises an error before any incomplete result can be returned. The test
independently derives signed consequences in simultaneous rounds,
enumerates subsets of the distinct nonempty generators, checks all 400
meets, and tests the single-omission experiment against the original
eleven comparisons. These are finite results for this collection.
