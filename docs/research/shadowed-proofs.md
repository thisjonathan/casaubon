# What can a surviving verdict hide?

[Research](README.md) · [Computation](../../tests/test_inquiry_shadowed_proofs.py)

In the *Commonitorium* XIV, Vincent of Lérins draws an analogy
between Christ’s union of divinity and humanity and our union of
soul and flesh. He writes *uniendo se homini, non confundendo*.
The [local gloss](../../sources/catalog.json#L285-L301) gives “uniting
himself to humanity, without confusion”. Even if “without confusion”
excludes blending divinity and humanity into one nature, does it
also rule out dividing Christ in two?

The [reading registered as Vincent14](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
takes Vincent to affirm the union and to exclude fusion. It leaves
division undecided. On the editor’s reading, the Second Council
of Constantinople affirms the same union and rules out both
fusion and division.

Suppose we want to defend a reading of “one incarnate nature” that
requires all three claims. We could cite Vincent for union and
against fusion, then turn to the council for the denial of
division. We could also cite the council throughout. If we set
Vincent aside, **every verdict stands**. Even the proof Casaubon
displays may stay the same. What would we learn about Vincent’s
contribution if we could see every proof?

## Whose denial completes the argument?

On the weak reading called `united`, “one incarnate nature” describes
how divinity and humanity are united, leaving the count of natures
aside. The [rule](../../casaubon/corpus.py#L74-L75) requires union
(`union`) and two explicit denials, of fusion (`!fusion`) and of
division (`!divided`). Silence about division cannot supply the
second denial. Nor can Vincent’s denial that the Word himself changed.

The [council mapping](../../sources/06-one-nature/case.json) credits
anathemas 4–5 of `553` with union and the denial of division, and
7–8 with the denial of fusion. When we compare the two witnesses
separately, the answer for the council is SUPPORTED. For Vincent
it is OPEN. Under these rules his passage establishes neither
`united` nor its denial. We have no grounds here for saying that
Vincent disagrees with the council.

When we pool the two accounts, we accept all the premises the
editor assigns to each passage. But we can choose whom to cite
for each premise independently. We can cite Vincent’s *uniendo se
homini* for union and anathemas 7–8 for the denial of fusion even
when we take *non confundendo* to warrant that denial too.

We count a change of citation as a change of proof. Either witness
can supply union, either can exclude fusion, and only the council
can exclude division. That gives us **four proofs**. The
[dialogue](../../casaubon/dialogue.py#L112-L134) displays just one,
crediting each direct premise to the first document that grants it.
When Vincent comes first, the dialogue cites him for both union and
the denial of fusion. When the council comes first, the dialogue
cites it for all three premises. Neither order shows us a proof
that cites Vincent just once.

If we remove Vincent after reading him first, we see the council
take his place in both citations. If the council came first, the
displayed proof stays exactly as it was. Either way, **the same
three proofs disappear**, the two that cite Vincent once and the
one that cites him twice.

Why does every other verdict stand as well? The council also
supplies Vincent’s remaining premise, the denial that the Word
himself changed. Since the council can supply every premise we
took from Vincent, all 25 affirmations and denials available from
the pair remain available from the council alone.

An editor might hesitate to give *non confundendo* the technical
force of `!fusion`. Withholding just that premise from Vincent
leaves two proofs of the same conclusion. Both denials must now
come from the council, so we lose both proofs that cite Vincent
against fusion. We can still cite *uniendo se homini* for union
or rely on the council throughout. A reader who sees only the
council cited cannot tell which reading the editor adopted.
Neither reading implies historical dependence.

We used the catalog excerpt `vincent-union` and the case notes.
[The Latin Library](https://thelatinlibrary.com/vicentius.html)
and the [council edition](https://www.papalencyclicals.net/councils/ecum05.htm)
are the recorded links, unconsulted here.

## Does a list of sufficient witnesses record every loss?

Could we recover Vincent’s contribution by listing every set of
witnesses just sufficient to establish `united`? A **minimal
support** is a set of documents that proves a claim and loses that
power if any member is removed. Removing Vincent breaks every proof
that cites him, but the council can supply each premise in his
place. So the pair fails the test for minimality. Since Vincent
alone lacks the denial of division, the only minimal support in
this pool is **{553}**.

Does one witness always suffice when a proof draws on several?
The answer depends on what we allow ourselves to take from each
document. The [study of common ground](common-ground.md) asks what
follows from shared premises alone. Here we pool all the premises
the editor assigns to the selected documents. In this collection,
every affirmation or denial (a *sign*) that follows from a pool of
whole documents already follows from one member alone. Under this
union law each minimal support is a single document.

By the [closure theorem](theory.md#one-theorem-about-all-selections),
the union law holds exactly when we can find **one premise** of each rule
such that every document proving that premise can also prove the
conclusion unaided, by any route. For `united` we can use the denial
of division. Every fragment in this edition that excludes division
also supplies union and excludes fusion. What matters here is our
choice to take each fragment with all its grants. The denial of
division by itself would leave us two premises short.

Following the citation for the denial of division thus takes us to
a witness on the list of minimal supports. Following the citation
for union can take us to Vincent, who cannot establish `united`
alone. His name never appeared on the list, so deleting him leaves
it intact. For the list to change whenever we lose even one proof,
every document cited anywhere in that proof must appear on the list
for its conclusion.

Under the union law we can say exactly when the list detects such
losses in every pool. We need only consider rules whose premises
can all be proved in the full collection. For each such rule the
test we applied to one premise must hold for **every premise**.
If W(p) is the set of documents that prove p individually and q
is the conclusion of the rule, we require W(p) ⊆ W(q) for each
premise p.

To see why this suffices, we can follow any citation through a
proof. The cited document proves the claim for which we first
cite it. Whenever a rule uses that claim as a premise, the inclusion
tells us that the same document can prove the next claim on its
own. Repeating this step along the proof tree takes us to the
final conclusion. The document therefore appears by itself on the
list for that conclusion, and deleting it removes that entry.

Conversely, suppose an inclusion fails. Some document proves p
but cannot prove q alone. Since the rule is usable in the full
pool, we can combine that document’s proof of p with proofs of
all the other premises. Deleting the document destroys this proof
of q. Yet every minimal support for q consists of a single document
that proves q alone. Each of those documents remains available,
so the whole list survives.

The argument extends the [Agda closure result](../../agda/Closure.agda)
on paper. Forward inference and backward certificate search share
inputs. Agda checks verdicts in emitted contexts, leaving the
stronger test and the count of proofs outside its scope.

The collection yields eight distinct combinations of a conclusion
and a contributing document unable to establish it alone. They
concern union, Mary’s title “Mother of God”, and the Word’s human
suffering. On the editor’s reading of his second letter, for
example, Cyril identifies Mary’s child with the Word and affirms
that the child suffered in the flesh. Together these premises let
us attribute the
[suffering](../language.md#what-a-document-can-settle) to the Word.
We can cite Chalcedon instead for the identification, but Chalcedon
alone cannot supply the event. Like Vincent, it can contribute to
the proof without appearing on the list of minimal supports.

In proving that a loss can escape notice, we allowed ourselves
the full collection to supply the other premises. That all eight
combinations already occur in pairs is a separate finding of the
calculation.

## How often does the displayed argument change?

To see how often a loss comes to light, we remove each member
in turn from the 231 unordered pairs of 22 documents. Of 872
well-typed signed claims, 65 follow under the 61 fixed rules in
the full collection. Counting each sign proved by a pair once per
deletion, including both signs of a clash, gives 6,946 cases.

To find every proof, we work backwards from each sign. We record
every document that grants it directly and follow every applicable
rule back to proofs of its premises, even when we already have a
direct grant. With no cycles in the rules, the search needs no
depth or display limit.

“Trees lost” counts complete proofs lost, distinguishing each
choice of source. A single deletion can cost us several proofs
of the same sign. “First lost” counts the case just once if we
lose the proof displayed with documents in registry order and
rules in declaration order. “Reverse” swaps the documents before
the same deletions.

| Effect | Cases | Denials | Trees lost | First lost | Reverse |
| --- | ---: | ---: | ---: | ---: | ---: |
| Last support lost | 3229 | 1426 | 3309 | 3229 | 3229 |
| One of two supports lost | 488 | 170 | 596 | 244 | 245 |
| Only mixed proofs lost | 25 | 0 | 31 | 14 | 5 |
| No proof lost | 3204 | 1426 | 0 | 0 | 0 |

In both middle rows we lose a proof but can still establish the
sign. In the second row either document alone sufficed, so one
name disappears from the list of minimal supports. In the third
row only the remaining document ever sufficed. Every lost proof
there cited both documents. These 25 cases follow Vincent’s
pattern, twelve for `united`, twelve for Mary’s title, and one
for human suffering. Reversing the order makes only five of the
losses visible instead of fourteen, though the same 31 trees
disappear.

The sign survives in 3,717 cases across the last three rows.
We lose a proof in **513** of those cases, but in registry order
the **displayed proof changes in only 258**. In 230 of those
changes, as with Vincent, only the attribution shifts.

What would a change in the reasoning look like? With Cyril’s
Twelfth Anathema and Leo’s Letter 28 together, Casaubon cites Cyril
directly for suffering in the flesh. On the editor’s reading, Leo
affirms that the Word was crucified in the flesh. Only when we
remove Cyril do we see the inference from crucifixion to suffering,
although that proof was available all along.

We can isolate changes like this one by erasing sources and
locators from the displayed proofs while retaining claims and
rules. That leaves **28 changes** of argument, all in the second
row. The count holds in any document order. The dialogue enters
all direct grants before trying rules in a fixed order. Changing
which source gets credit for a grant cannot affect when a rule
becomes available.

To tell whether the verdict survives, we have to check both
signs of a claim. In the [prior absence clash](hidden-bridges.md),
Arius affirms that the Son did not exist before the Father begot
him, and Nicaea denies it.
Removing either witness leaves one sign but costs the verdict BOTH.
For each of those two deletions we counted two signs for a single
question, and the surviving sign belongs to a question whose
answer changed.

Those two deletions explain why 3,717 surviving signs give us
3,715 unchanged verdicts out of 6,944 questions with at least one
proved sign, counted once per deletion. All 513 cases in which
we lose a proof but retain the sign fall among the unchanged
verdicts. Asking the opposite question too would exchange the
signs and double the totals.

How often can we set a document aside, as we did Vincent, without
changing a single answer? Of the 462 deletions, 16 preserve every
answer, and 11 of those change at least one displayed proof. These
frequencies reflect editorial choices and proof order. They cannot
tell us how much historical weight a passage carries. When the
council comes first, its citation alone cannot tell us whether the
editor also took *non confundendo* to exclude fusion.

## Offline replay

We begin with no documents, local grants, or readings. The question
specifies the weak reading directly. The first two answers are
SUPPORTED. When we remove Vincent, the council takes his place
as the source for union and the denial of fusion. With Vincent
alone the answer is OPEN.

```text
use Vincent14 553
A ? united
use 553
A ? united
use Vincent14
A ? united
```

The reduced comparison keeps just the questions before and after
we remove Vincent. The change of citation is still visible.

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
