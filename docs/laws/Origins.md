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
both graphs. Its [pointwise pairing laws](../../agda/Patterns.agda)
concern entire homomorphisms. Sharing an existential witness by pairing
does not require a common constructor.

## Check the example

From the repository root run

```sh
python3.12 -B -m unittest tests.test_law_origins
python3.12 -B -m casaubon run 09
```

The [test](../../tests/test_law_origins.py) uses one-element and ordered
two-element tuples for sources. Each factor has 3 people and 12 principles.
Among 144 principle pairs, 9 single and 81 joint pairs reconstruct.
The other 54 split evenly between the two mixed orders. The test compares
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
