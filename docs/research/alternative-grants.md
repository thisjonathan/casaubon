# How many ways can a document be reconstructed from its consequences?

[Investigations](README.md) · [Chalcedon](../studies/05-chalcedon.md) · [Executable check](../../tests/test_inquiry_alternative_grants.py)

Chalcedon describes Christ as *ἐν δύο φύσεσιν*, “in two natures”.
Suppose we lost the Definition and kept a reader’s answers to a
series of questions about it. The reader objected to “one nature”
when it meant exactly one. Could we recover **two**?

The [local mapping](../../sources/05-chalcedon/case.json) takes 14
premises from the Definition. It records the count of two and leaves
the reader to infer the objection to one. The inference depends on
what we count. The rule excludes rival counts of the same thing,
so two natures rule out both one nature and three natures. The
confession of one Son counts subjects and settles neither question
about natures.

What happens if we drop the count of two and draw the inferences
afresh? None of the other 13 premises gives a count of natures,
and none directly denies one or three. Under these rules we lose
both objections. Removing more premises cannot supply a missing
proof. So **the count of two is indispensable** if we must recover
the objection to one from the premises the editor took from the
Definition.

The same deletion leaves another answer intact. We read two of
the four adverbs in the
[final confession, `451`](../../sources/catalog.json#L156-L174),
*ἀσυγχύτως* and *ἀδιαιρέτως*, as excluding fusion and division.
Together with union, they still establish “one incarnate
nature” in the weak sense of the [dialogue language](../language.md).

An editor could instead record the objection itself. Which question
would distinguish that summary from one that retains the numeral?
Cyril’s account of suffering will show how even a summary that
preserves every answer can cost us a reason for giving it. We then
ask which questions would bring the indispensable premises to light.

## What did the reader preserve?

We call an affirmation or a denial (marked `!`) a *sign*. Either
requires evidence of its own. A sign we accept as a premise is a
*grant*. Starting with one fragment’s grants D, the
[rules](../../casaubon/corpus.py) add consequences until nothing more
follows. This whole set, including the grants, is the *closure* C.
One editor may select any subset of D. A second may select any
subset of C, promoting inferences to grants.

We ask each editor to recover first the whole closure, then just the
answers to [seven phrases](../../casaubon/dialogue.py#L34-L62).
Their 16 readings give thirteen distinct questions after repetitions.
We check both signs of each question independently. OPEN means
neither follows here. Since any selection from C can only lose
consequences, it suffices to recover the signs present among the 26
tested. Both phrases about natures ask about exactly one on their
numerical reading. The dialogue for Chalcedon goes further and
[asks about two](../../sources/05-chalcedon/dialogue.txt#L4) natures.

For the seven phrases alone, the second editor can omit the numeral
even in a shortest record. Here a speaker starts empty and gives
the part of one such record that concerns Christ’s natures. Granting
`united` (union without fusion or division) saves having to prove it,
but the rule runs only one way. To answer the question about fusion,
the speaker must still deny it separately.

```text
A + united
A - fusion
A - count(natures,one)
A read nature number
A ? one nature
A ? count(natures,two)
A ? united
```

With `use 451` in place of the first three moves the answers are
OPPOSED, SUPPORTED, SUPPORTED. Here they are OPPOSED, OPEN, SUPPORTED.
The middle question exposes the loss. Replacing the third move with
`A + count(natures,two)` restores that answer at the same cost.
Keeping only the third grant preserves the objection to one but leaves
even the last question OPEN. To answer **all** the phrases, both
three-grant versions also need the denial of divine suffering from
the Definition’s exclusions.

## When is a shortest record unavoidable?

A *shortest* record uses the fewest grants. A **least** basis
suffices on its own and is contained in every successful record.
It is therefore uniquely shortest. Must every grant in a uniquely
shortest record be indispensable?

For exact recovery, even the second editor must keep the numeral.
Suppose we remove only the count of two from C. We still have the
denials of one and three, but the rules that exclude rival counts
give us no way to infer a number by eliminating its rivals.

We call a sign in C a *root* if no rule concluding it has all its
premises in C. The count of two is one such root. Any proof from a
selection of C stays within C, so it cannot end in a rule giving
that count. The same holds for every root. Every exact record,
including D, must grant them all directly.

Why do the roots R suffice? The [acyclicity of the rules](../../casaubon/rulecheck.py)
lets us put every premise before its conclusion. Working through C
in that order, we already have each root, and every other sign has
a rule whose premises we have reached. A cycle could leave us waiting
for one of those premises to follow from the very conclusion we need.
With these acyclic rules, R is the least exact basis. In either
stock V (D or C), each remaining sign can stay or go independently,
giving $2^{|V|-|R|}$ exact records.

For the phrases alone, the count of two is a root we never ask
about, while the objection to one is an answer we can infer.
The denial of fusion is both a root and an answer. We call such
signs *observed roots*. Let T consist of all the observed signs
present in C, including those we infer.

**When the editor can draw on all of C, a least basis exists exactly
when the observed roots generate T.** Two records certainly work.
The editor can grant T directly or start from R and recover everything.
A least basis must therefore lie in their intersection, the observed
roots. Every successful record must grant those roots, since none can
be inferred. If they suffice, they are the least basis. If they fall
short, no least basis exists. With only D available, granting T
directly may be impossible, as we saw with the objection to one.

The [least support theorem](common-ground.md#when-does-agreement-survive-intersecting-grants-first)
asks whether the grants common to successful records still prove a
given sign. The same argument covers all of T together. Here R and T
identify the only possible least basis. Where the [omission study](grant-bundles.md)
assumes a single loss, we allow any number of withdrawals.

## Which alternatives survive?

Among 22 fragments, seven admit several *inclusion-minimal* records
for the phrases from C. No single grant can be dropped from such a
record. Parentheses give each one’s size, so a repeated smallest size
marks a tie for shortest in five of the seven rows. Totals include
redundant records. D/C/R counts direct grants, all consequences
including grants, and roots.

| Fragment | D/C/R | Exact from D | Phrases from D | Exact from C | Phrases from C |
| --- | --- | --- | --- | --- | --- |
| `431` | 9/14/9 | 1 | 64 (3) | 32 | 5120 (2, 3) |
| `Cyril12` | 2/2/1 | 2 | 3 (1, 1) | 2 | 3 (1, 1) |
| `Leo28` | 1/2/1 | 1 | 1 (1) | 2 | 3 (1, 1) |
| `451` | 14/21/14 | 1 | 512 (5) | 128 | 245760 (4, 4, 5, 5) |
| `553` | 15/25/14 | 2 | 256 (7) | 2048 | 1474560 (6, 6, 6, 6, 7, 7, 7, 7) |
| `681` | 10/18/10 | 1 | 256 (2) | 256 | 98304 (2, 2) |
| `2014` | 8/17/8 | 1 | 8 (5) | 512 | 10240 (4, 5) |

For the phrases, Chalcedon requires five grants from D. Besides
the count of two and the denial of divine suffering, we need union
and the denials of fusion and division for the only proof of
`united` from D. Each of the other nine grants can stay or go,
giving 512 records.

From C the two four-grant records differ over whether to count two
or simply deny one. Adding the question about two natures rules out
the latter. The surviving four-grant record is now **uniquely
shortest**. Yet the editor can replace `united` with `union` and
`!divided`, since the record already includes `!fusion`. The resulting
five-grant record needs both replacements to prove the weak sense
of the phrase. A least basis would have to fit inside both records.
The grants they share no longer establish that reading, so **there
is no least basis**.

The tie in the last column for [Cyril XII and Leo §V](../../sources/catalog.json#L126-L155)
depends on `cross`. Crucifixion in the flesh implies suffering in
the flesh, so either grant alone settles the question of suffering.
Only Cyril’s mapping grants both directly. Leo’s entry grants
crucifixion alone, so the tie requires promotion. Without `cross`,
crucifixion alone would fail for Cyril and Leo’s selected grant
would leave suffering open.

At [Constantinople II](../../sources/06-one-nature/case.json) we can
keep the count in anathemas 7–8 or just the objection to one.
Independently, we can keep crucifixion in anathema 10 or just
the suffering it implies. These two choices give four shortest
records from C for the phrases.

## Can the editor still omit suffering?

In [Anathema XII, `Cyril12`](../../sources/catalog.json#L126-L140),
both participles refer to the Word of God. Cyril repeats *σαρκὶ* in
*παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ*. We take the first clause
as grounds for affirming that the Word suffered in the flesh ($P$)
even if we set aside his crucifixion in the flesh ($K$).

Each dialogue starts without documents, commitments, or chosen readings.
Here `human` takes “in the flesh” to mean in his humanity.

```text
A + suffered(word,human)
A + crucified(word,human)
A ? suffered(word,human)
```

```text
A + crucified(word,human)
A ? suffered(word,human)
```

Both answer SUPPORTED. Adding `A - suffered(word,human)` before
each question gives BOTH in each dialogue, since the denial leaves
the proof by `cross` intact. The [pooling theorem](theory.md#which-distinctions-between-presentations-matter-under-which-operations)
guarantees agreement under any common addition to equal closures.

If we withdraw crucifixion instead, the full record still answers
SUPPORTED, while the summary answers OPEN. Intersecting each record
with a set that retains $P$ but excludes $K$ leaves only the full
record with grounds for suffering. This is how `cross` fails the
[comparison test](theory.md#when-is-a-particular-comparison-safe).

Does it matter whether the editor shortens the record before or
after the reader sets aside crucifixion? If the editor always cuts
$P$, the two deletions commute. Either order removes both grants.
Yet once $K$ is gone, the cut destroys the only proof of suffering.

An editor who cuts $P$ only when $K$ is present always preserves
the conclusions available at the time of editing. Now order matters.
Shortening first leaves nothing after withdrawal, whereas withdrawing
first spares $P$. Asking only about crucifixion would miss the
difference, since both orders leave it open.

To state the test, write $A$ for the grants, $T$ for the edit,
$I$ for the intervention on either record, and $C$ for the operation
of taking closure. It includes its inputs and permits substitution
of proofs, so $X\subseteq C(Y)$ implies $C(X)\subseteq C(Y)$.
Suppose the edit still preserves closure **after** the intervention,
$C(T(I(A)))=C(I(A))$. Then

$$
C(I(T(A)))=C(I(A))
\quad\Longleftrightarrow\quad
C(I(T(A)))=C(T(I(A))).
$$

On the left, the summary and original agree after intervention.
On the right, editing first and editing last agree. The hypothesis
makes these tests equivalent by substitution. Each order need only
prove the other’s premises, since substitution extends those proofs
to all consequences and closure includes its inputs. In particular,
under the hypothesis, identical grants in both orders guarantee
agreement on every observation of closure. Distinguishing a direct
grant from an inference requires more information.
The [proof in Agda](../../agda/Sensitivity.agda) gives both directions
in `Intervention.Law` and the failure in `Withdrawal`.

Suppose we replace the crucifixion line in both dialogues with
`A + sameperson(child,word)` and `A + suffered(child,human)`.
We borrow these grants from [Cyril’s second letter, `431`](../../sources/04-ephesus/case.json#L8-L18),
the identity from the account of union and birth and the child’s
suffering from §2. Both records yield exactly those grants and,
by `passion`, $P$. If we substitute only the child’s suffering,
the full record alone supports $P$. Both substitutions commute
with deleting $P$ because neither touches its direct grant. Only
the first leaves a proof to justify the cut. Neither establishes
that the anathema mentions Mary’s child.

The original withdrawal assumes that each clause of the required
confession can stand alone. A reader who insists on accepting or
withholding the confession as a whole would reject the surviving
clause as independent evidence.
An argument in which Cyril invoked the first clause alone would
bear on that objection. The [local excerpt and mapping](../../sources/04-ephesus/README.md#god-suffered)
give no such example. Nor does the resemblance of the summary to
`Leo28` decide it. The [question about Leo’s *dicitur*](agreement-topology.md#what-would-we-have-to-read-differently)
is whether the verb licenses an attribution or merely reports one.

## How much more must the reader ask?

Asking whether Chalcedon counts two natures forces the numeral
back into the record. To recover `united` from observed roots
as well, we need questions about union and division. The phrases
already test fusion.

Across the 22 fragments these three questions and three more form
the unique smallest supplement that restores a **least** basis from
C, counting an atomic question and its reversal once. Cyril XII
requires a question about the Word’s crucifixion in the flesh.
In [Cyril’s second letter](../../sources/04-ephesus/case.json#L4-L23)
the proof turns on whether the child suffered in his humanity and
whether he is the Word.

Each of the six questions brings a root into view. Even all the
other roots of the indicated fragment together leave a phrase sign
unproved. Asking about an inference cannot make that missing root
an observed one. With all six asked, the observed roots suffice
in every fragment. We can thus recover a least basis for the enlarged
answers while still missing the editor’s decision to record both
participles in Cyril XII.

The [enumeration of records](../../tests/test_inquiry_alternative_grants.py) groups signs
joined by any rule applicable in C. No rule can carry information
between groups, so independent counts multiply. It exhausts every
subset in each group (at most seven signs), then checks the minimal
records independently by combining one [support](../../casaubon/theory.py)
per required sign and discarding strict supersets. Inclusion-exclusion
over their supersets checks the totals. These counts keep
each voice separate and all rules fixed. They concern signed answers,
without pooling, proof provenance, or a claim about historical assent.
The local catalog and case notes supply the readings. The linked
[Greek edition](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
and other external editions were not consulted.

```sh
python3.12 -B -m unittest tests.test_inquiry_alternative_grants tests.test_warrant_same_policy
```
