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
