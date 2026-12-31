# How many kinds of missing evidence give the same OPEN verdict?

[Investigations](README.md) · [Ephesus](../../sources/04-ephesus/README.md) · [Executable check](../../tests/test_inquiry_unknown_reasons.py)

Did the Word of God suffer? In the [dialogue](../../sources/04-ephesus/dialogue.txt)
based on the [second letters](https://www.papalencyclicals.net/councils/ecum03.htm)
of Cyril and Nestorius, the two readers seem to disagree. Cyril’s
reader says yes, meaning *in the flesh*. Nestorius’s reader says no,
meaning *in his divinity*. Cyril agrees on that point. Would Nestorius’s
reader agree about the flesh?

The [local mapping](../../sources/04-ephesus/case.json) for `Nestorius`,
“Reply on impassibility and the Marian title”, grants the Word’s divinity
and Mary’s title *Christotokos* (Mother of Christ). It denies that the
Word suffered or was born of Mary *in his divinity*. Extending the first
denial to his humanity would make the answer OPPOSED. Keeping the
qualification leaves it **OPEN**. Neither affirmation nor denial follows
from the selected passage under the [rules](../../casaubon/corpus.py#L65-L105).
That silence leaves Nestorius’s views beyond the passage undecided.

No rule concludes that the Word did *not* suffer in the flesh.
For the affirmation there are two arguments. Crucifixion of the Word
in the flesh would suffice by itself. Cyril’s reader takes the other route.
At `431`, “Cyril II, union and birth” identifies Mary’s child with the
Word and “Cyril II, suffering” attributes suffering to the child.
Together these premises let us say of the Word what was said of the
child, keeping the qualification *in the flesh*.

## What counts as a gap?

A **route** is a set of hypothetical additions sufficient for the
requested affirmation or denial, with no member to spare. At
`Nestorius` the pair counts despite the shorter route by crucifixion
because neither of Cyril’s premises suffices alone. We exclude the
requested claim itself and count each set once even if it admits
several proofs.

We apply the rules to each of 22 documents separately until nothing
new follows. The 35 distinct rule conclusions and their opposites
give 68 distinct questions after removing duplicates. Of 1,496 entries,
1,296 are OPEN. Each unresolved issue appears twice, once for each
sign, as with the affirmation and denial of suffering.

We first allow all 39 signs used as rule premises, then only the 21
granted directly somewhere in the collection. We borrow individual
premises without pooling documents.

| Reason for OPEN | All premises | Directly attested premises |
| --- | ---: | ---: |
| No rule | 629 | 629 |
| Unavailable | 0 | 214 |
| Last premise | 80 | 363 |
| One bundle | 78 | 57 |
| Several routes | 509 | 33 |

The narrower choice turns four reasons into five by giving us a
second way to end up with no route. No rule denies suffering in the
flesh. A rule does deny that the Spirit proceeds from the Son, but
it requires the Father as sole source of the Spirit, a premise no
fragment grants. Widening the choice restores only the latter route.

Restricting the choice can also **increase** the number of entries
missing just one premise. The last row takes precedence whenever
several routes survive. Losing alternatives can leave a single route
requiring one grant or a bundle of at least two.

What counts as a bundle can also depend on how we read a phrase.
In [Vincent of Lérins,
*Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301),
the local gloss renders *non confundendo* as “without confusion”.
[`Vincent14`](../../sources/05-chalcedon/case.json#L28-L37) grants union,
denies change and takes those words to exclude fusion. To establish
union without fusion or division (`united`), only a denial of division
is missing. A reader who hesitates to equate confusion with fusion
would need both exclusions. The verdict stays OPEN as the last premise
becomes a bundle. The evidence here comes from local excerpts, letter
summaries and mappings. Neither [The Latin Library](https://thelatinlibrary.com/vicentius.html)
nor the linked council edition was consulted.

## Can a reader recover the routes without their names?

An editor privately chooses which of the 39 premises to allow as
additions throughout the collection. Each document keeps its original
grants. Given the grants and rules, a reader can list the possible
routes by the [residual support argument](theory.md#constructing-the-classes-without-a-table-of-partners).
Cross off what the document already supplies in each proof and discard
any request that contains a smaller sufficient request. Since every
successful set contains a minimal one, restricting the choice simply
removes routes that need a disallowed premise. Would reporting how
many remain at each entry identify them?

Suppose two editors allow the identification of child and Word.
One also allows the Word’s crucifixion, the other the child’s suffering.
Neither allows anything else. Each leaves one route to the Word’s
suffering in the flesh wherever the question is open, and their counts
agree everywhere else. At [Chalcedon, `451`, Definition, final confession](../../sources/05-chalcedon/case.json#L10-L24),
the mapping already identifies child and Word, so each editor’s route
needs just one addition. At `Nestorius` the second editor needs the pair.

**Would one addition suffice at `Nestorius` to establish that the Word
suffered in the flesh?** Across this register that one extra answer
resolves every ambiguity in the counts. Only crucifixion works alone
at `Nestorius`. If the answer is yes, subtract its route from both
counts. Otherwise keep both counts unchanged. The remainder at `451`
tells us whether the child’s suffering is available, and at `Nestorius`
whether the whole pair is available.

The five reasons convey both the counts and the extra answer. No entry
has more than two routes, so “Several routes” means exactly two.
At `Nestorius` that includes crucifixion, as does “Last premise”.
“One bundle” leaves only Cyril’s pair.

Elsewhere the counts can explain one another. Consider a document
that leaves the number of subjects unsettled. Either one or three
would rule out two. Each available number thus contributes to two
of the three denials. Adding their route counts and halving gives
the number of available numerals. Subtracting the count for the
denial of two reveals whether two itself is available. The same
argument works for every numeral on each counting axis.

To check the whole register, join premises whenever they occur in
routes for the same entry, even as alternatives. Each entry with
routes then depends on just one connected group. Choices in separate
groups combine freely by taking their union, so the numbers of
distinct reports multiply. If two choices within a group give the
same counts but different routes, keeping all other choices fixed
preserves the ambiguity.

This reduces 2³⁹ choices to 148 local subsets. Eight groups of three
cover the counting axes. Origin, healing and honour each use two premises,
union uses three, and birth, title and suffering share six. Only this
last group loses information. Its 34 distinct lists of route families
give just 27 distinct lists of counts. The extra answer at `Nestorius`
restores all 34. Across the register, counts alone distinguish
**43,486,543,872** reports. Counts with that answer distinguish
**54,760,833,024**. Reporting the five reasons distinguishes just as
many as naming every route.

Some editorial choices remain hidden. Permission to venerate an icon
and the claim that it represents the Word occur together in the sole
route to [honour](../../sources/08-images/README.md)
wherever that question is open. Allowing either alone has the same
effect. And the recovery depends on using one choice throughout.
If the editor can switch from crucifixion to the child’s suffering
at Chalcedon alone, the route changes while every reason and the
answer at `Nestorius` stay the same.

## Offline check

```sh
python3.12 -B -m unittest tests.test_inquiry_unknown_reasons
```

The test compares 2,133 nonempty [completion trials](../completions/README.md)
with independently propagated minimal supports. It exhausts each relevant
pool of at most four premises, then every subset of each connected group.
A fresh dialogue starts with no local grants or readings.

```text
N uses Nestorius
N ? suffered(word,human)
N + crucified(word,human)
N ? suffered(word,human)
```

The answer changes from OPEN to SUPPORTED under the supposition.
The [Agda session](../../agda/Sessions.agda#L442-L489) checks the original
question about divine suffering. The additional trials are Python
calculations. Failure to find a route supplies neither a signed denial
nor a constructive proof of impossibility.
