# What can we recover from a summary?

Suppose we have a summary of a letter that lists everything the
writer can establish. Two editors agree on the list but disagree
about where the argument begins. One leaves the reader to infer
a claim from premises already on the page. The other records it
among the premises as well. Would it matter which account we used
in a comparison with another text?

The answer depends on what we mean by a comparison. If we want
to know what follows from the two texts taken together, either
account will do. If we want to know what the writers can establish
on premises they share, the choice can change our answer. A letter
of Cyril of Alexandria illustrates why.

## Who was born?

In his Second Letter to Nestorius, Cyril of Alexandria explains
why Mary can be called Mother of God. The [Greek excerpt](../../sources/catalog.json#L95-L109)
in the catalog tells us what he excludes. The divinity of the
Word, God’s Son, did not begin with Mary. On what grounds, then,
can Cyril say that Mary bore the Word?

In our [record of the letter at Ephesus in 431](../../sources/04-ephesus/case.json)
we draw two premises from the wider argument. Mary bore the child
in his humanity, and the child and the Word are the same person.
We can therefore [name the Word in place of the child](../../casaubon/corpus.py#L68-L69)
without changing the respect in which he was born. We conclude
that Mary bore the Word *in his humanity*.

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

The *No* in the table might suggest a disagreement about who
was born. Yet both witnesses support the Word’s human birth.
What the first editor shares with Chalcedon is an argument for
that conclusion. What the second editor shares with the declaration
of 1994 is the conclusion itself as a premise.

## When can we substitute one record for another?

To compare two records of a letter, we need to distinguish the
premises from everything they establish. For a set of premises
$A$, we write $C(A)$ for its *closure*, the premises together
with every affirmation and denial that follows under a fixed set
of rules.

Our record $A$ of Cyril of Alexandria’s Second Letter to Nestorius
identifies Mary’s child with the Word, God’s Son. From that
identity and the child’s human birth we infer that Mary bore
the Word in his humanity ($b$).
Adding $b$ to the premises gives a second record $B$ with the
same closure, $C(A)=C(B)$.

Can we use either record in a comparison with another text?
Let $X$ be that text’s premises. The premises it shares
with $A$ form the intersection $A \cap X$. To see whether the
choice of record matters, we compare $C(A \cap X)$ with
$C(B \cap X)$. The Catholic–Assyrian declaration of 1994 grants
$b$ directly but supplies neither premise of the inference.
With this choice of $X$, only the second closure contains $b$.

Now suppose we **pool the evidence**. We can draw on a premise
that either text supplies, so the premises available to us form
a union. The [pooling law](../../agda/Presentations.agda#L28-L38)
says that whenever $C(A)=C(B)$, we can substitute $B$ for $A$
in this union without changing what follows. To see why, we
first replace $A$ in the union by everything it establishes.

$$
A \cup X \subseteq C(A) \cup X \subseteq C(A \cup X)
$$

The first inclusion holds because closure keeps every premise.
The second holds because $X$ is still available and a proof from
$A$ remains a proof when we add $X$. Taking closure preserves both
inclusions. Closing the right side again adds nothing, since we
can substitute proofs from the original premises for any conclusions
we use as starting points. The middle term must therefore have the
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

For the converse, suppose the criterion holds. We can
[work back through a proof](theory.md#when-is-a-particular-comparison-safe)
from $A$ of any claim in $X$. If the claim was a starting premise,
it already belongs to $A \cap X$. If a rule supplied it, the
criterion gives us a proof using only those premises of the rule
that belong to $X$. Each had a shorter proof in the original
argument. Repeating the procedure on those shorter proofs leaves
only starting premises shared with $X$.

Now suppose $C(A)=C(B)$. Each premise in $B \cap X$ belongs
to $X$ and has a proof from $A$. By the argument above, it has
a proof from $A \cap X$. We can substitute these proofs wherever
the premises occur in a derivation from $B \cap X$. Exchanging
$A$ and $B$ gives the reverse inclusion, so
$C(A \cap X)=C(B \cap X)$.

## What information should we keep?

A summary that lists everything a writer can establish may leave
us unsure which premises two writers share. How can we tell
whether a summary preserves enough information for the question
we want to ask?

The [criterion for recovering an answer](../../agda/Observations.agda#L93-L125)
applies to any two records we admit as possible. Whenever they
give the same summary, they must give the same answer to our question.
If they do, we can use any record that fits the summary. If they
disagree, the summary alone cannot tell us which answer to give.

Which records count as admissible depends on how we think an
editor works. For example, the [parallel edition](../../sources/_editions/alternative.json)
allows us to vary the readings of [four documents](../../sources/_editions/passages.json)
independently. Suppose we want to know whether any document in
the collection distinguishes two senses of a disputed phrase.
Could the editor choose readings on which every document gives
the same answer for both senses? If each document admits a
reading on which the answers coincide,
independence [lets us choose those readings together](../../agda/Observations.agda#L67-L91).
An editor who uses one translation policy throughout might be
unable to combine those very same choices. The [study of observations](observations.md)
compares the two assumptions.

Even when we have settled on a reading of each document, we can
lose information about who agrees with whom. In
[one comparison across the collection](agreement-topology.md#when-one-triangle-replaces-another),
we join two witnesses when they agree on a claim. Three witnesses
can form a loop if each pair agrees on a different claim and no
one claim unites all three. When all three agree on a single
claim, we fill in the triangle.

When we require shared grounds, the diagram has one independent
loop. When we allow each writer a different proof of the same
conclusion, we again count one independent loop. Did the first
loop survive, or did one triangle fill in while another appeared?
The counts alone cannot tell us. We have to follow the witnesses
themselves from one diagram to the other.

[Mathematical studies](README.md) · [Historical introduction](first-reading.md) · [Guide to Casaubon](../README.md)
