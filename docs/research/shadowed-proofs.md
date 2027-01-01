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
leaves division undecided. Yet alongside the Second Council of
Constantinople, Vincent can supply two of the three premises for
one reading of “one incarnate nature”. If we set Vincent aside,
**every verdict stands**. Even the citations in the proof we see
may stay the same. To find out what we lose, we can reconstruct
a proof that neither order of the two texts brings to light.

## Whose denial completes the argument?

On the weak reading called `united`, “one incarnate nature” describes
how divinity and humanity are united, leaving the count of natures
aside. The [rule](../../casaubon/corpus.py#L74-L75) requires union
(`union`) and two explicit denials, of fusion (`!fusion`) and of
division (`!divided`). Silence about division cannot supply the
second denial. Nor can Vincent’s denial that the Word himself changed.

The [council mapping](../../sources/06-one-nature/case.json) credits
anathemas 4–5 of `553` with union and the denial of division, and
7–8 with the denial of fusion. Comparing the witnesses separately
therefore gives SUPPORTED for the council and OPEN for Vincent.
Under these rules his passage establishes neither `united` nor its
denial.

When we pool the two accounts, we can cite Vincent’s *uniendo se
homini* for union and the council for both denials. Although we
accept all the premises the editor assigns to each passage, we can
choose whom to cite for each premise independently. Citing Vincent
for union leaves us free to cite anathemas 7–8 for the denial of
fusion even when we take *non confundendo* to warrant it too.

We count a change of citation as a change of proof. Either witness
can supply union, either can exclude fusion, and only the council
can exclude division. That gives us **four proofs**. The
[dialogue](../../casaubon/dialogue.py#L112-L134) displays just one,
crediting each direct premise to the first document that grants it.
When Vincent comes first, the dialogue cites him for both union and
the denial of fusion. When the council comes first, the dialogue
cites it for all three premises.
Neither order shows us a proof that cites Vincent just once.

Removing Vincent transfers both his citations to the council if
we read him first. If we read the council first, the displayed
proof stays exactly as it was. Either way, **the same three proofs
disappear**. Only the proof citing the council throughout survives.
The council also grants Vincent’s third premise, the denial that
the Word himself changed, so all 25 affirmations and denials
available from the pair remain available from the council alone.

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
witnesses just sufficient to establish `united`? A **minimal support**
is a set of documents that proves a claim and loses that power if
any member is removed. Removing Vincent breaks the proof that cites
him for union, but the council can supply union in his place. So the
pair fails the test for minimality. Since Vincent alone lacks the
denial of division, the only minimal support is **{553}**.

The [study of common ground](common-ground.md) asks what follows
from shared premises alone. Here we pool all the premises.
By the [closure theorem](theory.md#one-theorem-about-all-selections),
every affirmation or denial (a *sign*) that follows from a pool of
whole documents in this collection already follows from one member
alone. Under this union law each minimal support is a single document.

The union law holds exactly when we can find **one premise** of each rule
such that every document proving that premise can also prove the
conclusion unaided, by any route. For `united` we can use the denial
of division. Every fragment in this edition that excludes division
also supplies union and excludes fusion. What matters here is our
choice to take each fragment with all its grants. The denial of
division by itself would leave us two premises short.

Following the denial of division takes us to a witness sufficient
for the conclusion. Following the citation for union can take us
to Vincent, who cannot establish `united` alone. If we want the list
of minimal supports to register the loss of even one attributed
proof, every document cited anywhere in that proof must appear
on the list.

Under the union law, the list detects such losses in every pool
if and only if the following condition holds. For each rule usable
in the full collection, we consider **every premise** in turn.
Each document that can prove it alone must also be able to prove
the conclusion alone.
Writing W(p) for the documents proving p individually, we require
W(p) ⊆ W(q) for each premise p of such a rule with conclusion q.

To see why this suffices, trace a citation from a direct premise
at the tip of a proof tree to its final conclusion. At each step
the cited document can prove the next claim on its own. It therefore
appears by itself on the list for the final conclusion, and deleting
it removes that entry.

Conversely, if an inclusion fails, take a document that proves p
but cannot prove q. Since the rule is usable in the full pool, we
can combine that document’s proof of p with proofs of all the other
premises. Deleting the document destroys this proof of q. Since
each minimal support for q consists of one document that proves q
alone, none can contain the document we deleted. The whole list
survives.

The argument extends the [Agda closure result](../../agda/Closure.agda)
on paper. Forward inference and backward certificate search share
inputs. Agda checks verdicts in emitted contexts, leaving the
stronger test and the count of proofs outside its scope.

The collection yields eight distinct combinations of a conclusion
and a contributing document unable to establish it alone. They
concern union, Mary’s title “Mother of God”, and the Word’s human
suffering. For example, Chalcedon can identify Mary’s child with
the Word in Cyril’s argument for [suffering](../language.md#what-a-document-can-settle),
leaving Cyril to supply the event. That all eight combinations
already occur in pairs is a separate finding of the calculation.

## How often does the displayed argument change?

We remove each member in turn from the 231 unordered pairs of
22 documents. Of 872 well-typed signed claims, 65 follow under
the 61 fixed rules in the full collection. Counting each sign
proved by a pair once per deletion, including both signs of a
clash, gives 6,946 cases.

Backward search follows every direct attribution and every applicable
rule, even for a claim granted directly. With no cycles in the rules,
it needs no depth or display limit. “Trees lost” counts complete
proofs, distinguishing each choice of source. “First lost” counts
cases where the displayed proof disappears with documents in registry
order and rules in declaration order. “Reverse” swaps the documents
before the same deletions.

| Effect | Cases | Denials | Trees lost | First lost | Reverse |
| --- | ---: | ---: | ---: | ---: | ---: |
| Last support lost | 3229 | 1426 | 3309 | 3229 | 3229 |
| One of two supports lost | 488 | 170 | 596 | 244 | 245 |
| Only mixed proofs lost | 25 | 0 | 31 | 14 | 5 |
| No proof lost | 3204 | 1426 | 0 | 0 | 0 |

The middle rows both leave a proof in hand. In the second, either
document alone sufficed, so one name disappears from the list of
minimal supports. In the third, only the remaining document ever
sufficed. These 25 cases follow Vincent’s pattern, twelve for
`united`, twelve for Mary’s title, and one for human suffering.
Reversing the order makes only five of the losses visible instead
of fourteen, though the same 31 trees disappear.

Of 3,717 surviving signs, **513 lose a proof** and **258 change the
displayed proof** in registry order. In 230 of those changes, as
with Vincent, only the attribution shifts. What would a change in
the reasoning look like? With Cyril’s Twelfth Anathema and Leo’s
Letter 28 together, Casaubon cites Cyril directly for suffering in
the flesh. With Leo alone it infers suffering from crucifixion.

Erasing sources and locators while retaining claims and rules leaves
**28 changes** of argument, all in the second row. That count holds
in any document order. Since the dialogue enters all direct grants
before trying rules in fixed order, the choice of citation cannot
affect when a rule becomes available.

A surviving sign need not mean a surviving verdict. In the
[prior absence clash](hidden-bridges.md), Arius affirms that the Son
did not exist before the Father begot him and Nicaea denies it.
Removing either witness leaves one sign but costs the verdict BOTH.
Those two deletions explain why 3,717 surviving signs give us
3,715 unchanged verdicts out of 6,944 questions with at least one
proved sign, counted once per deletion. All 513 hidden losses fall
among the unchanged verdicts. Asking the opposite question too
would exchange the signs and double the totals.

Of the 462 deletions, 16 preserve every answer and 11 of those
change at least one displayed proof. These frequencies reflect
editorial choices and proof order. They cannot tell us how much
historical weight a passage carries. When the council comes first,
its citation alone cannot tell us whether the editor also took
*non confundendo* to exclude fusion.

## Offline replay

In a fresh session with no documents, local grants, or readings, the
question specifies the weak reading directly. The first two answers
are SUPPORTED, with the same premises credited to different sources.
With Vincent alone the answer is OPEN.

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
