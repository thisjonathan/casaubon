# What can we recover from a summary?

Two editors agree about everything that follows from a letter,
but they disagree about where the argument begins. One editor
records a claim among the premises. The other thinks the reader
can infer it from premises already on the page. Would it matter
which account we used in a comparison with another text?

The answer depends on what we mean by a comparison. If we want
to know what follows from the two texts taken together, either
account will do. If we want to know what the writers can establish
on premises they share, the choice can change our answer. A letter
of Cyril of Alexandria illustrates why.

## Who was born?

In his Second Letter to Nestorius, Cyril explains why Mary can
be called Mother of God. The [Greek excerpt](../../sources/catalog.json#L95-L109)
in the catalog tells us what he excludes. The Word’s divinity
did not begin with Mary. To see what entitles Cyril to say that
Mary bore the Word, we need the wider argument.

In the [record of the letter at Ephesus in 431](../../sources/04-ephesus/case.json)
the editor gives us two relevant premises. Mary bore the child,
and the child and the Word are the same person. We can therefore
[name the Word in place of the child](../../casaubon/corpus.py#L68-L69)
while keeping the qualification *in his humanity*. The conclusion
is that Mary bore the Word in his humanity.

We will write $b$ for that conclusion and $A$ for the full set
of premises in the record. Suppose a second editor also grants
$b$ directly. Her list is $B = A \cup \{b\}$. We can now see
whether this extra entry matters by comparing each list in turn
with the premises of another witness. The [atlas](../visualize.md#how-the-same-answers-can-conceal-different-premises)
offers two witnesses for whom the comparison turns out differently.

| Other witness | Which premises does it supply? | Can we derive $b$ using only premises shared with $A$? | With $B$? |
| --- | --- | --- | --- |
| [Chalcedon, 451](../../sources/05-chalcedon/case.json) | Both the child’s birth and the identity of child and Word | Yes | Yes |
| [Catholic–Assyrian declaration, 1994](../../sources/04-ephesus/case.json) | The Word’s human birth directly, with neither premise of this inference | No | Yes |

Both witnesses support the birth. What differs is the argument
available to them. Chalcedon shares the two premises from which
Cyril’s first editor derives $b$. The declaration of 1994 shares
neither premise, so that route is closed to us. With the second
editor’s list, however, we can start from $b$ itself. The one
extra entry gives us common ground with the declaration.

## When can we substitute one record for another?

To see how far this example generalizes, we need a way to
distinguish the premises from everything they establish. We write
$C(A)$ for the *closure* of $A$, the premises together with every
affirmation and denial that follows under a fixed set of rules.
Since $b$ already follows from $A$, we have $C(A)=C(B)$.

For a witness with premises $X$, the table asks whether $b$ follows
from the premises the witness shares with each editor. We therefore
compare $C(A \cap X)$ with $C(B \cap X)$. When $X$ comes from the
1994 declaration, only the second set contains $b$. Knowing that
the two editors agree on every conclusion would have left us
unable to predict this difference.

Now suppose we **pool the evidence**. We can draw on a premise
that either text supplies, so the premises available to us form
a union. Why can we always substitute one editor’s list for the
other in a union? The [proof of the pooling law](../../agda/Presentations.agda#L28-L38)
begins by locating the enlarged set of premises between two
sets with the same closure.

$$
A \cup X \subseteq C(A) \cup X \subseteq C(A \cup X)
$$

The first inclusion holds because closure keeps every premise.
The second holds because a proof from $A$ remains a proof when
we add $X$.
Taking closure preserves both inclusions, and closing the right
side again adds nothing. The middle term must therefore have the
same closure as the first. We can replace $C(A)$ by $C(B)$ there
and use the same argument in reverse.

$$
C(A \cup X) = C(C(A) \cup X) = C(C(B) \cup X) = C(B \cup X)
$$

The pooling law holds for every witness. What can we say about
the more demanding comparison on shared premises? For a particular
witness $X$, we would like to know whether *any* two lists with
the same closure will still yield the same conclusions when we
keep only the premises each shares with $X$.

There is an [exact criterion](../../agda/Presentations.agda#L40-L80)
when every affirmation or denial can be granted directly and
each rule derives one claim from a list of premises. For each
rule whose conclusion belongs to $X$, the premises of that rule
that also belong to $X$ must suffice to prove the conclusion,
possibly by another route. The 1994 declaration fails this
condition for the birth rule. It supplies the conclusion and
neither premise, and no rule derives the birth from nothing.

To see why the condition is necessary, we can repeat the birth
example with any rule whose conclusion belongs to $X$. We take
the premises of the rule as our first list and add its conclusion
to form the second. The two lists have the same closure. After
intersection with $X$, the second still contains the conclusion.
For the two lists to remain equivalent, the first must therefore
prove the conclusion from the premises that survived.

For the converse, we can [work back through a proof](theory.md#when-is-a-particular-comparison-safe)
of a claim in $X$. At each step the criterion lets us replace the
last inference with a proof using only those of its premises that
belong to $X$. Repeating this argument on their original, shorter
proofs leaves only starting premises shared with $X$.

Now suppose $C(A)=C(B)$. Each premise in $B \cap X$ belongs
to $X$ and has a proof from $A$. By the argument above, it has
a proof from $A \cap X$. We can substitute these proofs wherever
the premises occur in a derivation from $B \cap X$. Exchanging
$A$ and $B$ gives the reverse inclusion, so
$C(A \cap X)=C(B \cap X)$.

## What information should we keep?

The examples suggest a general [criterion for recovering an answer](../../agda/Observations.agda#L93-L125)
from a summary. Whenever two admissible records give the same
summary, they must also give the same answer to our question.
If they do, we can use any record that fits the summary. If they
disagree, the summary alone cannot tell us which answer to give.

Which records count as admissible depends on how we think an
editor works. For example, the [parallel edition](../../sources/_editions/alternative.json)
allows us to vary the readings of [four documents](../../sources/_editions/passages.json)
independently. Suppose we want to know whether two senses of a
phrase could give identical answers throughout the collection.
If each document admits a reading on which the answers coincide,
independence [lets us choose those readings together](../../agda/Observations.agda#L67-L91).
An editor who uses one translation policy throughout might be
unable to combine those very same choices. The [study of observations](observations.md)
compares the two assumptions.

Even a description of the shape of an agreement can lose information.
In [one comparison across the collection](agreement-topology.md#when-one-triangle-replaces-another),
there is one independent loop of agreement on common grounds and
one on conclusions. Does the first loop survive when we allow each
writer a different proof? To answer that question we have to follow
the witnesses themselves from one diagram to the other.

[Mathematical studies](README.md) · [Historical introduction](first-reading.md) · [Guide to Casaubon](../README.md)
