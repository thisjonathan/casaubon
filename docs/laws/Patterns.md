# Which assignments survive a round trip?

Suppose two copies of a fork each offer a choice of recipient, b or c.
The product records both choices. Keeping only the first and repeating
it sends (b,b) and (b,c) to the same point on the diagonal. Compression
can thus merge distinct product assignments while preserving the answer
to “Is there a recipient?”

Recovering the original choices asks more. In a retract of the product,
a **mediator** is an assignment whose two coordinates, read through the
inherited projections, recover the two given assignments. Since the
diagonal repeats one choice, it can recover (b,b) but never (b,c).
Thus a fixed pair may have no mediator, but any mediator is pointwise unique. The
[criterion for mediation](#can-the-diagonal-still-pair-the-two-assignments)
explains why the round trip must fix every paired value.

Fix one signature in [Patterns](../../agda/Patterns.agda). A map
`f : A ⇒ B` sends each element to one of the same sort, fixes the
interpretation of every name and preserves facts at all typed argument
positions. Write `f ≈ f′` when the two assignments agree on every element
of every sort. Their proofs of preservation may differ.

The [two-recipient example](#do-two-recipient-variables-require-two-recipients)
asks which existential conjunctions survive when choices merge.

For `f f′ : A ⇒ B` and `g g′ : B ⇒ C`, `∘ᵐ-cong` gives

```text
g ≈ g′ → f ≈ f′ → (g ∘ᵐ f) ≈ (g′ ∘ᵐ f′)
```

At sort s and element x, apply g at s to the equality between f(x) and
f′(x). Then use agreement of g and g′ at f′(x). For each name n, the
existing composition uses both maps’ `fixed` proofs at `kind Σ n`.
It applies their `keep` proofs in order, using `sortAt Σ r i` at port i.

For a certificate `k : CoreOf C M` and any pattern Q over the same
signature, `CoreOf.compress-expand k` gives

```text
(f : Q ⇒ C) → CoreOf.compress k (CoreOf.expand k f) ≈ f
```

Use the retraction law for the outer maps (reduce after embed, and
identity) and reflexivity for the inner map f. The two ways of grouping
the compositions compute to the same assignment. This needs neither
finiteness nor the minimality field of the certificate.

## Check the fourth witness

The fork and chain agree that someone points to c. Why can’t we give
that witness one of the three names? In the [reading of the Spirit
clause](../patterns/README.md#from-a-clause-to-an-arrow), the fork
combines generation and procession as immediate arrows from source to
recipient, a → b and a → c. The hypothetical chain has a → b and b → c.
Aligning the recipients at c therefore pairs the fork’s answer a with
the chain’s answer b. The resulting w = (a,b) records two choices of
source. It adds no person to the [mapping of 381](../../sources/03-constantinople/case.json#L8-L18).

In the four-vertex core, [`Named.unnamed`](../../agda/Comparisons.agda)
excludes each named predecessor of c, and `Named.fixes` fixes every
vertex under maps of the core to itself that preserve all three names.
The full product has nine vertices. Could a map there replace w by a
diagonal pair if we stopped fixing the two sources?

**Fixing c alone suffices.** In fact, `WitnessImage.forced` needs only
one immediate edge x → y in the product and the equation snd(y) = c.
Every fork arrow starts at a, while the only chain arrow ending at c
starts at b. Thus x = w whether y is (c,c) or (b,c). Applied to the
image of w → (c,c), this gives `WitnessImage.stays` for every endomorphism
of the named product. Since (a,b) cannot equal (i,i) for any i,
`WitnessImage.noReplacement` rules out every named image.

Conversely, even fixing a and b together cannot protect w if c is free.
The single-edge retraction of `Plain` sends pairs beginning with a to
(a,a) and all others to (b,b). It preserves every arrow, taking
w → (c,c) to (a,a) → (b,b). So `WitnessImage.releaseC` exhibits a map
that changes the recipient along with the source. Among subsets of the
three names, exactly those containing c force w to stay. Forgetting c
changes which question a map must respect. It leaves the Spirit clause
and its grants untouched.

### Does a forced witness determine the assignment?

With all three names fixed, a map from the four vertices into the
product has only one choice at every vertex. The names determine
α, β and γ, and the arrow w → γ determines w. To see how much of this
agreement depends on naming b, suppose we retain only a and c. The
arrow α → β still starts at (a,a), but now either (b,b) or (c,b) can
serve as its target. The fork allows both recipients where the chain
allows only b. The inclusion and a second map taking β to (c,b)
therefore disagree at β (`ReleaseB.disagree`). Yet every map still
sends w to (a,b), since γ remains at (c,c) (`ReleaseB.forced`).

Why does agreement among maps **from four vertices** settle what
every endomorphism of the nine vertices does to w? The round trip
above starts in the smaller model. Here we start with a vertex x in
the larger model M. For any retract C with inclusion i and projection
p, **every endomorphism of M fixes x exactly when every map h from C
to M sends p(x) to x**.

In one direction, h after p is itself an endomorphism
(`FixedVertex.fixed→maps`). In the other, taking h to be i first gives
i(p(x)) = x. For any endomorphism e, taking h to be e after i then
gives e(i(p(x))) = x, hence e(x) = x (`FixedVertex.maps→fixed`).
The argument needs neither finiteness nor rigidity. In our example
p sends (a,b) to w, so `ReleaseB.stays` follows even though the two
maps disagree elsewhere. Their different fork projections also
explain why both choices are consistent with the product’s unique
pairing for **given** projections.

The [finite check](../../tests/test_theorem_named_witness.py) examines
all 81 ordered pairs of product vertices as possible images of the edge
and checks the fold on the full graph. Since the two arrows α → β and
w → γ cover four distinct vertices, choosing their images among the
four product edges exhausts the assignments in 16 ordered pairs.
One survives with all three names and two with a and c. The check runs with
`python3.12 -B -m unittest tests.test_theorem_named_witness`.

### Can both recipients be recovered together?

The two choices for β conceal a loss. In the product, (a,a) points
to **both** x = (b,b) and y = (c,b). With only a and c fixed, an
endomorphism can send each of x and y to either target independently.
Neither has an outgoing arrow or another predecessor, so leaving all
other vertices in place realizes all four ordered pairs.

Projection sends x and y to the same vertex β. The inclusion sends β
back to x and the alternate map sends it to y. Thus either position
still admits both values (`ReleaseB.bothImages`). But one map must
give β one value, and the arrow from the fixed (a,a) rules out every
other target. Only (x,x) and (y,y) survive (`ReleaseB.diagonal`).
Even the identity of the product gives a pair, (x,y), that no such
map can recover (`ReleaseB.identityFails`).

The fixed-vertex test asks whether **every** map gives the same answer.
Here the question is whether **a single map** can restore all the
entries of a specified tuple. That suffices to recover every attainable
image. Indeed, if h from C to M sends each projected entry p(tᵢ) back
to tᵢ, then for any endomorphism e of M, e after h sends them all to
e(tᵢ) (`TupleImage.restore→images`). Conversely, recovering every image
includes recovering the identity image (`TupleImage.images→restore`).
The reverse inclusion always holds because h after p is an endomorphism
(`TupleImage.reverse`). This argument uses only p and allows the entries
to have different sorts.

Applied to each recipient separately, the criterion succeeds with
different restoring maps (`ReleaseB.individual`). Requiring one map
for the pair exposes what the separate answers miss. The shared
existential claim that (a,a) has a recipient survives either way.
What changes is how we can align the recipients of the hypothetical
arrows, leaving the distinct grants for generation and procession in
381 untouched.

The [same finite check](../../tests/test_theorem_named_witness.py)
tries all 9⁴ images of the four unnamed vertices incident to arrows.
The other three unnamed vertices are isolated, so fixing them loses
no possible pair. Comparing the result with the 16 choices of images
for the two retract edges gives the same two values at each position
despite the loss of both unequal pairs.

### What returns to the core?

The retraction with all three names fixed returns every core vertex,
including w, by the general round-trip law. Taking Q to be the core
itself tests this on the identity assignment. The following example
also tests what goes wrong when the trip begins in the product.
Save it as `RoundTrip.agda` beside the modules in a
copy of `agda/` and run `agda --no-libraries RoundTrip.agda` there.

```agda
{-# OPTIONS --safe --without-K #-}
module RoundTrip where

open import Base
open import Patterns
import Comparisons
open Comparisons.Named

back : (f : C ⇒ C) → CoreOf.compress four (CoreOf.expand four f) ≈ f
back = CoreOf.compress-expand four

fourth : run (CoreOf.compress four (CoreOf.expand four idᵐ)) tt w ≡ w
fourth = back idᵐ tt w

noReverse : CoreOf.expand four (CoreOf.compress four idᵐ) ≈ idᵐ → ⊥
noReverse agree = c≢b (cong fst (agree tt (b , c)))
  where
    c≢b : c ≢ b
    c≢b ()
```

## Why the other direction fails

In `noReverse`, Q is the full product M. Start with its identity map.
Compression sends (b,c) to `γ`, and expansion sends `γ` to (c,c).
Pointwise agreement at the sole sort `tt` and vertex (b,c) would give
`(c , c) ≡ (b , c)`. Applying `fst` forces `c ≡ b`, which has no
constructor because c and b are distinct constructors of `Three`.

The [finite regression](../../tests/test_law_patterns.py) uses the same
one vertex sort, three names a,b,c and one immediate binary edge relation E.
This time Q has three named vertices and two more vertices x,y with
the single fact E(x,y). Variables may map to named vertices. Each edge
therefore determines exactly one assignment, since the names are fixed.

Write A,B,C for the diagonal pairs and w for (a,b). Expansion includes
the two core edges unchanged. Compression sends the four product
assignments to the following two.

| Product edge | Core edge |
| --- | --- |
| A → B | A → B |
| A → (c,b) | A → B |
| w → C | w → C |
| w → (b,c) | w → C |

For example, expanding the last result gives w → C again, losing the
original target (b,c). The product uniquely pairs factor assignments
up to pointwise agreement. The core preserves existence of a shared
assignment while allowing distinct choices to merge.

Run `python3.12 -B -m unittest tests.test_law_patterns` from the root.
The tests check the declarations and example text and exhaust the edges
in this example. Python uses tuple membership for facts and computes a
retraction with [core](../../casaubon/explore.py). Agda checks a supplied
certificate. The correspondence between the two representations and
the correctness of the Python search remain informal.

## Which distinctions keep all nine cells?

The two arrows that survive in the table, A → B and w → C, already
prevent **any** merger in the full product if a map also respects a
particular kind of distinction. Even the three names can then be
released. What matters is that the recipients B = (b,b) and C = (c,c)
differ on **both** sides of the comparison.

On the same nine cells, take one vertex sort, no constants and two
binary relations. The four immediate arrows in the table form `Edge`.
The positive relation `Apart` holds between (x,i) and (y,j) when
x differs from y and i differs from j. Thus A and w are distinct
but share a fork source, so apartness alone would allow them to merge.
Requiring preservation of ordinary inequality of cells would settle
injectivity by definition.

The [product argument](../patterns/README.md#why-nine-becomes-three)
accounts for the size of the core when maps preserve all four arrows.
In [Nine.agda](../../agda/Nine.agda), `TwoEdges.normal-form` gives a
stronger conclusion here. Suppose a self-map f preserves every apart
pair and sends A → B and w → C to arrows of the full product. Then

```text
f(x,i) = (σ(x), i)     where σ(x) is the first coordinate of f(x,b).
```

By `TwoEdges.root` and `TwoEdges.distinct`, σ fixes a and sends distinct
positions to distinct positions. It can only leave b and c in place
or exchange them. Both choices preserve all four arrows. In particular
every such map fixes w even without naming c, although exchanging the
fork leaves moves C to (b,c). The earlier result about releasing c
depended on allowing maps to forget distinctions.

Why do the two arrows suffice? Each output coordinate colours a board
whose rows are fork positions and whose columns are chain positions.
In column b the cells w and B must have different first colours,
since a fork source cannot be a fork target.
In row a the cells A and w must have different second colours. If they
agreed, the chain would give them the same successor, whereas B and C
must remain apart.

The three-colour argument in `Board` explains why variation on one
line determines the whole board. If a row used one colour twice and
another once, the cells beneath the repeated colour would all have
to avoid both colours. Two of those cells in different rows and
columns would then share the third colour despite being apart.
So a varying row uses all three colours, forcing every other row to
copy it column by column. The same argument works for a varying
column. Hence the first colour depends only on the row and the
second only on the column.

The second colours of B and w therefore agree. The two image arrows
join in the chain, whose only two-step walk is a → b → c.
This fixes every column. `Nine.injective` now applies `TwoEdges.cancel`
to these two arrows.

### Can either relation do the work alone?

Consider (a,c). No immediate arrow touches it, since c ends the chain
and a starts the fork. Sending just this cell to A fixes eight cells
and every arrow. Yet (a,c) was apart from (b,a), and A shares its
second coordinate with (b,a). Conversely, repeating the first coordinate
preserves every apart pair but sends w → C to A → C, which would
require an immediate chain step a → c. Closing the chain under nonempty
paths would admit that step. Both maps fix all three diagonal
names and identify (a,c) with A (`IndependentRelations.collision`).
Thus even restoring the names cannot replace either relation.

In fact **no single arrow test suffices** with apartness alone.
For any arrow ending in fork position b, the diagonal map just
described sends it to A → B. For any arrow ending in fork position c,
exchanging b and c in the fork before repeating its coordinate gives
the same result. Either map still preserves apartness and forgets
the entire chain coordinate. Two tests are therefore the minimum
when the target retains all four arrows.

The freedom to exchange b and c concerns which assignments the
comparison admits. The [Son and Spirit clauses of
381](../../sources/03-constantinople/case.json#L8-L18) still supply
separate grants for generation and procession. Exchanging their
recipients is possible here because the hypothetical fork uses one
arrow for both and leaves the recipients unnamed.

The [independent check](../../tests/test_theorem_apart_only.py) tries
all 3⁹ colourings of one coordinate against the 36 ordered apart pairs.
Pairing the twelve survivors in all 144 ways covers every map preserving
apartness. Only identity and the exchange of fork leaves pass the two
arrow tests. The same check verifies both failures above and runs with
`python3.12 -B -m unittest tests.test_theorem_apart_only`.

### When do two routes give one product path?

Would allowing paths in the nine-cell board also rescue A → C?
The fork goes directly from a to c, while the chain goes by way of b.
If we record reachability in each account first, the two answers
suffice for a product arrow (`Reachable.independent`). On the board
itself the fork has nowhere to go when the chain takes its second
step. Hence `Reachable.noSynchrony` rules out **every** product path
between these cells. With two copies of the chain, by contrast,
`Reachable.synchronized` passes through (b,b) on the way to (c,c).

The [product pairing law](../../agda/Patterns.agda) takes two
assignments of **one pattern**. A directed line of n arrows gives
such a pattern, but two reports of reachability may have used
different lines. [Comparisons.agda](../../agda/Comparisons.agda)
makes the missing condition precise for any two binary relations,
even on different vertex sets. A path here is a nonempty finite
walk, with repetitions allowed. Each product step takes one edge
in each coordinate. There is no implicit wait.

Given two walks of equal length, `PathProduct.synchronize` pairs
successive edges and returns a walk between the paired endpoints
whose projections recover the supplied walks, including their edge
evidence. Conversely, `PathProduct.projection-lengths` shows that
each projection counts exactly as many edges as the product walk.
Thus `PathProduct.same-length` makes equality necessary for recovering
that particular pair.

For endpoints alone, **any common positive length suffices**.
Adding b → c to the fork leaves its shortcut a → c intact, yet now
the longer route matches the chain. The [study of named endpoints](../research/synchronous-paths.md)
asks which failures a choice of names can reveal. The distinction
concerns how we compare the hypothetical arrows. It leaves the
Spirit clause of `381` and its direct grant of procession from the
Father unchanged.

The [walk check](../../tests/test_theorem_path_product.py) keeps two
different detours to the same destination and checks that both
survive projection. It runs with
`python3.12 -B -m unittest tests.test_theorem_path_product`.

## Can each side be reduced before comparison?

Suppose a pattern Q asks for a predecessor of c. If each side has a
witness, can reducing the two models separately lose the shared answer?
For a fixed signature, [`ProductRetract.combine`](../../agda/Patterns.agda)
gives the following construction.

```text
Retract L A → Retract R B → Retract (L ⊗ R) (A ⊗ B)
```

Each input supplies two homomorphisms and one pointwise law. On the
left these are an inclusion i from L to A and a projection p back,
with p(i(x)) = x. On the right they are j and q with q(j(y)) = y.
No literal subset, strict decrease in size, finiteness or minimality
is required. `ProductRetract.from-core` takes just this data from a
`CoreOf` certificate.

| Map | Value at one sort |
| --- | --- |
| Inclusion up | (x, y) ↦ (i(x), j(y)) |
| Projection down | (a, b) ↦ (p(a), q(b)) |

Pairing the composites with the two product projections preserves names
and facts at every port. The two input equations give
`down (up (x , y)) ≡ (x , y)` by `pair≡`. In the opposite direction
the fold up after down is idempotent. A second pass contains down
after up at the projected pair, so `Retract.idempotent` removes it.

Composing a map from Q with down transports its witnesses to the
smaller product and may merge distinct choices. Composing with up
returns a witness in the original product. Thus for finite existential conjunctions we can
reduce first when asking about existence. The smaller product uniquely
pairs assignments into L and R. It need not recover a specified pair
of assignments into A and B.

### What happens to the fourth witness when the other factor folds differently?

On the left, [`Comparisons.Named.four`](../../agda/Comparisons.agda)
reduces the fork times the chain to four vertices. On the right, the
diagonal retraction keeps the first vertex of a pair of fork vertices
and repeats it on inclusion. Both sides use the same three names and
one binary edge relation. The combined inclusion sends (w,c) to
((a,b),(c,c)), so projection recovers (w,c).

The opposite trip can change both coordinates. On the left, (b,c)
projects to γ and returns as (c,c). On the right, (a,b) projects to
a and returns as (a,a). A second fold leaves the result fixed.

The argument `{A = namedFork}` specifies which model the diagonal
repeats. Without it, Agda 2.9.0 leaves the model’s fact relation
undetermined even with the type of `mixed` given below. The example
checks as `MixedRetract.agda` beside the copied modules with
`agda --no-libraries MixedRetract.agda`.

```agda
{-# OPTIONS --safe --without-K #-}
module MixedRetract where

open import Base
open import Patterns
open import Comparisons using (namedFork)
open Comparisons.Named using (C; M; four; w)
open ProductRetract using (Retract; from-core; diagonal)

mixed : Retract (C ⊗ namedFork) (M ⊗ (namedFork ⊗ namedFork))
mixed = ProductRetract.combine (from-core four) (diagonal {A = namedFork})
module R = Retract mixed

back : run R.project tt (run R.include tt (w , c)) ≡ (w , c)
back = R.round-trip tt (w , c)

stable : (R.fold ∘ᵐ R.fold) ≈ R.fold
stable = R.idempotent

changed : run R.fold tt ((b , c) , (a , b)) ≡ ((c , c) , (a , a))
changed = refl
```

## Is the product of two cores a core?

Consider two copies of the [named fork](../patterns/README.md#from-a-clause-to-an-arrow).
In the local mapping of [381, Exposition of the 150, Son and Spirit](../../sources/03-constantinople/case.json#L8-L18),
generation and procession are different predicates. The comparison
reads both as a single immediate arrow from source to recipient.
This hypothetical choice gives a → b and a → c. Naming all three
vertices forces every endomorphism of the fork to be the identity.

In the square only the diagonal pairs carry names. The map
(x,y) ↦ (x,x) fixes those names and preserves each edge by repeating
its first projection. It identifies (a,a) and (a,b). More generally,
`ProductRetract.square-not-core` rules out a core certificate for the
square itself whenever one sort contains two provably distinct elements.
The two factors can each satisfy `CoreOf.minimal` while their product fails it.

### Can the diagonal still pair the two assignments?

From (a,a) the square has an edge to (b,c). Its first projection
chooses the Son as recipient and its second chooses the Spirit. Both
copies of the fork still answer yes to “Does a point to someone?”
Can one choice of recipient recover both answers?

The diagonal Δ sends x to (x,x). Either projection after Δ
returns x, so Δ is a section of both projections
([`Diagonal.section`](../../agda/Patterns.agda)). We can recover b
from the first coordinate of Δ(b) and c from the second of Δ(c).
But to recover **(b,c)** we need both equalities for **one** input.
Equality of pairs amounts to equality in each coordinate. What fails
here is the attempt to use two different inputs for those equalities.

For [any retract](../../agda/Patterns.agda#L417), a value lies in the image of the inclusion exactly
when the fold fixes it. An included value returns unchanged by the
retraction law. Conversely, the projection of a fixed value supplies
its preimage. For the diagonal the fold sends (x,y) to (x,x), so
equality in the first coordinate is automatic and the second requires
x = y. When that holds, x itself witnesses the equality of pairs.

Thus [`Diagonal.criterion`](../../agda/Patterns.agda) says that Δ
reaches every pair **on a chosen sort** exactly when any two elements
of that sort are equal. An empty sort qualifies, since it offers no
pair to recover. The proof needs neither finiteness nor a decision
procedure for equality and places no restriction on other sorts.
In the fork, even if only the source has a name, (b,c) returns as
(b,b) and has no diagonal preimage (`DiagonalFork.reverse-fails` and
`DiagonalFork.missed`).

Keeping generation and procession separate would remove the mixed
edge because its coordinates would no longer witness the same
predicate. The pair (b,c) would still belong to the square and still
lie outside the diagonal. The choice of predicate determines whether
the lost pair answers this particular question about recipients.
Neither comparison changes the grants in `381`.

### When can a retract recover whole assignments?

The same test applies to every value chosen by two assignments.
For any retract C of A ⊗ B, let i include C in the product and p
project back to C. The inherited projections read the two coordinates
of i. A **mediator** for f from Q to A and g from Q to B is a map h
from Q to C whose inherited projections return f and g pointwise.
The product law `unique` forces i ∘ h to agree with the pairing (f,g).
Applying p recovers h, since p ∘ i fixes every element of C. Thus
**any mediator is unique pointwise**, even when some pairs have none.

This argument also tells us which pairs work. In
[`ProductRetract.Inherited`](../../agda/Patterns.agda), `mediator-unique`
follows because the only candidate is p ∘ (f,g). Including that
candidate applies the fold i ∘ p to the pair. If h exists, the fold
must therefore fix (f(x),g(x)) for every sort and every x in Q
(`mediator-fixes`). Conversely, whenever it fixes those values, reading
the two coordinates gives the required equations for the candidate
(`mediate-fixed`). In the earlier fork and chain table, this is why
w → C survives intact while w → (b,c) loses its chosen target.

For the **universal mapping property**, Q ranges over all models of
the signature. Taking Q to be the product itself and f and g to be
its projections tests every element at once. Their pairing is the
identity pointwise, so universal mediation forces the fold to agree
with the identity (`universal→identity`). That agreement suffices for
every pair (`identity→universal`). Idempotence alone only says that
the second fold leaves the first result unchanged.

The named square fails this test at (b,c), where the fold gives (b,b).
Nevertheless, given any two assignments, p still carries their pairing
to an assignment in C. In the other direction, i followed by the two
projections supplies assignments in both factors. This preserves the
existence of solutions to shared existential conjunctions even when
the recovered assignments differ from the ones supplied.

The following example checks the core claims and the failed mediation as
`ForkSquare.agda` beside the copied modules with
`agda --no-libraries ForkSquare.agda`.

```agda
{-# OPTIONS --safe --without-K #-}
module ForkSquare where

open import Base
open import Patterns
open import Comparisons using (namedFork)

forkCore : CoreOf namedFork namedFork
forkCore = certificate idᵐ idᵐ (λ _ _ → refl) injective
  where
    injective : (e : namedFork ⇒ namedFork) → Injective e
    injective e tt {x} {y} eq = trans (sym (fixed e x)) (trans eq (fixed e y))

square = namedFork ⊗ namedFork

fails : CoreOf square square → ⊥
fails = ProductRetract.square-not-core {A = namedFork} tt {a} {b} (λ ())

module D = ProductRetract.Inherited {A = namedFork} {B = namedFork}
             (ProductRetract.diagonal {A = namedFork})

noMediator : D.Mediator (π₁ {B = namedFork}) (π₂ {A = namedFork}) → ⊥
noMediator m = b≢c (cong snd (D.mediator-fixes m tt (b , c)))
  where
    b≢c : b ≢ c
    b≢c ()
```

The [independent Python test](../../tests/test_theorem_product_retract.py)
adds an unnamed leaf d with a → d on each side. The left fold sends d
to b and the right fold sends d to c. Both fix a,b,c. The product
therefore sends (d,d) to (b,c), one of nine retained pairs among
sixteen. The diagonal fold fixes exactly three of the nine vertices.
After checking all 27 functions on the three-vertex factor, the test
tries all 3⁶ ways to assign the six unnamed square vertices to the
fork. Among the edge-preserving maps, the first projection alone
mediates two copies of itself. None mediates the two different
projections. The test runs from the root with
`python3.12 -B -m unittest tests.test_theorem_product_retract`.
The [sort check](../../tests/test_theorem_diagonal.py) compares the
diagonal image with the fixed pairs for sizes zero through three.
It runs with `python3.12 -B -m unittest tests.test_theorem_diagonal`.

## Does it matter which two witnesses we compare first?

Suppose we compare the named fork, the chain and a second copy of the
fork. The two copies let us distinguish two choices of recipient for
the same source. As [in the original comparison](../patterns/README.md#from-a-clause-to-an-arrow),
the fork treats generation and procession in `381` as instances of one
arrow E. Keeping the predicates separate would ask a different question.
The chain and the repetition of the fork are hypothetical.

From the named triple a, one edge ends at ((b,b),c). The first fork
reports b and the last reports c. Grouping the chain with the last fork
first gives (b,(b,c)). Could we equally well use (c,(b,b))? Exchanging
the two forks preserves every name and edge and can be undone. But it
attributes the last choice to the first fork.

[`AssociateProduct`](../../agda/Patterns.agda) keeps the observations
in order. For any three models A, B, C of one signature, write
L = (A ⊗ B) ⊗ C and R = A ⊗ (B ⊗ C).

| Homomorphism | Assignment at each sort | Round trip |
| --- | --- | --- |
| `forward` from L to R | ((x,y),z) ↦ (x,(y,z)) | `back-forward` returns every input in L |
| `backward` from R to L | (x,(y,z)) ↦ ((x,y),z) | `forward-back` returns every input in R |

A name has three interpretations paired in the indicated order. A fact
has three pieces of evidence, one for each model on its own projection
of the tuple. Pairing the projections regroups both the names and the
evidence, leaving each argument at its original port and sort. The laws
`observe-A`, `observe-B` and `observe-C` give agreement in both directions.
For example, the middle observation reads y by taking the second
coordinate of the first pair in L or the first coordinate of the
second pair in R.

Thus an assignment from any pattern Q can change brackets and recover
each of its three component assignments pointwise. This is stronger
than retaining the existence of a shared witness after compression.
It requires neither finite carriers nor a core certificate. The inverse
laws use `≈` and make no claim that proof records are equal.

The [finite check](../../tests/test_theorem_associate_product.py) covers
one vertex sort, the names a,b,c and the two ordered ports of E. It
checks all 27 vertices and eight edges in each grouping and tests the
exchange of the forks as a counterexample to inferring ordered agreement
from an isomorphism alone.

```sh
python3.12 -B -m unittest tests.test_theorem_associate_product
```

## Which witness supplied the predecessor?

In the [comparison of the fork and chain](#check-the-fourth-witness),
the predecessor of c is a in the fork and b in the chain. Writing the
chain first turns the fourth witness (a,b) into (b,a). If we kept
reading the first coordinate as the fork’s answer, we would attribute
the edge b → c to a graph in which b has no outgoing edge.

Where `AssociateProduct` changes brackets, [`SwapProduct`](../../agda/Patterns.agda)
exchanges the two observations. For any models A and B of one signature,
`swap` pairs the second projection with the first. Thus it exchanges
the interpretations of each name and the two pieces of evidence for
each fact while keeping the argument ports in place. Its laws are
pointwise on every sort.

```text
first        π₁ ∘ᵐ swap A B ≈ π₂
second       π₂ ∘ᵐ swap A B ≈ π₁
involutive   swap B A ∘ᵐ swap A B ≈ idᵐ
```

The laws `first` and `second` determine the map by the existing
`unique` theorem. In particular, for any pattern Q the exchanged
assignment into B ⊗ A is the unique pairing of the original assignments
in reverse order, up to `≈`. Mere existence of a shared solution would
leave its coordinates unspecified. Applying `involutive` in both orders
gives the two inverse laws without finiteness or equality of proof terms.

What if each witness undergoes a different reduction? For arbitrary
homomorphisms f from A to X and g from B to Y, `mapFactors` applies
one map per coordinate. The law `natural` says

```text
swap X Y ∘ᵐ mapFactors f g ≈ mapFactors g f ∘ᵐ swap A B
```

Both routes send (x,y) to (g(y),f(x)), even if the maps merge choices.
The need to exchange the maps is easiest to miss when A and B coincide.
Consider two copies of the fork with only the source a named. Let f
send both leaves to b and g send both to c. Each fixes a and preserves
both arrows. Folding the target (b,c) and then swapping gives (c,b).
Swapping first but leaving f on the left gives (b,c), another legal
target. Checking only that an edge survives would miss the error.

The [finite check](../../tests/test_theorem_swap_product.py) covers
all nine vertices and four edges of this square. It runs with
`python3.12 -B -m unittest tests.test_theorem_swap_product`.
The exchange works just as well with all three names in place.
The freedom to merge the two recipients depends on what we leave
out of the signature.

## Do two recipient variables require two recipients?

In the [381 column, Spirit clause](../../sources/catalog.json#L79-L94),
the catalog gloss names the Father as the source of procession. It
mentions the Son in the clause about worship. Reading “from the Father”
as exclusive would add `soleorigin(spirit,father)`, which remains
`OPEN` in the selected fragment of `381`. The [Exposition of the
150, Son and Spirit clauses](../../sources/03-constantinople/case.json#L8-L18)
gives two separate direct grants, `begotten(word,father)` and
`proceeds(spirit,father)`. The [catalog edition](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/)
and [case reference](https://www.papalencyclicals.net/councils/ecum02.htm)
identify the sources. This argument uses the local mapping alone.

As in [the fork](../patterns/README.md#from-a-clause-to-an-arrow), the
experiment reverses the arguments and combines generation and procession
in one binary relation E from source to recipient. Here only the source
a carries a constant. The letters b and c label the two other vertices.
Keeping both recipient names would fix them under every endomorphism.
Keeping the two predicates separate would likewise prevent folding the
procession edge onto the generation edge. The passage stays fixed. The
choice of what to forget determines which assignments remain admissible.

The [map argument above](#which-assignments-survive-a-round-trip)
starts with an entire pattern model Q. How does the same reasoning
apply to individual atoms that share a variable? In
[`SourceFork.fork`](../../agda/Patterns.agda) the question is

```text
∃ x y z. x = source ∧ E(x,y) ∧ E(x,z)
```

The same x fills both source ports. Nothing requires y and z to differ.
The fork has edges (a,b) and (a,c). The smaller graph has one edge
from root to leaf. Inclusion sends root to a and leaf to b. Projection
sends a to root and both b and c to leaf.

| Additional condition | Assignments on the fork | Assignments on the edge |
| --- | --- | --- |
| None | (a,b,b), (a,b,c), (a,c,b), (a,c,c) | (root,leaf,leaf) |
| y = z | (a,b,b), (a,c,c) | (root,leaf,leaf) |
| y ≠ z | (a,b,c), (a,c,b) | none |

`original` chooses (a,b,c). Projection gives `compressed`, whose
assignment even satisfies the extra equality in `merged`. Inclusion
then gives (a,b,b), losing the original z as proved by `lost`.
In the last row `distinct` separates the original recipients, while
`no-distinct` refutes every proposed distinct pair on the edge because
each target equals leaf. This constructive refutation supplies no signed
denial in a dialogue.

### Can the answers restore the order of the recipients?

If the editor tells us that the recipients differ, the last row
leaves two assignments, (a,b,c) and (a,c,b). Asking whether y and z
coincide now tells us nothing about their order. Learning the value of
y settles it, provided the editor recorded that value **before**
projection. After projection the answer is leaf in either case. Even
an editor who knows that the recipients once differed cannot reconstruct
their order from that answer.

These are the two cases `ordered` and `merged` in
[`Recovery.MixedRecipients`](../../agda/Recovery.agda). An origin here
is the ordered pair of choices for y and z, with x already fixed at a.
The question reads the first coordinate, either directly or through
`SourceFork.down`. The letters in the answer are labels in an editor’s
record. Adding b and c as constants to the signature would invalidate
the very fold under examination. The loss arises from the editor’s
decision to treat generation and procession alike in the comparison.
The two grants in `381` still distinguish them.

How much must an editor record when all four assignments are possible?
An editor might record y, record z, or say whether they coincide.
Each question has two possible answers. Any two questions suffice.
For instance, knowing that y is b and that z differs leaves only c
for z. With three possible recipients that last inference would fail.
What matters in general is that **each pair of distinct origins has
some selected question on which their answers differ**.

[`SeparatingQuestions`](../../agda/Recovery.agda) uses precisely this
witness from [`ResilientObservations`](../../agda/Separation.agda).
For a nonempty list of n origins, a list of permitted questions and
a fixed answer for each question at each origin, `boundedRecovery`
proves the following equivalence.

```text
(Separates → Decoder) × (Decoder → Separates)
```

Equality of origins and of answers must be decidable for this
construction. A decoder receives answers alone and must return each
listed origin on its own answers. It may choose its next question
in light of the last answer. The bound of **at most n − 1 questions**
comes from comparing the first two candidates. If they coincide, the
decoder discards one copy. Otherwise it asks a question separating
them. An answer matching the first rules out the second, while any
other answer rules out the first, even if it fits neither. All later
candidates remain available, so the true origin survives every step.
The bound counts questions along one path and allows repetitions.
The four assignments above need only two questions, although the
bound allows three.

Conversely, following an exact plan on two distinct origins must expose
a first different answer, since a common path ends with a single
choice. Decidable answer equality lets us exhibit that question.
Even without either equality test, `indistinguishable` rules out
**every finite depth** when two distinct listed origins agree on all
permitted questions. This sharpens the distinction between recovering
a [row of answers](../../agda/Manifestation.agda) and identifying its
source. The earlier `At.noRecovery` assumes a decoder respects pointwise
agreement. Here the restriction to asking questions ensures that
agreement. Unlike `Reception.Disclosure.Finite.lookupCriterion`, the
construction needs no enumeration of possible records. The guarantee
applies only to faithful answers from a listed origin. A plan may
return an arbitrary choice on an impossible record.

### Must the second question be chosen in advance?

Suppose the editor of the same four assignments can report the first
recipient but will identify the second only in connection with a
particular first recipient. The permitted questions now have yes or
no answers.

1. Is y = b?
2. Are y = b and z = b?
3. Are y = c and z = b?

Writing bc for (a,b,c), questions 1 and 2 leave cb and cc together.
Questions 1 and 3 instead leave bb and bc together. Even asking both
conjunctions misses a distinction, since bc and cc answer no to both.
Thus each fixed pair yields exactly three records. The reason for the
first two failures also suggests a remedy. Once we know y, we know
which conjunction can tell us anything about z.

After a yes to question 1 the editor asks question 2, and after a no
the editor asks question 3. In order bb, bc, cb, cc we get four
distinct paths, yes–yes, yes–no, no–yes and no–no. A single Boolean
answer cannot distinguish four assignments, so two questions along
each path suffice at the least possible worst-case depth. The earlier
bound of three allows this result but cannot decide it. The saving
depends on the menu. If the editor can report z on its own, the first
two coordinates already give a fixed solution.

An editor interested only in distinguishing cb from each of bb and
bc can stop after question 1. Requiring these two distinctions does
not require the third, between bb and bc. Closing the requirements
under transitivity would wrongly exclude this solution. A successful
leaf can therefore leave the origin uncertain.

If instead the editor needs to distinguish bb from both bc and cb,
only question 2 succeeds in one step. Replacing it with “Is z = b?”
would allow two fixed questions to recover all four assignments, yet
cost this editor a second question. The replacement groups bb with cb,
while questions 1 and 3 both leave bb with bc. Only the conjunction
of y = b and z = b singles out bb with one answer.

After projection even bc and cb coincide, so any question about the
projected coordinates alone must fail to distinguish that pair. All
these choices concern records of hypothetical assignments. They change
neither the separate grants of `381` nor their consequences.

[`Recovery.AdaptiveQuestions`](../../agda/Recovery.agda) decides this
more general problem for a finite list of permitted questions, a
finite list of required pairs and deterministic observations with a
complete finite enumeration of answers and decidable answer equality.
Only the endpoints of the listed pairs matter. A `Tree` may stop early
or repeat a question. A `Solution` at a given depth supplies such a
tree and rules out a shared path (`SamePath`) for each required pair.

The key to `decideDepth` is that a pair still needs attention on a
branch exactly when both endpoints have given every answer leading
there. With no such pair the search can stop, even on an unreachable
branch. Otherwise a question costs one unit of depth and must admit
a solution for every answer. Those solutions form the children of
the chosen question. Conversely, any successful tree with a pair
still present must begin with a permitted question, and its children
would solve precisely those remaining problems. Exhausting the menu
without such a question therefore refutes every tree within the
budget. This argument assumes faithful answers throughout.

`AdaptiveFork` checks all three answers for each assignment, the two
depths for full recovery and both partial requirements in Agda.
The [independent finite check](../../tests/test_theorem_separating_questions.py)
compares the decision with direct evaluation of every tree through
depth two for all 64 selections of pairs, before and after projection.
It runs with `python3.12 -B -m unittest tests.test_theorem_separating_questions`.

### Can we recover the omission without knowing how the editor read Cyril?

In the closing explanation of *Theotokos* in his second letter to
Nestorius, Cyril denies that the Word’s divinity took its beginning
from the Virgin. The [indexed Greek and local gloss](../../sources/catalog.json#L95-L109)
at `cyril-birth` locate the denial in the phrase τὴν ἀρχὴν τοῦ εἶναι.
The editor of `431` takes this clause to deny that Mary gave divinity
its origin. Why leave the very title Cyril is explaining to be proved?
An editor who also records the title directly would give exactly the
same answers while the argument is intact.

The [wider mapping](../../sources/04-ephesus/case.json#L4-L23) makes
the grounds of the title visible. Identity (I) lets us attribute the
child’s human birth (B) to the Word. Given his divinity (G), the
[title rule](../../casaubon/corpus.py#L68-L77) then licenses
`theotokos(mary)`. Neither the denial of divine birth (D) nor the
denial of divine origin from Mary (O) enters that inference. Only O
comes from the indexed clause. The links to [Early Church Texts](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and the [Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm)
identify the editions. Neither external text was consulted.

The [study of missing premises](../research/grant-bundles.md) tells
the reader which convention applies and limits what answers survive.
Here we withhold the convention but give the reader **every signed
conclusion** after exactly one of the nine premises disappears. Each
omission admits two assignments. One leaves the title to inference,
while the other adds it as a direct premise that survives every trial.
We compare these assignments separately, without pooling them. A
record contains every derivable sign but no proof histories. A question
is OPEN within this fragment when neither sign occurs.

Among the 18 assignments the computation finds **12 records**.
None of the nine original premises can be rederived here, so its
absence identifies the omission in every record. For each loss of
I, G or B the inferred title becomes OPEN while the direct title
remains SUPPORTED, giving six distinct records. The other six losses
give just one record apiece. Whether we remove D, O, union (U), the
child’s suffering (S), the denial of divine suffering (F) or the count
of one subject (C), the proof through I, G and B survives. Each such
record conceals the convention precisely because it settles the title.

This distinction gives a general criterion for deciding when two
origins may share a leaf. In [`TargetRecovery`](../../agda/Recovery.agda)
the target can be the omission alone or the entire editorial choice.
For a finite candidate list with decidable target equality,
`targetCriterion` equates recovery within a given depth with separating
every listed pair whose targets differ. The [reception criterion](../../agda/Manifestation.agda)
explains why agreement on a fixed record must imply agreement on the
target. Here the record itself depends on the tree we choose.
`decideRecovery` generates the required pairs and calls `decideDepth`
under the same finite menu and answer assumptions as for the fork.

For a successful tree, `decode` scans the candidates for the first
one whose path matches the supplied sequence of answers. It returns
nothing if none matches. On a reachable path the actual candidate
guarantees a match, and separation rules out a different target for
any earlier match. Conversely, any decoder must give one answer on
a shared path. Thus even an unrestricted decoder of those answers
cannot repair a failed separation. The fork still allows arbitrary
pair requirements, including lists that need not arise from a target.

What further observation could reveal the convention? We retain the
original record and ask for **only the title verdict** after one more
withdrawal. Each trial starts afresh from the damaged premises.
Withdrawing an already absent grant changes nothing. Withdrawing any
one of I, G or B breaks the inferred route in every previously tied
pair, yielding **18 records** for each of those three choices. Each
of the other six choices leaves **12**. With the initial record given,
the omission therefore costs zero further questions. Recovering both
choices takes one in the worst case, and even a fixed choice of I
suffices. Withdrawing O, when present, changes what can be proved
about divine origin without telling us how the title was recorded.
The intervention tests the editor’s practice and leaves the reading
of Cyril’s denial intact.

These are hypothetical withdrawals of individual local grants.
Retaining the book grant for `431` would supply the lost premise again.
No reply or later declaration enters the trial. Agda checks the general
recovery law and a two-omission example in `TargetExample`. The
[finite check](../../tests/test_theorem_separating_questions.py)
compares forward closure with backward search for all 18 assignments
and each of the nine interventions.

### How much must the editor withhold to expose the grounds of the title?

Withdrawing identity worked because it interrupted the attribution of
the child’s birth to the Word. Yet an editor might take Cyril to affirm
the Word’s human birth directly. On that reading, even a reader who
cannot establish the identity still has the premise needed alongside
divinity. What would now distinguish an editor who infers the title
from one who also grants it outright?

We start afresh with two hypothetical accounts, each granting I, G, B
and **H**, the Word’s human birth, `born(word,mary,human)`. Only the
second also grants the title directly, and that grant is protected.
Both H as a premise and the direct title are editorial additions.
In the registered `431` both remain conclusions. The trial uses just
these local grants, without a book or a prior omission. It leaves the
reading of the indexed denial of divine origin unchanged.

The [classification of book-free proofs](../../agda/GrantSupports.agda)
in `MarianTitle` explains why the two accounts initially agree.
The first has two inclusion-minimal supports for the title, {G, H}
and {I, G, B}. Withdrawing H alone leaves the second route free to
derive the very claim that was withdrawn. Conversely, withdrawing I
or B alone leaves the first route intact. The second account adds a
third support consisting of the title itself.

We apply the same withdrawal to each account and compare only the
resulting title verdicts. Each eligible grant costs one. The computation
tests every subset, including the empty set, under each policy.

| Eligible grants | Subsets tested | Separating subsets | All withdrawals of least cost |
| --- | ---: | ---: | --- |
| I, G, B, H | 16 | 11 | {G} |
| I, B, H | 8 | 3 | {I, H} or {B, H} |
| I, B | 4 | 0 | None |

The first two policies both reveal the convention in one question.
They differ in what that question costs. G occurs in both inferred
supports, so withdrawing it alone suffices. Once G is protected,
the editor must withhold H and also interrupt the identification
route by removing I or B. Protecting H as well preserves {G, H} even
if the editor withdraws everything permitted. Whenever the accounts
do separate, the first becomes OPEN in this fragment and the second
remains SUPPORTED. Neither supplies a denial of the title.

The same argument applies when a denial makes the difference.
For instance, SUPPORTED and BOTH agree on the affirmation and differ
only on the denial. For a given budget, [`BudgetWithdrawal`](../../agda/Recovery.agda)
proves the following `withdrawalCriterion`. A permitted withdrawal
within budget distinguishes the certified verdicts exactly when some
such withdrawal **spares a minimal support on one side and meets every
minimal support on the other**, for the same sign. Either side may
supply the surviving proof. The supports belong to the original
accounts, and meeting a support requires an actual withdrawn grant
in it. Both directions preserve the chosen withdrawal and its cost.

To see why, `Withdrawal` takes the original grants left after removal.
Given a certified verdict there, `signedObservation` and
`oppositeObservation` relate its two coordinates to derivations whose
leaves remain available. A surviving derivation yields a minimal
support inside the remaining grants by `PrivateSupply.Extraction`.
Where the sign is absent, searching the finite leaves of a proof of
any proposed minimal support must find a withdrawn grant. Otherwise
the proof could be replayed there. Conversely, a spared support
replays directly, while any surviving proof on the other side would
yield a minimal support missed by the withdrawal. Ruling out that
proof supplies no derivation of the opposite sign.

This [withdrawal argument](../research/fragile-readings.md) assumes
decidable membership in each removal and extraction for both signs
in every subscope of each original account. `PrivateSupply.byDeletion`
provides extraction given decidable grant equality and decidable
derivability of the relevant sign on finite grant lists. The policy
specifies permission and a natural-number cost separately. The proof
requires no enumeration of policies or actions. The finite trial
finds the minima by enumeration and checks both signs against backward
proof search on the same grants. Both Cyril trials run with

```sh
python3.12 -B -m unittest tests.test_theorem_separating_questions
```

### Which sentences does the proof cover?

In the fork, losing the order of the recipients still leaves a witness
to the original existential question. To see how far that preservation
extends, we need to specify what a question may ask of a witness.

For a fixed signature S, `Conjunctive` takes a set V of variables for
each sort. A `Witness` assigns **every** variable, even an unused one,
and proves the query under that assignment. For a finite existential
conjunction V contains the quantified variables by sort and the relations
used have finite arity. Agda also permits infinite variable or port sets.
The syntax tree is finite.

* `truth` imposes no condition. An `atom` fills each port with a variable
  of the required sort. Several ports may share a variable.
* `equal` compares variables of one sort. `named` equates a variable to a
  constant of that sort. A fresh variable with a name equation can thus
  stand for a constant in a tuple.
* Conjunction uses one environment for both branches. `preserve` maps
  facts by `keep`, equalities by congruence and name equations by
  congruence followed by `fixed`. Both recursive calls use the same
  image environment.

Thus `transport` works along any homomorphism. Maps both ways suffice
for the two implications about existence in `equivalent`. The retraction
equation additionally gives `returns`, pointwise recovery of variables
starting on the smaller side. This argument also applies to the
[fourth witness](#check-the-fourth-witness) via `ProductRetract.from-core`.
Existence of shared patterns neither pools grants nor recovers the
product’s universal mapping property. The inequality example rules out
an unrestricted extension. Some individual inequalities may still survive.

### Does a maker need the powers he employs?

In explaining the plural of Genesis 1:26, Philo gives the powers the
mortal part of the soul to make and reserves the rational part for God.
Suppose a reader of *On Flight and Finding* §§68–72 describes the
powers as indispensable. What in the division of work would warrant
that word? The [passage notes](../history/divine-plurals.md#why-would-a-creator-employ-help)
make the difficulty acute. In *On the Confusion of Tongues* §175
Philo denies that the Father needs help even as he describes work
entrusted to the powers. We read the denial about making anything
unaided as covering this very work.
Both readings here use the local paraphrases. The linked editions
were not consulted.

The preceding transport theorem would apply if we had a total map
preserving the whole signature. Here we have no counterpart in §175
for the rational part as such. Even the work entrusted to the powers
there is unspecified. We can compare the **positions in an assignment**
without identifying the tasks. In [the local records](../../casaubon/plurals.py)
each passage supplies its own occasion. From *Flight* take God, the
powers and the mortal part, in that order. Send them to principal,
recipient and task, leaving the rational part unmapped. Read these
positions in §175 as Father, powers and entrusted work. No name is
fixed across accounts. We keep one sort and three ternary predicates
on these ordered positions, delegation, need and recorded denial of
need. Only delegation is required to travel. The comparison leaves
out address, audience, execution, product and responsibility. In
particular, it cannot turn the [execution of punishment at Babel](../history/babel.md#who-takes-responsibility)
into the making of a component.

What ensures that the second step respects the first? In
[`Partial.Map`](../../agda/Patterns.agda) a graph assigns at most one
image to each value of each sort. A composite links x to z exactly
when some y links them through both graphs. For a tuple to cross,
every port must have such a path. Take the middle value at each port
to form a single intermediate tuple. If both maps preserve a predicate,
the first supplies its fact on this tuple and the second carries that
fact to the destination (`Partial.preserve`). Thus any predicates
selected on both legs survive. A missing path leaves the translation
undefined. If both legs reflect a predicate, the same intermediate
tuple carries its fact back in reverse order (`Partial.reflect`).

In `Delegation` only one triple in each scene can bear a fact. Its
three images are distinct and exhaust the target, so even the inverse
on these positions preserves delegation. More generally, reflection
of a predicate here is equivalent to having its source entry whenever
the target entry occurs. Apply reflection to the displayed triple
for necessity (`back`). For sufficiency, any target fact fixes all
three positions, each with just one preimage, so the source entry
supplies precisely the fact required (`lift-back`).

Now keep the roles of *Flight* and add need at the target alone.
**The editor supplies the inference that assigning this work means
God could not do it unaided.** The trial still preserves every recorded
fact in the three predicates going forward, yet reflection of need
would put an entry in an empty source table (`no-reflection`).
Neither historical record supplies that positive premise. Using §175
as the destination instead defeats reflection of the *denial*
(`no-denial-reflection`). The two failures have different force.
The trial exposes what a reader would have to add, while §175 tests
that addition against Philo’s own account. An empty table rules out
membership in this record. It supplies no assertion by Philo of the
opposite sign. This loss is an instance of the
[criterion for recovering an answer](../research/theory.md#how-much-must-accompany-the-conclusions).
Once we keep only the assignment of roles, all three records give
the same observation. No answer based on that observation alone can
distinguish silence, affirmation and denial.

A reader might mean that the powers are necessary **given a policy**
of reserving certain acts to them. Philo’s explanation of punishment
in *Confusion* §§180–182 gives that reading a motive. To establish
incapacity we would need evidence that the Father could not perform
the assigned work even if he chose to. Nor does §175 settle Cyril’s
narrower objection to [other gods as helpers](../history/divine-plurals.md#what-can-a-comparison-carry-across)
in *Against Julian* I.32–33. That comparison would need evidence
identifying the powers as such gods and the task as making humanity
in their image. Cyril’s record offers no delegation triple to test.

Here every mapped position could be recovered, yet the reasons for
employing a helper could differ. Even the positions can be lost when
we compose two reductions of the fork.

### Where does a pair of choices disappear?

Suppose two readers both choose c as the recipient in the source-only
fork. Their pair (c,c) survives the [diagonal reduction](#can-the-diagonal-still-pair-the-two-assignments)
of the square to one fork. Yet when the fork in turn reduces to the
single edge, expanding the result gives (b,b). Agreement between the
readers was enough to recover their pair at the first step. Why did
it cease to suffice?

Where `ProductRetract.combine` reduces two factors in parallel,
[`RetractComposition`](../../agda/Patterns.agda) follows one reduction
by another. For any three models of one signature, finite or infinite,
`compose` has type

```text
Retract A B → Retract B C → Retract A C
```

Write i and p for inclusion from A into B and projection back, j and q
for the corresponding maps between B and C. Inclusion now sends x to
j(i(x)), and projection sends z to p(q(z)). Both composites preserve
names and facts at every sorted port by the same map composition used
above. On the way back to A, q cancels j at i(x), leaving p(i(x)) = x.
Thus a sequence of reductions like the one in
[`search_core`](../../casaubon/explore.py) can retain a single projection.
The proof assumes the two supplied retractions and makes no claim about
how the search finds them.

Starting in C gives a sharper test. The two implications
`fixed→stages` and `stages→fixed` in `RetractComposition.Stages` say
that z returns unchanged exactly when **j(q(z)) = z** and
**i(p(q(z))) = q(z)**. To see why the second equality is necessary,
apply q to the claim that j(i(p(q(z)))) = z. Cancelling q after j
recovers the equality in B. Substituting it back leaves the first
equality in C. Conversely, the two equalities reduce the composite
to z. This test applies separately to every value of an assignment.

In `square-to-edge`, q takes the first coordinate and j repeats it,
while p and i are the fork projection and inclusion above. The target
(b,c) passes the test in the fork because b survives, but repeating b
loses c. The target (c,c) passes only the test in the square because
the fork sends c back to b. Both yield (b,b) for different reasons.
The diagonal can still move the vertex (b,c) when generation and
procession have separate predicates, although that pair then ceases
to be an edge target. The second loss requires a further freedom.
Sending c to b in the fork would destroy the procession fact under
the separate predicates of `381`, or move a named recipient if both
names were retained.

The intermediate fork itself shows why a retraction need carry no
minimality certificate. It retracts from its square even though sending
c to b and fixing a and b is a noninjective endomorphism. For
`SourceFork.core`, minimality needs a separate proof. Every endomorphism
of the edge fixes the named root and the only possible target, hence is
injective. By `CoreOf.bound`, every presentation admitting maps both ways
with this edge has at least two vertices.

### When has the last fold been found?

The proof for the edge can inspect every possible target. On a larger
graph, [the reduction search](../../casaubon/explore.py) takes a shortcut.
As soon as it sends x to y, it fixes y. This limits the search to
**idempotent** maps, those satisfying e(e(x)) = e(x) everywhere.
Yet `CoreOf.minimal` requires injectivity of *every* endomorphism.
Could a map that moves its own image still merge two recipients?

Adding a third unnamed leaf d to the fork makes the difficulty visible.
The extra leaf is a test of the argument, with no counterpart in the
creed. On the three arrows a → b, a → c and a → d, a map fixing a
can exchange b and c while sending d to b. It merges c and d, yet
moves their common image b. The search would never build that map.
Its square, however, fixes a, b and c and sends d to c. The exchange
has disappeared while the collision survives.

This distinction accounts for the gap between two counts in the
[exhaustive check](../../tests/test_theorem_retract_compose.py).
Of the 256 assignments on four vertices, 27 preserve the arrows and
the name a, since each leaf can go to any of three leaves. Six permute
the leaves, so 21 maps merge vertices. Only nine are proper idempotents.
Three choose a single fixed leaf and six choose two fixed leaves and
send the remaining one to either. Naming all four vertices leaves
only identity among the same 256 assignments. The difference comes
entirely from the constraints on maps.

[`FinitePowers`](../../agda/Patterns.agda) proves that **every
endomorphism has an idempotent positive power** given a list covering
the sorts and, for each sort, a list covering its values. Empty lists
and repeated entries are allowed wherever coverage holds. Each leaf
of a `Positive` proof contributes one copy of the original map, and
each branch composes two powers. Consequently the construction preserves
every name and fact at its sorted ports, even when the signature has
infinitely many relation symbols.

For one starting value x, the proof follows its orbit, removing a
position from the covering list at each step. When a position recurs,
a positive power fixes the value there. To work back along the path,
suppose a power h already satisfies h²(f(x)) = h(f(x)). Since h
commutes with f, that equation holds at all later points, including
h(x). Thus h³(x) = h²(x), and applying h once more shows that h²
is idempotent at x. This gives a power for one starting value.
Taking any further positive power preserves idempotence there, so
the proof can repeat the construction for each remaining value and
sort. The result of `idempotent-power` is one map that works everywhere.

The lemma `collision` explains why positivity matters. Once f sends
two values to the same place, every positive power agrees on them.
If all idempotents act as identity, the two values must therefore
have been equal. Even a refutation of every nonidentity idempotent
suffices for `no-fold→minimal`. Coverage chooses a list position for
each value. Equal positions give equal values, while different chosen
positions witness inequality and would expose a moved value.
Conversely, `minimal→no-fold` needs no finiteness. Injectivity cancels
the outer e in e(e(x)) = e(x). Given a retraction onto the finite
model, `certify` supplies the missing minimality field.

A successful fold and an exhausted search answer different questions.
With vertices in the order a, b, c, d and only a named, `search_core`
has made one reduction after nine visits but reports truncation.
The tenth visit completes the check on the remaining edge a → b.
Stopping early leaves open whether some unvisited branch contains
another fold. Agda proves the criterion conditional on exclusion of
all such maps. It does not verify Python’s enumeration, pruning or
budget accounting. Nor does minimality restore the assignments lost
on the way to the edge, or give it the product’s universal property.

### Reproducing the query check

Run `python3.12 -B -m unittest tests.test_warrant_partial` for the
[delegation check](../../tests/test_warrant_partial.py). It compares the
Agda entries with the two local records and a fresh copy of *Flight*
with need added. On the three mapped values each search tries all
27 functions, allowing collisions. The unique delegation map agrees
with the composite. In each comparison adding both signs to the
vocabulary leaves one forward map and eliminates the reverse map.

The [independent check](../../tests/test_theorem_separating_questions.py)
covers all eight selections of the three questions and all 24 candidate
orders for each separating selection. For every other selection it tries
every decoder on the reachable records. It runs with
`python3.12 -B -m unittest tests.test_theorem_separating_questions`.

The [successive reductions test](../../tests/test_theorem_retract_compose.py)
checks the six maps on names and edges, both starting vertices of the
edge and all nine pairs in the square. Only (a,a) and (b,b) return
unchanged. The same test file enumerates the star assignments under
both naming choices and checks the sixth power of each admissible
map with a named source. Six suffices here because every leaf reaches
a cycle within two steps and each possible cycle length divides six.
It also compares the nine- and ten-visit budgets. The command is
`python3.12 -B -m unittest tests.test_theorem_retract_compose`.

From the root, `python3.12 -B -m unittest tests.test_foundations_cores`
runs the [regressions](../../tests/test_foundations_cores.py). They check
the declarations and example, independently enumerate 27 and 8 assignments
and try all 27, 8, 9 and 4 functions for fork to fork, fork to edge, edge
to fork and edge to edge respectively. Python labels root and leaf a and b.
The tests compare the projection with Python’s search and repeat the
distinctness check with all three vertices named.

In a disposable copy of `agda/`, `agda --no-libraries --safe --without-K All.agda`
checks the development. Save the following as `Recipients.agda` there and
run `agda --no-libraries --safe --without-K Recipients.agda`.

```agda
{-# OPTIONS --safe --without-K #-}
module Recipients where

open import Base
open import Patterns
open SourceFork
open Q

back : Witness large (fork ∧ equal {tt} y z)
back = transport up merged

same : assign back tt y ≡ assign back tt z
same = snd (valid back)

returned : ∀ v → assign (transport down back) tt v ≡ assign merged tt v
returned = returns (ProductRetract.from-core core) merged tt

failure : (w : Witness small fork) → assign w tt y ≢ assign w tt z → ⊥
failure = no-distinct

open import Agda.Builtin.List using ([]; _∷_)
open import Closure using (here; later)
open FinitePowers large

finiteFork : Finite
finiteFork = record
  { sorts = tt ∷ []
  ; listed = λ { tt → here }
  ; values = λ _ → a ∷ b ∷ c ∷ []
  ; covers = λ { _ a → here ; _ b → later here ; _ c → later (later here) }
  }

foldPower : Power (up ∘ᵐ down) Idempotent
foldPower = idempotent-power finiteFork (up ∘ᵐ down)

stillMerged : run (Power.map foldPower) tt b ≡ run (Power.map foldPower) tt c
stillMerged = collision (Power.exponent foldPower) tt {b} {c} refl
```
