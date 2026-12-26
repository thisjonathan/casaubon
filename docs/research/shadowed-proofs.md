# What can a surviving verdict hide?

[Research](README.md) · [Computation](../../tests/test_inquiry_shadowed_proofs.py)

How much of an argument for “one incarnate nature” can a reader owe
to Vincent of Lérins? In the analogy of soul and flesh in the
*Commonitorium* XIV, Vincent writes *uniendo se homini, non confundendo*.
The [local gloss](../../sources/catalog.json#L285-L301) has “uniting
himself to humanity, without confusion”. On the
[reading registered as Vincent14](../../sources/05-chalcedon/README.md#compare-vincent-on-union),
this supplies union and a denial of fusion. Neither tells us whether
the union excludes division. Yet when we read Vincent alongside the
anathemas of Constantinople II, he supplies two of the three premises
in the argument the reader sees. Removing him changes **no verdict on
any question**.

## Whose denial completes the argument?

The [council mapping](../../sources/06-one-nature/case.json) assigns
union and the denial of division to anathemas 4–5 of `553`, and the
denial of fusion to 7–8. These are just the conditions for `united`,
the weak reading of “one incarnate nature” as union without fusion
or division. Vincent’s third grant, denying change, plays no part in
this [rule](../../casaubon/corpus.py#L74-L75). A denial here is an
explicit premise. The absence of a proof of division would do no work.

Pooling the grants lets the argument draw on either witness for
`union` and either for `!fusion`. Since only the council supplies
`!divided`, there are four attributed proofs, of which three use Vincent. The
[dialogue](../../casaubon/dialogue.py#L112-L134) takes the earliest
available grant for each premise. With Vincent first it takes both
shared premises from him, while with the council first it takes neither.
In either order the only inclusion-minimal set of documents sufficient for
`united` is **{553}**. Comparing the two witnesses separately would
miss the entire exchange of premises, since Vincent alone leaves the
question OPEN in this fragment.

An editor who hesitates to identify *non confundendo* with the
technical exclusion of fusion could withhold Vincent’s `!fusion`.
This would halve the four proofs while preserving the answer. Even
removing his whole fragment leaves all 25 signed conclusions intact,
since the council supplies all three of his grants. The variation
concerns how much we take Vincent to contribute, without any inference
of historical dependence. The evidence here is the catalog excerpt
`vincent-union` and the case notes. [The Latin Library](https://thelatinlibrary.com/vicentius.html)
and the [council edition](https://www.papalencyclicals.net/councils/ecum05.htm)
are the recorded links, unconsulted here.

## Does a list of sufficient witnesses record every loss?

The [closure theorem](theory.md#one-theorem-about-all-selections)
explains why every minimal document support in this collection is
a singleton. The [study of common ground](common-ground.md) asks
whether two documents can prove a sign from their shared grants.
Here the question is whether a document that **cannot** establish
the sign alone can still occur in a proof of it. If so, deleting
that document costs a proof even when the list of minimal supports
does not change.

There is a stronger test for this loss. Write W(p) for the documents
proving sign p individually. Under the union law, minimal supports
detect every loss of an attributed proof in every pool exactly when
**every premise** p of every rule enabled in the full collection
satisfies W(p) ⊆ W(q) for its conclusion q. The union law itself
requires just one such premise per rule.

Indeed, with all these inclusions a document used at a leaf proves
each successive conclusion on the path to the root. Its singleton
support therefore disappears with it. Conversely, if an inclusion
fails, the offending document can furnish that premise in the full
pool. Completing the rule with proofs of the other premises gives
a tree that disappears on deletion. Since the document cannot prove
the conclusion alone, no minimal support for that conclusion mentions
it. This argument concerns loss of **some** proof, regardless of
which one is displayed. It extends the [Agda closure result](../../agda/Closure.agda)
on paper. Agda checks verdicts in emitted contexts and does not certify
this census.

The full collection yields eight distinct combinations of a conclusion
and a contributing document unable to establish it alone. All eight
already occur in pairs. The failures concern union, the Marian title
and the Word’s human suffering. For example, Chalcedon can supply
the identity of the child and the Word in Cyril’s argument for
[suffering](../language.md#what-a-document-can-settle) without supplying
the event. The test explains why all three questions admit such
losses. Their detection in pairs is a further finite finding.

## How often does the displayed argument change?

For each of the 231 unordered pairs of 22 documents, the calculation
removes each member in turn. Of 872 well-typed signed grounds, 65
occur in the full closure. Each sign proved in a pair counts once
per deletion, including both signs of a clash. The remaining signs
cannot lose a tree. This gives 6,946 cases under the 61 fixed rules.
Backward search follows every rule and direct attribution to the
leaves, even under a directly granted conclusion. The rules are
acyclic, so exhaustion needs no depth or display limit.

The table counts complete trees lost across cases, including distinct
choices of source at any premise. “First lost” counts cases where
the dialogue’s selected tree disappears, taking documents in registry
order and rules in declaration order. “Reverse” exchanges the two
documents before the same deletions.

| Effect | Cases | Denials | Trees lost | First lost | Reverse |
| --- | ---: | ---: | ---: | ---: | ---: |
| Last support lost | 3229 | 1426 | 3309 | 3229 | 3229 |
| One of two supports lost | 488 | 170 | 596 | 244 | 245 |
| Only mixed proofs lost | 25 | 0 | 31 | 14 | 5 |
| No proof lost | 3204 | 1426 | 0 | 0 | 0 |

Of 3,717 surviving signs, **513 lose a proof** and **258 change the
displayed proof** in registry order. A reader keeping only minimal
supports can detect the 488 losses in the second row because either
witness had sufficed.
In the third row only the surviving witness had sufficed. Twelve cases
concern `united`, twelve the Marian title and one human suffering.
Reversing the order reduces the displayed changes in this row from
fourteen to five while preserving every tree available for selection.

How many of the 258 changes would matter to a reader interested only
in the argument? Erasing the sources and locators of the leaves while
retaining the claims and rules leaves **28 changes**, all in the second
row. The other 230, including Vincent’s contribution to `united`, concern
attribution alone. The count of 28 survives any reordering of the
documents. The interpreter enters all grants before scanning the rules
in fixed order, so changing which source gets credit for a grant cannot
change when a rule becomes available.

Counting whole verdicts once per question with at least one proved
sign gives 3,715 unchanged answers out of 6,944. All 513 hidden losses
fall among those unchanged answers. Counting the opposite question
separately would double the totals by exchanging the two signs.
The difference from 3,717 comes from the two deletions in the
[prior absence clash](hidden-bridges.md), where one sign survives but
BOTH does not. Across all 462 deletions, 16 preserve the entire set
of answers and 11 of those change at least one displayed proof.
These frequencies describe editorial assignments and proof order in
this collection. They give no measure of a passage’s historical weight.

## Offline replay

In a fresh session with no documents, local grants or readings, the
explicit formula fixes the question. The two SUPPORTED answers draw
on different premises by attribution. The final OPEN checks what
happens if the council is withdrawn instead.

```text
use Vincent14 553
A ? united
use 553
A ? united
use Vincent14
A ? united
```

The reduced comparison retains just the two contexts and their questions.

```text
use Vincent14 553
A ? united
use 553
A ? united
```

The companion test runs both exchanges and checks the table offline
from the repository root.

```sh
python3.12 -B -m unittest tests.test_inquiry_shadowed_proofs
```
