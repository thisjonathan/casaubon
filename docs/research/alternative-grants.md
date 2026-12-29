# How many ways can a document be reconstructed from its consequences?

[Investigations](README.md) · [Chalcedon](../studies/05-chalcedon.md) · [Executable check](../../tests/test_inquiry_alternative_grants.py)

Chalcedon says *ἐν δύο φύσεσιν*. Suppose all that survived of a
reader’s account of the Definition was a series of answers, including
an objection to counting exactly one nature. Could we recover the
reader’s affirmation of **two**? Even the shortest reconstruction
can omit the numeral that stands in the Greek.

The [catalog entry for `451`](../../sources/catalog.json#L156-L174)
gives the final confession with its four adverbs and glosses the
opening words as “in two natures”. The [local mapping](../../sources/05-chalcedon/case.json)
takes the count and the exclusions separately. Of the four adverbs,
*ἀσυγχύτως* and *ἀδιαιρέτως* supply denials of fusion and division.
Together with union these establish the weak sense of “one incarnate
nature” used in the [dialogue language](../language.md).
The count plays no part in that proof. It rules out both one and
three on the same axis. Only the objection to one appears among the
registered readings of “one nature”.

## What did the reader preserve?

A grant is a signed claim taken as a premise. Its denial, marked
`!`, needs evidence of its own. Starting with one fragment’s grants
D, the [rules](../../casaubon/corpus.py) add consequences until no
further sign follows. Call the resulting set C. A reconstruction may
keep any subset of D, or, in a second trial, enter any subset of C
as premises. The second editor can record an inference as a grant.
Neither editor may introduce a sign from outside C.

First we require the entire closure C back. Then we keep only the
answers to the [seven phrases](../../casaubon/dialogue.py#L34-L62)
under all 16 readings, thirteen distinct questions after repetitions.
For each we retain both signs independently. OPEN means neither
follows here. Since removing premises can only lose signs, it suffices
to recover the signs present among the 26 tested. This record omits
some explicit questions in the dialogues, including the
[question about two natures](../../sources/05-chalcedon/dialogue.txt#L4).

Here is the part of one shortest reconstruction that concerns the
natures at Chalcedon, entered by a single speaker starting empty.
The middle question tests what was lost.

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
Replacing the third move with `A + count(natures,two)` restores the
middle answer at the same cost. Both records also need the denial
of divine suffering, supplied separately in the Definition’s exclusions,
to answer **all** the phrases. The trial above isolates the nature
questions. With just the third grant even the last answer becomes OPEN,
although the objection to one survives.

## When is a shortest record unavoidable?

A **least** basis is contained in every successful record. It is
therefore uniquely shortest. The converse would let us read necessity
off a single winning reconstruction. Chalcedon supplies a test.

Call a sign in C a root if no rule concluding it has all its premises
in C. Every root must be granted to recover C, so it already belongs
to D. Conversely, in prerequisite order each nonroot follows from
earlier signs by an applicable rule. This uses [acyclicity](../../casaubon/rulecheck.py).
Thus the roots R form the least exact basis in either stock V.
Every superset within V works, giving exactly $2^{|V|-|R|}$
records. Even exact recovery cannot tell us which redundant grants
the editor wrote down.

For a partial record let T be the observed signs present in C.
When all of C is available, **a least basis exists exactly when the
observed roots generate T**. Indeed T itself works, as does R, so a
least basis must lie in their intersection. Every successful record
must contain that intersection because no omitted root can be inferred.
This proves both directions. With only D available, T itself may be
illegal, and the necessity argument breaks down.

The [least support theorem](common-ground.md#when-does-agreement-survive-intersecting-grants-first)
relates recovery under intersection to a least support for one sign.
Its reasoning applies also to the joint requirement of proving T.
The extra step here identifies the only possible least set from the
questions alone once C is fixed. Unlike the [omission study](grant-bundles.md),
we allow any number of withdrawals and ask which further questions
can force a least set even when conclusions can be promoted.

## Which alternatives survive?

Of 22 fragments, seven have more than one inclusion-minimal record
for the phrases in the larger stock. Five of those seven have a tie
for shortest. Each result counts successful subsets, including
redundant ones. Parentheses give the sizes of
**all** records from which no single grant can be dropped, once per
record. The three sizes at left count grants, consequences including
grants, and roots.

| Fragment | D/C/R | Exact from D | Phrases from D | Exact from C | Phrases from C |
| --- | --- | --- | --- | --- | --- |
| `431` | 9/14/9 | 1 | 64 (3) | 32 | 5120 (2, 3) |
| `Cyril12` | 2/2/1 | 2 | 3 (1, 1) | 2 | 3 (1, 1) |
| `Leo28` | 1/2/1 | 1 | 1 (1) | 2 | 3 (1, 1) |
| `451` | 14/21/14 | 1 | 512 (5) | 128 | 245760 (4, 4, 5, 5) |
| `553` | 15/25/14 | 2 | 256 (7) | 2048 | 1474560 (6, 6, 6, 6, 7, 7, 7, 7) |
| `681` | 10/18/10 | 1 | 256 (2) | 256 | 98304 (2, 2) |
| `2014` | 8/17/8 | 1 | 8 (5) | 512 | 10240 (4, 5) |

The identical last entries for [Cyril XII and Leo §V](../../sources/catalog.json#L126-L155)
conceal a difference in voice. The editor gives Cyril both suffering
and crucifixion in the flesh. Either suffices because the rule
`cross` infers suffering from crucifixion. Leo’s entry supplies only
crucifixion, so the tie appears there only after promotion. Cyril XII
alone has a tie among direct grants. With `cross` withheld, crucifixion
alone would fail for Cyril and Leo’s selected grant would no longer
settle suffering.

Why does Chalcedon admit 512 records even using direct grants alone?
The count, union, the denials of fusion and division, and the denial
of divine suffering are indispensable. Each of the other nine grants
may stay or go. Once consequences are allowed, asking about two natures
in addition to the phrases forces the positive count again.
The shortest record is now unique, yet the grant `united` can still
be replaced by `union` and `!divided`, since `!fusion` is needed anyway.
That longer record cannot lose either premise. At [Constantinople II](../../sources/06-one-nature/case.json)
the count in anathemas 7–8 admits the same two choices before the
extra question. Anathema 10 adds the independent choice between
crucifixion and its consequence. Hence four shortest records.

## Can the editor still omit suffering?

In [Anathema XII, `Cyril12`](../../sources/catalog.json#L126-L140),
both participles refer to the Word of God. Cyril repeats *σαρκὶ* in
*παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ*. The repetition gives a
reader grounds for attributing suffering in the flesh ($P$) to the
Word even if the reader brackets the clause about crucifixion ($K$).
An editor who records only $K$ can recover $P$ by `cross`. Can a
later reader still bracket the same clause in that summary?

Here are the full record and the summary as separate dialogues.
Each starts with no documents, commitments or chosen readings.
The formulas specify the human respect directly.

```text
A + suffered(word,human)
A + crucified(word,human)
A ? suffered(word,human)
```

```text
A + crucified(word,human)
A ? suffered(word,human)
```

Both answers are SUPPORTED. Even inserting `A - suffered(word,human)`
before each question gives the same answer in both dialogues, BOTH.
The minus sign adds a denial. Since crucifixion remains available,
the summary still supplies the affirmation. To bracket crucifixion,
delete the line granting it from each original dialogue. The first
reader still answers SUPPORTED, while the second has only the question
and answers OPEN. Neither sign follows in that empty fragment.

The [pooling theorem](theory.md#which-distinctions-between-presentations-matter-under-which-operations)
already guarantees agreement when both readers add the same denial.
Withdrawal is an intersection with the signs the reader retains, and
`cross` fails the [comparison test](theory.md#when-is-a-particular-comparison-safe)
when the reader retains $P$ and excludes $K$. That test asks about
**every** pair of equivalent records. For a particular editorial
practice we can locate the failure more precisely.

Write $A$ for the original grants, $T$ for the change of presentation
and $I$ for the same intervention on either record. Fix a closure $C$
that includes its inputs and permits substitution of proofs, so
$X\subseteq C(Y)$ implies $C(X)\subseteq C(Y)$. Suppose the editor
can still justify the change **after** the intervention, meaning
$C(T(I(A)))=C(I(A))$. Then

$$
C(I(T(A)))=C(I(A))
\quad\Longleftrightarrow\quad
C(I(T(A)))=C(T(I(A))).
$$

Indeed the hypothesis lets us substitute one right-hand side for
the other. To check the second equality we need only derive each
order’s premises from the other’s. Substitution extends those proofs
to all consequences, and inclusion of the inputs gives the converse.
In particular, if the two orders give identical grants, every fixed
observation of the resulting signed closure agrees. An observation
that distinguishes a direct grant from an inference falls outside
this argument.
The [proof in Agda](../../agda/Sensitivity.agda) gives the two
directions in `Intervention.Law` and the failure in `Withdrawal`.

Consider two ways to shorten Cyril. If the editor always deletes
$P$, the deletions commute exactly. Either order removes both
grants. But after $K$ goes, deleting $P$ loses the only remaining
proof of suffering. If instead the editor deletes $P$ only when
$K$ is present, the edit preserves closure even after withdrawal.
Now the orders disagree. Shortening first leaves nothing after
withdrawal, whereas withdrawing first spares $P$. Both orders leave
crucifixion open, so agreement on that question alone would miss the
failure. The distinction turns on when the editor checks the warrant
for omission.

The warrant can even change without changing the final answers.
In both original dialogues replace the crucifixion line with
`A + sameperson(child,word)` and `A + suffered(child,human)`.
The [mapping of Cyril’s second letter, `431`](../../sources/04-ephesus/case.json#L8-L18)
takes the identity from the account of union and birth and the
child’s suffering from §2. The replacement commutes with deleting
$P$ because it leaves the direct grant of $P$ untouched. Although
the summary has lost its route through `cross`, `passion` now attributes
the child’s suffering to the Word by identity. Both records yield
exactly the two new premises and $P$. Leave out the identity and
the same replacement still commutes with deletion, yet only the
full record supports $P$. This trial borrows premises from the
letter to test the argument. It supplies no evidence that the
anathema itself mentions Mary’s child.

The editorial step is to take each conjunct of the required confession
as independently available evidence and to translate *σαρκὶ* by the
human respect. A reader might insist that the confession must be
accepted or withheld as a whole. On that policy the surviving
single clause is inadmissible, even though the calculation stands.
An argument by Cyril invoking the first clause independently would
bear on that objection. The [local excerpt and mapping](../../sources/04-ephesus/README.md#god-suffered)
give no such example. Nor does the resemblance of the summary to
`Leo28` decide it. Whether Leo’s *dicitur* licenses an attribution
or merely reports one remains a [separate question](agreement-topology.md#what-would-we-have-to-read-differently).

## How much more must the reader ask?

Even a complete record of answers can lose the distinction between
the two presentations of Cyril. A more modest goal is to force a
least reconstruction of the answers we choose to keep.
Across the 22 fragments, six extra atomic questions form the unique
smallest common supplement for a **least** basis from C, counting a
question and its reversal once. Chalcedon requires the count of two
natures, union and division. Cyril XII requires crucifixion of the
Word in the flesh. In [Cyril’s second letter](../../sources/04-ephesus/case.json#L4-L23)
the child’s human suffering reaches the Word through identity, so
the two remaining questions concern that suffering and whether the
child is the Word.

For each of the six, even granting every other root of the indicated
fragment leaves a phrase sign unproved. No question about a nonroot
can supply the missing observed root. Conversely, with all six asked,
the observed roots suffice in every fragment. This restores a least
account of the enlarged answers. It cannot recover the editor’s
decision to record both participles in Cyril XII.

The [test](../../tests/test_inquiry_alternative_grants.py) groups signs
joined by any rule applicable in C. No rule can carry information
between groups, so independent counts multiply. It exhausts every
subset in each group (at most seven signs), then checks the minimal
records independently by combining one [support](../../casaubon/theory.py)
per required sign and discarding strict supersets. Inclusion-exclusion
over their supersets checks the totals. These counts keep
each voice separate and all rules fixed. They concern signed answers,
without pooling, proof provenance or a claim about historical assent.
The local catalog and case notes supply the readings. The linked
[Greek edition](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
and other external editions were not consulted.

```sh
python3.12 -B -m unittest tests.test_inquiry_alternative_grants tests.test_warrant_same_policy
```
