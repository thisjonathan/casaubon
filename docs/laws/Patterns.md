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
