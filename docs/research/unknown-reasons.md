# How many kinds of missing evidence give the same OPEN verdict?

[Investigations](README.md) · [Ephesus](../../sources/04-ephesus/README.md) · [Executable check](../../tests/test_inquiry_unknown_reasons.py)

Nestorius agrees with Cyril about divine impassibility. Does that
settle whether the Word suffered in the flesh? In the [dialogue](../../sources/04-ephesus/dialogue.txt)
based on their [second letters](https://www.papalencyclicals.net/councils/ecum03.htm),
Cyril’s reader affirms suffering in the flesh while Nestorius’s reader
opposes suffering in divinity. They have answered different questions.

In the [local mapping](../../sources/04-ephesus/case.json), `Nestorius`,
“Reply on impassibility and the Marian title”, grants the Word’s divinity
and *Christotokos* and denies both suffering and birth from Mary in the
divine respect. Extending the first denial to the human respect would
make the human question OPPOSED. Keeping the qualification leaves it
**OPEN**. Neither sign follows from this fragment.

Two arguments could fill that gap. Crucifixion in the flesh would
suffice by itself. Alternatively, Cyril’s reader at `431` identifies
Mary’s child with the Word in “Cyril II, union and birth” and attributes
suffering to the child in “Cyril II, suffering”. Together those premises
allow the change of subject name. Reporting only that the argument
lacks one premise would hide the second route. Yet across the collection
**one extra answer about this passage suffices to recover all the
routes from their counts**, provided the editor allows the same possible
additions throughout.

## What counts as a gap?

For each of 22 documents separately we start with its registered grants
and apply the [rules](../../casaubon/corpus.py#L65-L105) until nothing
new follows. We ask about each of the 35 distinct signed conclusions
and their opposites, giving 68 distinct questions. Of 1,496 entries,
1,296 are OPEN. Each unresolved issue appears twice because supplying
an affirmation and supplying a denial are different tasks.

A route is an inclusion-minimal set of hypothetical grants that makes
the requested sign follow. We exclude the requested sign itself and
count sets once even if they admit several proofs. The first trial allows
all 39 signs used as rule premises. The second allows only the 21 also
granted directly somewhere in the collection. An editor may borrow
individual premises for this experiment. No documents are pooled.

| Reason for OPEN | All premises | Directly attested premises |
| --- | ---: | ---: |
| No rule | 629 | 629 |
| Unavailable | 0 | 214 |
| Last premise | 80 | 363 |
| One bundle | 78 | 57 |
| Several routes | 509 | 33 |

Four kinds occur with unrestricted premises and five with the narrower
choice. The first two rows both give zero routes. Only the second has a
rule that could work with a wider choice. For instance, no rule concludes
a denial of suffering in the flesh, whereas denying procession from the
Son needs sole origin from the Father, a premise no fragment grants.
The last row takes precedence whenever two or more incomparable routes
survive. A unique route needs either one grant or a bundle of at least two.
Restricting the choice can therefore **increase** the number missing
just one premise by eliminating alternatives.

Consider [Vincent of Lérins, *Commonitorium* XIV, analogy of soul and
flesh](../../sources/catalog.json#L285-L301). The local gloss renders
*non confundendo* as “without confusion”. [`Vincent14`](../../sources/05-chalcedon/case.json#L28-L37)
grants union, denies change and takes those words to exclude fusion.
The rule for `united` still needs a denial of division. Withholding the
technical identification of confusion with fusion would turn this last
premise into a pair. Both readings leave the verdict OPEN. The evidence
here is the local excerpt and the summaries of the letters. Neither
[The Latin Library](https://thelatinlibrary.com/vicentius.html) nor the
linked council edition was consulted.

## Can a reader recover the routes without their names?

Suppose the editor chooses any subset of the 39 premises for hypothetical
use and keeps it private. Registered grants always stand. The reader knows
the register and the rules. The [residual support argument](theory.md#constructing-the-classes-without-a-table-of-partners)
already tells us which additions work for a given entry. Restricting the
choice simply discards routes containing an unavailable grant, since every
successful set contains a minimal successful subset. The further question
is whether a *coarser* report across entries identifies the surviving
families.

Even the number of routes at every entry can mislead. Suppose both
editors allow the identity of child and Word. One also allows crucifixion
of the Word, the other suffering of the child, and neither allows anything
else. Both choices leave exactly one route to suffering in each
open human Passion question and agree everywhere else. At [Chalcedon,
`451`, Definition, final confession](../../sources/05-chalcedon/case.json#L10-L24),
identity is already granted, so either route costs one addition. At
`Nestorius` only crucifixion works alone.

**Does any single addition suffice for the human Passion at `Nestorius`?**
This one bit resolves every ambiguity in the counts. It tells us whether
crucifixion is available. Subtracting that route from the count at
`451` tells us whether the child’s suffering is available, and subtraction
at `Nestorius` tells us whether the pair is available. The five reasons
also convey this bit, since the two unrestricted routes here have sizes
one and two and no entry has more than two routes.

Why should those answers suffice elsewhere? For exact counts the
alternatives identify one another. Each denial of a number on an
unsettled axis has one route for each of the other two numbers. Adding
the three route counts and halving gives the number of available numerals.
Subtracting the count for a particular denial reveals whether its own
numeral is available. This works separately on every axis.

The same independence makes an exhaustive check possible. In a graph
on the 39 premises, two are adjacent if they occur in the same entry’s
routes, even in different alternatives. Each nonconstant entry belongs to one
component. Every combination of local choices extends to a global choice
by union. Thus the numbers of distinct local reports multiply, and a
collision within one component persists with the others held fixed.

This reduces all 2³⁹ choices to 148 local subsets. Eight groups of three
cover the counting axes. Origin, healing and honour each use two premises,
union uses three, and birth, title and suffering share six. Only the last
group loses information, giving 27 distinct vectors of route counts but
34 vectors of actual families. Adding the Passion bit restores all 34.
Across the register the corresponding totals are **43,486,543,872** and
**54,760,833,024**. The five reasons distinguish exactly as many records
as naming every route.

Some editorial choices remain hidden. Permission to venerate
and representation of the Word occur together in the sole route to
[honour](../../sources/08-images/README.md) wherever that question is open.
Allowing either alone has the same effect. And if choices vary by entry,
an editor can exchange the two singleton routes at Chalcedon alone without
changing any reason or the answer at Nestorius.

## Offline check

```sh
python3.12 -B -m unittest tests.test_inquiry_unknown_reasons
```

The test compares 2,133 nonempty [completion trials](../completions/README.md)
with independently propagated minimal supports. It exhausts each relevant
pool of at most four premises, then every subset of each component. A fresh
dialogue isolates the human question with no local grants or readings.

```text
N uses Nestorius
N ? suffered(word,human)
N + crucified(word,human)
N ? suffered(word,human)
```

OPEN becomes SUPPORTED under the supposition. The [Agda session](../../agda/Sessions.agda#L442-L489)
checks the original divine question. These additional trials are Python
calculations. Failure to find a route supplies neither a signed denial
nor a constructive proof of impossibility.
