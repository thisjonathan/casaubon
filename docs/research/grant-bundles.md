# Which premise has gone missing from Cyril’s argument?

[Investigations](README.md) · [Ephesus](../studies/04-ephesus.md) · [Executable check](../../tests/test_inquiry_grant_bundles.py)

In his second letter to Nestorius, Cyril of Alexandria calls Mary
*Theotokos*, Mother of God. Yet at the close of the letter, in the
very passage where he explains the title, Cyril denies that the
divinity of the Word, the Son of God, took its beginning from Mary.
The [indexed Greek excerpt and local gloss](../../sources/catalog.json#L95-L109)
at `cyril-birth` give τὴν ἀρχὴν τοῦ εἶναι this force.

On what grounds, then, can Cyril call her Mother of God? The
[editor of the argument](../../sources/README.md#where-the-interpretation-enters)
leaves the title to be proved from the wider letter. On this
reading, the child born of Mary as a human being is the Word.
We can therefore name the Word as the one born without changing
the respect in which he was born. Mary bore him in his humanity.
Naming the Word tells us whom Mary bore, but to call her Mother
of God we need the further premise **that the Word is God**.

Suppose a reader loses exactly one premise of this reconstruction.
The reader can still establish that Mary bore the Word in his
humanity but can no longer establish the title. **What have we lost
between the birth and the title?** The only way to establish the
Word’s human birth here is to start from the child’s birth and
identify him with the Word. Both premises must have survived.
That leaves just the premise about the Word’s divinity.

Since Cyril himself uses the title, an editor might also record
it directly. Before any loss every question gets the same answer
either way. But if we can still call Mary Mother of God after
losing the premise about the Word’s divinity, how will we know
it is missing? We first compare the two conventions in a dialogue
that asks about both the birth and the title. Then we ask how to
find the missing premise when our only clues come from the
account of suffering.

## What did the reader keep?

A *grant* is a premise the editor takes directly from a passage.
In each trial we remove one of the nine grants in the
[case mapping](../../sources/04-ephesus/case.json#L4-L23) of Cyril’s
letter (`431`). When the editor also grants the title, we keep that
extra grant through all nine omissions. The reader knows which
convention we are using and sees only the answers after the loss.
We draw on neither Nestorius’s reply nor the later declaration.

The indexed clause supplies only the denial marked O below.
For the wider letter we rely on the mapping and the
[case notes](../../sources/04-ephesus/README.md), which locate the
discussion of suffering in §2. The links to
[Early Church Texts](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and the [Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm)
identify the editions, neither consulted here. An initial `!` marks
a denial.

| Passage | Direct grants in the registered reading |
| --- | --- |
| Union and birth | I `sameperson(child,word)`, G `god(word)`, B `born(child,mary,human)`, D `!born(word,mary,divine)`, O `!originates(mary,divine)`, U `union` |
| Suffering | S `suffered(child,human)`, F `!suffered(word,divine)` |
| One Son | C `count(subjects,one)` |

D denies that Mary bore the Word in his divinity, while O denies
that she gave divinity its beginning. Neither denial serves as a
premise in the [rules](../../casaubon/corpus.py#L68-L77) for the
title. Only I and B together let us infer the Word’s human birth
from Mary, `born(word,mary,human)`. That birth together with G
warrants `theotokos(mary)`.

We need I again in the account of suffering. The editor attributes
suffering to the child (S). Only by identifying him with the Word
can we say that the Word suffered in the flesh, `suffered(word,human)`.
A surviving proof of the Word’s suffering thus tells us that we
kept the identification we needed at the birth.

The **dialogue record** keeps six judgments of speaker C, the
reader of Cyril’s letter in [case 04](../../sources/04-ephesus/dialogue.txt).
Before any loss, the letter supports the denial F, the Word’s
human birth, the title, and his human suffering. It opposes the
claims that Mary gave divinity its beginning and bore the Word in
his divinity. As in the [rule study](minimal-rule-set.md), we ask
again about each conclusion even if the original inference now
fails. A report naming missing premises would give extra clues.
Neither an ambiguous question nor a type error yields a verdict.

What could we still learn if we heard nothing about the birth
or the title? The **phrase record** covers all sixteen readings
of the seven [registered phrases](../../casaubon/dialogue.py#L53-L62).
The two phrases about nature repeat three questions, leaving
thirteen distinct claims. Only “God suffered” gets a settled
answer before the loss, SUPPORTED in the flesh and OPPOSED in
divinity. In both readings the dialogue takes *God* as a name for
the Word and asks whether he suffered in the specified respect.
Neither answer requires the separate premise that the Word is God (G).

Removing I or S leaves the first reading OPEN, while removing F
leaves the second OPEN. OPEN means that neither the claim nor its
denial follows from this fragment under these rules. The other six
omissions, including G, leave every phrase answer unchanged.

## How much does the title reveal?

Suppose the editor leaves the title to be inferred and the dialogue
now gives OPEN for the title. If the Word’s human birth is still
SUPPORTED, G is missing, as in our opening example. But if the birth
too is OPEN, how can we tell whether we lost the child’s birth (B)
or his identity with the Word (I)?

Here §2 helps us read the account of the birth. If we can still
attribute suffering in the flesh to the Word, the identification I
survives, so B must be missing. If both birth and suffering are
OPEN, only the loss of I can explain both gaps with a single
omission.

The dialogue thus distinguishes all three ways the argument for
the title can fail. But some omissions leave every dialogue answer
unchanged. How many more questions do we need to tell them apart?

In the table we group letters together when the corresponding
omissions give identical answers throughout a record. A **fixed**
list of extra questions must work for all nine omissions, whichever
answers the record gives us. An **adaptive** reader sees the record
first and chooses each further question in light of previous answers.
We count only extra questions and, for the adaptive reader, take
the longest route. The table gives the minimum in each case and
the number of shortest fixed lists, ignoring order.

| Title | Record | Classes | Fixed minimum | Minimum lists (unordered) | Adaptive minimum |
| --- | --- | --- | ---: | ---: | ---: |
| Inferred | Phrases | BCDGOU / F / IS | 5 | 43 | 4 |
| Inferred | Dialogue | B / CU / D / F / G / I / O / S | 1 | 4 | 1 |
| Direct | Phrases | BCDGOU / F / IS | 5 | 13 | 5 |
| Direct | Dialogue | B / CGU / D / F / I / O / S | 2 | 7 | 2 |

With the title inferred, the dialogue singles out each of I, B,
and G. The three denials D, O, and F each have their own question.
Losing S alone leaves the birth intact while costing us the Word’s
suffering in the flesh. That leaves just two omissions we cannot
tell apart. Neither the count of one subject (C) nor the union (U)
enters any of the six answers.

Asking about the union settles which of the two we lost.
The count of one excludes both two and three, so losing C changes
all three answers about the number of subjects. Any of those three
questions works just as well as asking about the union.

When we grant the title directly, losing I or B still costs us the
Word’s human birth. Losing G now leaves the title intact as well as
the birth. Since no other dialogue answer depends on G, its loss
looks just like the loss of C or U. Only questions about the Word’s
divinity, the union, or the count separate G, U, and C. Each isolates
one omission, so we need two topics. We can ask about divinity and
union or combine either with any of the three counts. That gives
us seven lists.

The phrase record leaves the same omissions tied under both
conventions because it asks about neither the birth nor the title.
We can now use the birth to resolve a doubt about suffering, just
as we used suffering to resolve a doubt about the birth. If only
the Word’s suffering in the flesh becomes OPEN, we have lost I
or S. Of the two omissions, only the loss of I also costs us the
Word’s human birth.

The harder case is the group of six omissions that leave every
phrase answer unchanged. We can still attribute suffering to the
Word in the flesh, so we know I survives. Of the three premises
for the title, only B and G are still in doubt. Asking about the
inferred title now tests **both B and G** at once.

If the title is OPEN, we ask next whether Mary bore the Word in
his humanity. A surviving birth points to G and a lost birth to B.
If the title is SUPPORTED, we can rule out both B and G. Asking
about any three of C, D, O, and U then settles which of the four
is missing by elimination.
Even the longer route takes only four questions including the title.
With a direct grant the title is SUPPORTED in all six cases, so
its answer can no longer tell us which route to take.

## Why the savings have a limit

A fixed list must cover both routes through the six omissions.
Could another question do as much work as the inferred title?
To find out, we need to know which answers each omission changes.

An affirmation or denial we had at the outset disappears exactly
when **every proof of it uses the missing grant**. Any proof
avoiding the grant survives, and deletion cannot create a proof.
Here no claim initially has both signs, so every change is to
OPEN. A signed denial is evidence in its own right. A constructive
proof that no derivation exists is a separate matter.

At `431` the only conclusions beyond the nine grants are the
Word’s human birth, his suffering in the flesh, the title, and
the two excluded subject counts. Among the six tied omissions,
the Word’s human birth tests B alone, his suffering never changes,
and either excluded count tests C alone. Asking about a grant tells
us only whether we lost that grant. Only the inferred title can
separate a pair from the rest. Granting it directly leaves us
testing one candidate at a time.

How much can we save with a single question about a pair?
Suppose more generally that k ≥ 4 omissions are tied. Each can be
tested individually and the only other available split isolates
one particular pair. A fixed list needs **k − 1** questions.
Testing all but one candidate suffices by elimination. Any shorter
list of individual tests leaves at least two candidates untested.
If we include the question about the pair, we still need one
question to separate its members. The other k − 2 candidates all
give the same answer to both questions, so we need at least k − 3
individual tests for them. That brings us back to k − 1.

An adaptive reader can ask about the pair first and pursue only
the relevant branch, taking 1 + max(1, k − 3) = **k − 2** questions
at worst. To see why we cannot do better, suppose we learn for
free that one specified member of the pair is ruled out. Asking
about the pair now tests only its other member. With k − 1
candidates left and only individual tests, each answer could
eliminate just one candidate. Even with that advantage we need
k − 2 questions in the worst case. Without a question about the
pair to begin with, even adaptation takes k − 1.

For our six candidates this gives a minimum of five questions
on a fixed list. But the same list must also distinguish I from S
when the phrase record leaves the Word’s human suffering OPEN.
Can five questions do both jobs?

One such list asks about the Word’s human birth, G, D, O, and U.
The birth tests B among the six and also separates I from S.
Every minimum list without the title needs that question. The
only other ways left to separate I from S are to ask directly
about I or S, and either would use up a question without telling
us anything about the six. We must then test four of G, D, O, U,
and C. There is one way to omit C and twelve ways to include it,
since we can leave out any of the other four and ask about any
of three counts.

That accounts for the 13 lists available under either convention.
The inferred title also separates I from S, since losing I costs
us the title while losing S leaves it intact. A list that includes
the title can distinguish B from G in three ways. We can ask about
the Word’s divinity or about the human birth with either the child
or the Word as subject. Testing three of C, D, O, and U gives
1 + 3 × 3 choices by the same reasoning. The 30 additional lists
bring the total to 43.

Why insist on separating every omission if we care only about
recovering the answers? By the [selection criterion](../../agda/Manifestation.agda)
of `ContextRestriction.criterion`, a selection preserves every answer
exactly when agreement on it forces agreement everywhere. Here the
omissions are the origins and the questions are the contexts. Each
of the nine grants can itself be queried and has no replacement
proof. Two different omissions therefore give different answers
at least when we ask about the grant missing in the first case
and present in the second.

The [study of minimal questions](minimal-questions.md) varies the
witness to recover a reading. Here we keep Cyril’s letter fixed.
A direct grant can preserve the title even when its grounds are
lost. When we infer the title, we can work back to those grounds.
If the answers about suffering survive but the inferred title fails,
we know the child’s identity with the Word survived. One question
now suffices. Can we still say that Mary bore the Word in his
humanity? If so, we have lost the premise that the Word is God.
If not, we have lost the premise that Mary bore the child in his
humanity. Neither convention alters Cyril’s denial about the origin
of divinity.

## Offline check

For each affirmation and denial the
[test](../../tests/test_inquiry_grant_bundles.py) works backwards
to find the grants common to every proof. It compares the losses
this predicts with those found by applying the same rules forwards
to the remaining grants. It checks all 436 ground atoms, covering
872 signed questions since reversing a question swaps its two
evidence bits. Lists count each atom once.

After discarding constant and already recorded questions, the test
checks fixed lists in order of increasing size, finishing with all
lists of the first successful size. For the adaptive minimum it
tries every question that splits the remaining candidates into
two nonempty groups. At each step it chooses the question that
minimizes the depth of the longer branch.

The results concern truthful verdicts under one omission. They do
not cover whole passage losses or changing the rules. The
[Agda sessions](../../agda/Sessions.agda#L366-L438) check the original
emitted contexts. The omission trials and decision costs are Python
calculations.

```sh
python3.12 -B -m unittest tests.test_inquiry_grant_bundles
```
