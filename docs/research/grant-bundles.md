# Which premise has gone missing from Cyril’s argument?

[Investigations](README.md) · [Ephesus](../studies/04-ephesus.md) · [Executable check](../../tests/test_inquiry_grant_bundles.py)

In his second letter to Nestorius, Cyril of Alexandria calls Mary
*Theotokos*, Mother of God. Yet in explaining the title at the
letter’s close he denies that the Word, the Son of God, owes his
divinity to her.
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

Now suppose exactly one premise goes missing and we can still
establish that Mary bore the Word in his humanity, but no longer
that she is Mother of God. **What have we lost between the birth
and the title?** The only way to establish the Word’s human birth
here is to start from the child’s birth and identify him with the
Word. Both premises must have survived. That leaves just the
premise about the Word’s divinity.

Since Cyril himself uses the title, an editor might also record
it directly. Before any loss every question gets the same answer
either way. We can see what difference the choice makes by removing
each premise in turn. First we try to recover it from a dialogue
that asks about both the birth and the title. Then we see how much
we can recover when the only clue comes from the account of suffering.

## What did the reader keep?

A *grant* is a premise the editor takes directly from a passage.
The nine grants below come from the [case mapping](../../sources/04-ephesus/case.json#L4-L23)
of Cyril’s letter (`431`) alone. The indexed clause supplies only O.
The [case notes](../../sources/04-ephesus/README.md) locate suffering
in §2. [Early Church Texts](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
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
suffering to the child (S), so only by identifying him with the Word can we
say that the Word suffered in the flesh, `suffered(word,human)`.
An answer about suffering can therefore tell us whether we kept
the identification that allowed us to name the Word at the birth.

We give the reader only the answers after the loss and say which
convention the editor adopted. Under both conventions we remove
one of the same nine grants. When the editor also grants the title,
we keep that extra grant through all nine omissions. Neither trial
draws on Nestorius’s reply or the later declaration.

The **dialogue record** keeps six judgments of speaker C in
[case 04](../../sources/04-ephesus/dialogue.txt). Before any loss,
the letter supports the denial F, the Word’s human birth, the title,
and his human suffering. It opposes the claims that Mary gave
divinity its beginning and bore the Word in his divinity. As in the
[rule study](minimal-rule-set.md), we ask again about each conclusion
even if the original inference now fails. A report naming missing
premises would give extra clues. Neither an ambiguous question nor
a type error yields a verdict.

The **phrase record** covers all sixteen readings of the seven
[registered phrases](../../casaubon/dialogue.py#L53-L62). The two
nature phrases repeat three questions, leaving thirteen distinct
claims. Only “God suffered” gets a settled answer before the loss,
SUPPORTED in the flesh and OPPOSED in divinity. In both readings
the dialogue takes *God* as a name for the Word and asks whether
he suffered in the specified respect. Neither answer requires the
separate premise that the Word is God (G).

Removing I or S leaves the first reading OPEN, while removing F
leaves the second OPEN. The other six omissions, including G, change
nothing in this record. OPEN means that neither the claim nor its
denial follows from this fragment under these rules.

## How much does the title reveal?

When the inferred title is OPEN, the dialogue lets us locate the
break in the argument. If the Word’s human birth is still SUPPORTED,
G is missing, as in our opening example. If the birth too is
OPEN, either I or B is missing. Here §2 helps us read the account
of the birth. If we can still attribute suffering to the Word, the
identification I survives, so B must be missing. If both birth and
suffering are OPEN, only the loss of I can explain both gaps with
a single omission.

The dialogue thus distinguishes all three ways the argument for
the title can fail. To see what remains to be settled, we group
the letters in the table wherever the omissions give identical
answers throughout a record. A **fixed** list of extra questions
must distinguish all nine omissions with the help of that record.
An **adaptive** reader sees the record first and chooses each
further question in light of previous answers. Both costs count
only extra questions, taking the longest route for adaptation.

| Title | Record | Classes | Fixed minimum | Minimum lists (unordered) | Adaptive minimum |
| --- | --- | --- | ---: | ---: | ---: |
| Inferred | Phrases | BCDGOU / F / IS | 5 | 43 | 4 |
| Inferred | Dialogue | B / CU / D / F / G / I / O / S | 1 | 4 | 1 |
| Direct | Phrases | BCDGOU / F / IS | 5 | 13 | 5 |
| Direct | Dialogue | B / CGU / D / F / I / O / S | 2 | 7 | 2 |

With the title inferred, only two losses look alike in the dialogue,
the count of one subject (C) and the union (U). Asking about the
union settles it, as does any of the three subject counts, since one
excludes both two and three.

When we grant the title directly, losing I or B still costs us the
Word’s human birth. Losing G now leaves the title intact as well as
the birth. Since no other dialogue answer depends on G, its loss
looks just like the loss of C or U. Only questions about the Word’s
divinity, union, or the count separate G, U, and C. Each isolates
one omission, so any two topics suffice.

The phrase record asks about neither the birth nor the title, so
the same groups remain tied under both conventions. If only the
Word’s suffering in the flesh becomes OPEN, we can distinguish I
from S by asking about his human birth. Of the two omissions,
only the loss of I also costs us the birth.

The harder case is the group of six omissions that leave every
phrase answer unchanged. We can still attribute suffering to the
Word, so we know I survives. Now asking about the inferred title
tests **both B and G** at once. If the title is OPEN, we ask next
whether Mary bore the Word in his humanity. A surviving birth
points to G and a lost birth to B. If the title is SUPPORTED,
we can rule out both B and G. Asking about any three of C, D, O,
and U then settles which of the four is missing by elimination.
Even the longer route takes only four questions including the title.
With a direct grant the title is SUPPORTED in all six cases, so
its answer can no longer tell us which route to take.

## Why the savings have a limit

A fixed list must cover both routes through the six omissions.
Could another question do as much work as the inferred title?
An affirmation or denial we had at the outset disappears
exactly when **every proof of it uses the missing grant**. Any proof
avoiding the grant survives, and deletion cannot create a proof.
Here no claim initially has both signs, so every change is to
OPEN. A signed denial is evidence in its own right. A constructive
proof that no derivation exists is a separate matter.

At `431` the only consequences beyond the nine grants are the three
inferences above and the two excluded subject counts. Among the six
tied omissions, the Word’s human birth tests B alone. Only the
inferred title can separate a pair from the rest. Granting it
directly leaves us testing one candidate at a time.

Suppose more generally that k ≥ 4 omissions are tied. Each can be
tested individually and the only other available split isolates
one particular pair. A fixed list needs **k − 1** questions.
Testing all but one candidate suffices by elimination. Any shorter
list of individual tests leaves at least two candidates untested.
Including the pair costs one question, another to separate its
members, and at least k − 3 to distinguish the remaining candidates.

An adaptive reader can ask about the pair first and pursue only
the relevant branch, taking 1 + max(1, k − 3) = **k − 2** questions
at worst. Even if told in advance that one specified member of the
pair is ruled out, the reader would face k − 1 candidates with only
individual tests. Each answer could eliminate just one, which gives
the matching lower bound. Without the pair even adaptation takes k − 1.

For the six candidates, one list of five asks about the Word’s
human birth, G, D, O, and U. The birth also separates I from S.
Every minimum list without the title needs that question, since
asking directly about I or S would tell us nothing about the six.
We must then test four of G, D, O, U, and C. There is one way to
omit C and twelve ways to include it, since we can leave out any
of the other four and ask about any of three counts.

That accounts for the 13 lists available under either convention.
The inferred title also separates I from S, so lists using it have
three ways to distinguish B from G. We can ask about the Word’s
divinity or about the human birth with either the child or the Word
as subject. Testing three of C, D, O, and U gives 1 + 3 × 3 choices
by the same reasoning. The 30 additional lists bring the total to 43.

Why insist on separating every omission? By the [selection criterion](../../agda/Manifestation.agda)
of `ContextRestriction.criterion`, a selection preserves every answer
exactly when agreement on it forces agreement everywhere. Here the
omissions are the origins and the questions are the contexts. Each
grant can itself be queried and has no replacement proof, so any
two omissions differ on at least one answer.

The [study of minimal questions](minimal-questions.md) varies the
witness to recover a reading. With Cyril’s letter fixed, we can
work back from the title to its grounds. If the answers about suffering
survive but the inferred title fails, one question now suffices.
Can we still say that Mary bore the Word in his humanity? If so,
we have lost the premise that the Word is God.
Neither convention alters Cyril’s denial about the origin of divinity.

## Offline check

The [test](../../tests/test_inquiry_grant_bundles.py) compares forward
closure with the intersection of necessary premises over alternative
proofs. It checks all 436 ground atoms, covering 872 signed questions
since reversing a question swaps its two evidence bits. Lists count
each atom once. After discarding constant and already recorded
questions, it exhausts each list size through the first successful
size and minimizes worst depth over all proper splits recursively.
The results concern truthful verdicts under one omission. They do
not cover whole passage losses or changing the rules. The
[Agda sessions](../../agda/Sessions.agda#L366-L438) check the original
emitted contexts. The omission trials and decision costs are Python
calculations.

```sh
python3.12 -B -m unittest tests.test_inquiry_grant_bundles
```
