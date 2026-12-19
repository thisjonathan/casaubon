# Which source pairs come from one term?

In [Origins](../../agda/Origins.agda), `split` projects each participant
of a source over P × Q. For arbitrary P and Q in Agda's `Set`, a pair
(x,y) has a preimage **exactly when x and y have the same constructor**.

* `splitShape` proves equality of the projected shapes by cases on the
  term. Substituting the equality `Preimage.projects` gives the necessary
  condition for any proposed preimage.
* `rebuild` supplies a term and its projection equation. Two singles pair
  their participants. Two joints pair first with first and second with
  second, even when a participant repeats. Neither mixed order admits
  the required shape equality.
* `splitInjective` proves that equal projections determine equal terms.
  For a joint, each projection retains both slots in order. Together they
  determine both coordinates of each slot, even if the slots coincide.
* `preimageTermUnique` composes one projection equation with the reverse
  of the other and applies injectivity. This proves equality of the
  `term` fields only. It leaves equality of the `projects` proofs and
  of the complete records unclaimed.

For example, try this in a fresh `agda/Trial.agda` and run
`(cd agda && agda --no-libraries Trial.agda)`. The left participant
repeats, so the right projection alone determines the order here.

```agda
{-# OPTIONS --safe --without-K #-}
module Trial where

open import Base
open import Trinity
open import Origins

example : (u : Preimage (joint a a) (joint b a)) →
          Preimage.term u ≡ joint (a , b) (a , a)
example u = preimageTermUnique u (rebuild (joint a a) (joint b a) refl)
```

## One witness, two different constructors

The signature `Σ₀` names people a, b, c (Father, Son, Spirit).
`isSingle` takes a person and a principle. `isJoint` takes two ordered
persons and a principle. `begets` and `proceedsTo` each take a principle
and a person. Maps preserve sorts, names and facts. In the product
`both`, names are diagonal and each fact requires the same relation on
both projections.

| Fact | sole | jointPrinciple | Product principle |
| --- | --- | --- | --- |
| begets b | single a | single a | split (single (a,a)) |
| proceedsTo c | single a | joint a b | mixed |

The closed [tables](../../agda/Trinity.agda) make `mixed` the unique
witness for procession to c (`common`, `onlyMixed`). The projections
`mixedLeft` and `mixedRight` recover the exact terms in the table.
But `noSingleRow` and `noJointRow` exclude **every** constructor row
ending at that witness. Pairing the two graph equations of such a row
would exhibit a term splitting to `mixed`, contradicting `noMixedTerm`.
Thus projections preserve graph facts, yet a graph fact in one factor
alone need not lift. The relational product allows principles outside
both graphs. Sharing an existential witness by pairing does not require
a common constructor. The [product law `unique`](../../agda/Patterns.agda)
compares homomorphisms into the product. Given both projected maps, it
determines the value at every element of every sort. That law applies
even at a value like `mixed`, where there is no source term to reconstruct.

## Check the example

From the repository root run

```sh
python3.12 -B -m unittest tests.test_law_origins
python3.12 -B -m casaubon run 09
```

The [test](../../tests/test_law_origins.py) uses one-element and ordered
two-element tuples for sources. Each factor has 3 people and 12 principles.
The test groups all 90 terms over the 9 paired people by projection.
Among 144 principle pairs, 9 single and 81 joint pairs each have exactly
one term, including repeated and reversed arguments. The other 54 have
none and split evenly between the two mixed orders. The test compares
all constructor rows and both origin tables. Python's one-sort product
also contains cross-sort pairs, which the test excludes from the two
domains. The tuple encoding and its correspondence to Agda are informal.

[Case 09](../../sources/09-florence/README.md) uses an inclusive reading.
[381, Exposition of the 150, Spirit](../../sources/03-constantinople/case.json)
grants procession from the Father. [1439, Laetentur caeli, procession](../../sources/09-florence/case.json)
grants joint origin and separately counts one principle. The rule
`jointfather` gives the inclusive conclusion for 1439. Exclusivity remains
OPEN for 381 in this fragment. Adding it hypothetically gives a signed
denial of joint origin via `solejoint` and makes the pooled answer BOTH
until discharge. Neither that denial nor the closed `sole` table follows
from the missing clause. The Agda obstruction concerns the chosen tables
and constructor graphs, independently of these dialogue judgments.
