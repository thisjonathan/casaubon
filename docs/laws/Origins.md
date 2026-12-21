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

## What if each projection forgets the order?

Florence’s *ex utroque* raises a question about comparison. If two readers
each report both participants, what tells us whom to pair across reports?
The [catalog note for 1439](../../sources/catalog.json#L255) identifies
Father and Son from the preceding clause. Matching by name fixes the
correspondence. Suppose instead that each report gives two participants,
retaining repetitions, with no rule for matching names across reports.

In [`UnorderedJoints`](../../agda/Origins.agda), `Fits` allows each
projection to exchange its slots independently. On a reconstructed term,
`Matches` allows a swap of the two **whole pairs**. Both rows below give
the same unordered reports.

| Reconstruction | First projection | Second projection |
| --- | --- | --- |
| `joint (a , a) (b , b)` | `joint a b` | `joint a b` |
| `joint (a , b) (b , a)` | `joint a b` | `joint b a` |

Swapping whole pairs in the first row still pairs a with a. The second
row pairs a with b. This is the witness `obstruction` in `Minimal`,
where the two labels stand for `left` and `right`.

For any P and Q in `Set`, `Fibre x u y v` fixes reports `joint x u` and
`joint y v`. The aligned term always fits. **Every fitting term matches
it exactly when x = u or y = v.** For necessity (`necessary`), the crossed
term also fits. Equality with the aligned term forces y = v, and equality
with its reversal forces x = u. For sufficiency (`sufficient`), a repeated
coordinate can follow either order of the other coordinate. The projections
then agree in order with the aligned term or its reversal, so
`splitInjective` applies. This also explains why a counterexample needs
two distinct participants on each side. No decision procedure for equality
is required.

The crossed row would be inadmissible if both readers had to preserve
the same names. It adds no procession fact to the grants of `1439`.
The ordered constructor graph and the product law for maps stay fixed.
Even independent swaps preserve shape, so the mixed case above persists.

The [finite check](../../tests/test_theorem_symmetry.py) groups all 16
ordered joints over two people per side. Eight of the nine report pairs
have one reconstruction up to a whole swap. The table shows the sole
exception.

```sh
python3.12 -B -m unittest tests.test_theorem_symmetry
```

## Can the first pair settle a comparison of three readings?

What does Florence count in *ex utroque ... ab uno principio*? The
[local catalog](../../sources/catalog.json#L255) records the phrases
under `florence-principle`, document `1439`, *Laetentur caeli*
([Clerus.org, Denzinger §1300, concluding clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm)).
A tentative local gloss is “from both ... from one principle.” The
[case mapping](../../sources/09-florence/case.json) lets a single
principle have two participants. The catalog attributes the identification
of Father and Son to the preceding clause, which lies outside the excerpt.
The numeral in *ab uno principio* counts principles. If it counted persons,
the very pair to which *utroque* refers would pose a difficulty. Only the
local excerpt, editorial note and mapping were consulted for this reading.

In [`ThreeViews`](../../agda/Origins.agda#L142), the first two factors
both use the closed `sole` table. Repeating it holds the first pair
fixed while we vary the third reading. These are three positions in
a comparison of two tables. Neither copy attributes exclusivity to
the Spirit clause of `381`.

| First two sources | Third source | One term over triples of people? |
| --- | --- | --- |
| `single a`, `single a` | `single a` | `single (a , a , a)` |
| `single a`, `single a` | `joint a b` | Impossible |

In both rows `firstPair` supplies `single (a , a)`. In the second,
`processionWitness` combines two copies of `proceeds` with `together`.
Thus the product has a principle related to the Spirit even though
`thirdObstruction` rules out a source term projecting to that principle.
Could another principle work? The closed tables force exactly those
three sources for procession to c. Hence `noUniform₃` rules out every
such term. This constructive impossibility supplies no signed denial
to the dialogue.

### Which comparisons suffice?

For arbitrary P, Q and R in `Set`, `split₃` projects each participant
of a source over P × (Q × R) onto each coordinate. A `Preimage₃` of
(x,y,z) consists of a term and its projection equation. It exists
**exactly when** `SameShape` holds, meaning shape x = shape y and
shape y = shape z. The second comparison already detects the failure
in the table. There can be no further obstruction once both pass.

* `necessary` uses the projection equation. Each constructor projects
  to three sources with that constructor.
* `rebuild₃` gathers the participants of three singles into one triple.
  For three joints it gathers the first slots into one triple and the
  second slots into another. A change of constructor contradicts one
  of the two shape equalities.
* `split₃Injective` recovers every coordinate of each ordered slot.
  For example, `joint a a`, `joint b b` and `joint a b` determine
  `joint (a , b , a) (a , b , b)`. Reversing the last source alone
  reverses the two triples. By `preimage₃TermUnique`, any two witnesses
  for the same projections have equal terms. Equality of their equation
  proofs or of the complete records remains unclaimed.

The criterion requires neither finiteness nor origin facts. Whether a
term witnesses procession depends on the tables. The product law still
determines maps pointwise from their projections in both rows.

The [finite check](../../tests/test_theorem_three_views.py) projects
27 singles and 729 ordered joints over triples of people. Of the 1,728
source triples on a, b, c, exactly 756 occur, each once. Checking only
the first pair would admit 324 more, including the second row above.

```sh
python3.12 -B -m unittest tests.test_theorem_three_views
(cd agda && agda --no-libraries Origins.agda)
```

## What if there is no first reading?

Florence’s *ab uno principio* gives us no reason to expect a single
participant in every reading. Even if all the readers count one
principle, a single report of the form `single a` among reports of
the form `joint a b` prevents reconstruction. Conversely, once the
readers have supplied **ordered** sources, agreement on the constructor
suffices however many readings we compare. The pair and triple above
are finite instances of this existence criterion.

Let I be a type of readings and P(i) the type of people in reading i,
all in Agda’s `Set`. A person in the product is an assignment f giving
a person f(i) at each i. To project a source s over assignments into
reading i, `lift` evaluates each assignment in s at i. The theorem in
[`IndexedSources`](../../agda/Origins.agda) says that **one source
projects to the prescribed x(i) at every i exactly when we can give
a shape k and show that every x(i) has shape k**.

Projection preserves the constructor, so s itself supplies k
(`IndexedSources.necessary`). In the other direction,
`IndexedSources.reconstruct` reads the first participant of each
report to form one assignment. For joint reports it reads the second
participants to form another, even where the two coincide. These
assignments give the required source without deciding equality of
people or indices. The equations hold at each index. No equality of
functions or uniqueness of the reconstructed term is asserted.

### Does pairwise agreement supply the shape?

Any reconstruction makes the shapes agree in pairs
(`IndexedSources.pairwise`). Given one index j, its report supplies
the common shape (`IndexedSources.fromIndex`). This explains why the
two successive comparisons in `ThreeViews` suffice. If I is provably
empty, every projection requirement is vacuous. Both a single empty
assignment and a joint of two empty assignments work
(`IndexedSources.emptyChoices`), so the reports cannot determine the
constructor. A decision giving either an index or a proof of emptiness
therefore suffices.

When neither is supplied, the difficulty is choosing a constructor
before we know whether any report will constrain it. **Turning pairwise
agreement into a reconstruction for every family is equivalent to
[weak excluded middle](Fourfold.md)**. For every proposition A this
principle gives either a refutation of A or a refutation of its negation.
Applying it to “some report is single” suffices. If that is impossible,
all reports are joint. If its negation is impossible, any joint report
would, by pairwise agreement, give precisely that negation. Thus every
report is single (`IndexedSources.fromWeakEM`).

For the converse, the indices are proofs of A and refutations of A,
tagged so we can tell which we have. Each proof reports a single and
each refutation a joint, using just one possible person throughout.
Opposite indices would contradict each other, so the reports agree
in pairs. A reconstruction with a single rules out a refutation of A,
while a joint rules out A itself (`IndexedSources.toWeakEM`). This
reduction concerns the general procedure. It adds no assumption to the
Florence comparison, where the readings are given, and supplies no new
premise about procession.

The [finite check](../../tests/test_theorem_uniform_many.py) compares
all 864 families on four person sets of sizes 2, 1, 3 and 2 with the
projections of 12 singles and 144 ordered joints. Exactly 156 families
occur. The one-person factor forces repetition in every joint, yet
changing just the last joint to a single still prevents reconstruction.
With no indices both constructors project to the same empty family.
An empty person set at an existing index instead leaves no family to
compare.

```sh
python3.12 -B -m unittest tests.test_theorem_uniform_many
```

## Can three pairings describe the same two participants?

Suppose three readers of *ex utroque* set aside the common names and
propose identifications independently in pairs. Each comparison tells
us which participant in one reading corresponds to which in another.
It can list those two pairs in either order. Since every source here is
joint, the ordered shape test always passes. Yet the pairings themselves
can prevent the readers from recovering two consistent triples.

Let X, Y and Z label the readings, each with local labels a and b.
The notation `aa, bb` pairs a with a and b with b. In both examples
every reading contributes the same two labels to each of its comparisons.

| XY | XZ | YZ | Triples |
| --- | --- | --- | --- |
| `aa, bb` | `aa, bb` | `aa, bb` | `aaa, bbb` |
| `aa, bb` | `aa, bb` | `ab, ba` | Impossible |

In the `control`, following X’s a into Y and Z gives the very pair recorded
by YZ. In the `obstruction`, the same route still gives aa, which the last
comparison excludes. This is the [inconsistent triangle](../research/observations.md#a-criterion-for-every-row)
with an additional requirement. A reconstruction must recover **both**
rows of every report, including multiplicity. Finding one assignment in
a join would account for only one row.

[`UnorderedTriangle`](../../agda/Origins.agda) gives an exact test for
arbitrary participant types P, Q and R. Each coordinate occurs in two
reports. Comparing its two columns, we can keep the order if they agree
or reverse it if one is the other's reversal. `Local` asks only that each
comparison be possible. **A reconstruction exists exactly when we can
choose an even number of reversals across the three overlaps.**

Reversing a report switches the chosen orientation at both its ends.
Starting with two triples in a common order and reversing
any selection of reports therefore gives an even choice (`necessary`).
Conversely, with XY fixed, the four constructors of `Compatible` describe
reversing neither report, XZ alone, YZ alone or both. These exhaust the
even choices. Once the columns agree, reading across them gives the two
triples (`sufficient`). If a coordinate repeats a participant, either order
works there, so any local matches at the other two overlaps can be completed
(`repeated`). A failure needs two distinct labels in every reading.

Even when several choices work, they recover the same rows. Comparing
two reconstructions gives three matches, each direct or reversed. At least
two have the same direction, and any two cover X, Y and Z. In that direction
`split₃Injective` determines both triples. Thus `uniqueRows` allows only an
exchange of **whole triples**, without deciding equality on the participant
types or identifying proofs of the matches.

The [finite check](../../tests/test_theorem_symmetry.py) finds 40 locally
matching report triples over two labels. The 64 ordered joints realize
36 of them, each in one class under row exchange. The four failures have
one crossed pairing in any of three positions or three crossed pairings.
Preserving Father and Son by name throughout would exclude those choices
at the outset. The count of one principle alone could never select the
correspondence. This hypothetical loss of names changes neither Florence’s
grants nor the product law for maps preserving names and facts.

```sh
python3.12 -B -m unittest tests.test_theorem_symmetry
```
