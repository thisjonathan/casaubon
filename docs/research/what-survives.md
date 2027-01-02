# What can we recover from a summary?

Suppose two editors of the same letter agree on every conclusion
their readers can draw from it. One of them also records a step in
the argument as a premise. If a library can afford to keep only
one edition, does it matter which one it keeps?

That depends on what the next reader wants to do. Someone combining
the letter with other evidence can use either edition. Someone
looking for a premise that two authors share may need to know which
editor supplied the extra line. We can see why by following a single
argument about the birth of Christ.

## Who was born?

The [record of Cyril’s Second Letter to Nestorius](../../sources/04-ephesus/case.json)
at Ephesus in 431 gives us two premises. Mary bore the child, and
the child and the Word are the same person. By the
[rule for changing the subject of a birth claim](../../casaubon/corpus.py#L68-L69),
Mary bore the Word in his humanity. We keep the qualification
*in his humanity* throughout. The [Greek excerpt](../../sources/catalog.json#L95-L109)
denies that his divinity took its beginning from Mary. The positive
argument depends on the editor’s reading of the wider letter.

Let $A$ be the full set of recorded premises, and write $b$ for
the conclusion that Mary bore the Word in his humanity. Our second
editor gives us $B = A \cup \{b\}$. This is a hypothetical change
to the record. The [atlas](../visualize.md#how-the-same-answers-can-conceal-different-premises)
lets us compare both versions with two other documents.

| Other witness | Which premises does it supply? | Can we derive $b$ using only premises shared with $A$? | With $B$? |
| --- | --- | --- | --- |
| [Chalcedon, 451](../../sources/05-chalcedon/case.json) | Both the child’s birth and the identity of child and Word | Yes | Yes |
| [Catholic–Assyrian declaration, 1994](../../sources/04-ephesus/case.json) | The Word’s human birth directly, with neither premise of this inference | No | Yes |

Why is there a *no* in the table if every text supports the birth?
The declaration gives us the very claim missing from the first
editor’s list of premises. Once we set aside everything the two
lists do not share, we lose both the claim and the means of proving
it. With Chalcedon we can still make the whole argument.

## When can we substitute one record for another?

We write $C(A)$ for the *closure* of $A$, the premises together
with all the affirmations and denials that follow under a fixed set
of rules. Since $b$ already follows from $A$, we have $C(A)=C(B)$.
For a second set of premises $X$, the table answers a question about
$C(A \cap X)$. The declaration gives us a counterexample to the
inference from $C(A)=C(B)$ to $C(A \cap X)=C(B \cap X)$.

For a reader **pooling evidence**, any premise in either record
is available. Here equality of closures always suffices. The
[pooling law](../../agda/Presentations.agda#L28-L38) follows from
two inclusions.

$$
A \cup X \subseteq C(A) \cup X \subseteq C(A \cup X)
$$

The first holds because closure keeps every premise. The second
holds because a proof from $A$ remains a proof when we add $X$.
Taking closure preserves both inclusions, and closing the right
side again adds nothing. The middle term must therefore have the
same closure as the first. We can replace $C(A)$ by $C(B)$ there
and use the same argument in reverse.

$$
C(A \cup X) = C(C(A) \cup X) = C(C(B) \cup X) = C(B \cup X)
$$

We can also ask when a *particular* witness $X$ is safe for
comparison on common premises. Suppose every signed claim can be
granted directly and our rules each derive one claim from a list
of premises. The [criterion for these rules](../../agda/Presentations.agda#L40-L80)
is exact. For every rule whose conclusion belongs to $X$, the
premises of that rule that belong to $X$ must suffice to prove
the conclusion, possibly by a different route.

Why is that necessary? We could take the premises of the rule as
our first record and add its conclusion to get the second. Restricting those two records to $X$ leaves the conclusion in
the second, so we must be able to recover it in the first. For sufficiency we can [work back through a proof](theory.md#when-is-a-particular-comparison-safe).
At each step whose conclusion we need in $X$, the criterion lets
us restrict our attention to premises also in $X$. Repeating this
step leaves only starting premises shared with $X$.

## What information should we keep?

The same [recovery criterion](../../agda/Observations.agda#L93-L125)
applies to any summary. A question can be answered from the summary
exactly when every two admissible records with the same summary
give the same answer. If they do, any record giving that summary
will do. If they disagree, a reader handed the summary has no way
to choose.

The qualification *admissible* matters. In the [parallel edition](../../sources/_editions/alternative.json)
we can vary the readings of [four documents](../../sources/_editions/passages.json)
independently. To hide a distinction
between two senses of a phrase throughout the collection, it
suffices to find a way to make them tie at each witness. Independence
[lets us combine those choices](../../agda/Observations.agda#L67-L91).
A common translation policy could prevent us from making all of
them at once. The [study of observations](observations.md) compares
these two assumptions.

Even a description of the shape of an agreement can lose information.
In [one comparison across the collection](agreement-topology.md#when-one-triangle-replaces-another),
there is one independent loop of agreement on common grounds and
one on conclusions. Does the first loop survive when we allow each
writer a different proof? To answer that question we have to follow
the witnesses themselves from one diagram to the other.

[Mathematical studies](README.md) · [Historical introduction](first-reading.md) · [Guide to Casaubon](../README.md)
