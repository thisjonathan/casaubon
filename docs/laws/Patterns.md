# Which assignments survive a round trip?

Fix one signature in [Patterns](../../agda/Patterns.agda). A map
`f : A ⇒ B` sends each element to one of the same sort, fixes the
interpretation of every name and preserves facts at all typed argument
positions. Write `f ≈ f′` when the two assignments agree on every element
of every sort. Their proofs of preservation may differ.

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

In [Comparisons.Named](../../agda/Comparisons.agda), the fork has edges
a → b and a → c. The chain has a → b and b → c. We deliberately align
the three names, so each denotes its diagonal pair. The two predecessors
of c in the respective factors give the unnamed witness w = (a,b).
Take Q to be the core itself and check that the identity assignment
returns w to w. Save this as `RoundTrip.agda` beside the modules in a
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

The following example checks both claims about the fork as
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
```

The [independent Python test](../../tests/test_theorem_product_retract.py)
adds an unnamed leaf d with a → d on each side. The left fold sends d
to b and the right fold sends d to c. Both fix a,b,c. The product
therefore sends (d,d) to (b,c), one of nine retained pairs among
sixteen. The diagonal fold then leaves just three. The test checks
all vertices and edges of these maps and all 27 functions on the
three-vertex factor. It runs from the root with
`python3.12 -B -m unittest tests.test_theorem_product_retract`.
