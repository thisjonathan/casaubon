# Which source pairs come from one term?

The creed attributed to Constantinople I names the Father when it
speaks of the Holy Spirit’s procession, his eternal origin. It names
both Father and Son when it turns to worship. Does the change from
one name to two mean that the Spirit proceeds from the Father alone?

To infer that the first clause excludes the Son, we would have to
assume that it names everyone from whom the Spirit proceeds.
On the inclusive reading in [Case 09](../../sources/09-florence/README.md),
[381, Exposition of the 150, Spirit](../../sources/03-constantinople/case.json)
gives us “from the Father” directly. For `381` the question of
exclusivity remains `OPEN`. The selected premises and rules yield
neither the claim that the Father is the sole origin nor its denial.

Florence shows why the distinction matters. In our reading of
[1439, Laetentur caeli, procession](../../sources/09-florence/case.json)
we grant that the Spirit proceeds from Father and Son jointly.
From that premise we can infer both that the Spirit proceeds from
the Father (`jointfather`) and that he does not proceed from
“the Father alone” (`jointnotsole`). The very premise that lets us
cite Florence alongside the creed for the Father’s part would put
the two in conflict if we supplied “alone” in the creed.

In Case 13 the relative clause in John 15:26 likewise gives us the
Father without “alone”. Even where the *Quicumque* names both Father
and Son, we still have to decide what the two names establish. On
the distributive reading we grant procession from the Father and
from the Son separately. No rule combines those grants into a joint
origin or tells us how many principles, or sources of procession,
to count. For Augustine’s *De Trinitate* V.14.15, as for Florence,
we grant joint origin and one principle separately. A reader could
accept Augustine’s count while questioning the editor’s identification
of Father and Son from the preceding argument.

Suppose now that two readers agree to count one principle but
disagree about who constitutes it. In [Origins](../../agda/Origins.agda)
each reader allows just one answer to the question of the Spirit’s
source. One gives the Father alone, the other Father and Son jointly.
The first reader thus goes beyond what we granted on the evidence
of the creed of 381 or John. We can record the two
answers side by side. Can we also write one expression for a source,
called a *term*, from which we can recover both answers?

A source has one place in `single a` and two ordered places in
`joint a b`. These ways of building a term are called *constructors*.
When we put a pair of people in each place, one from each reading,
`split` gives two *projections* by collecting left and right entries
separately. For example, `joint (a , b) (a , a)` gives `joint a a` on the
left and `joint b a` on the right.

For any two types of people P and Q in Agda’s `Set`, a term over
pairs P × Q that splits into (x,y) is a *preimage* of that pair.
**A preimage exists exactly when x and y have the same constructor.**
Neither projection changes the number of places, so a single and a
joint cannot be the two projections in either order. Checking both
constructors proves `splitShape`, and the equation `Preimage.projects`
transfers this agreement in shape to x and y. Conversely, `rebuild` pairs the
participants of two singles or matches first with first and second
with second for two joints, supplying both term and projection equation.

Since the two projections recover both entries of each place in order,
equal projections determine equal terms (`splitInjective`), even when
the same pair fills both places. Given two preimages, `preimageTermUnique` combines
one projection equation with the reverse of the other to apply this
result. It proves equality of the `term` fields only, leaving equality
of the `projects` proofs and of the complete records unclaimed.

In the example above the left participant repeats, so the right
projection alone determines the order. To check it, put the following
in a fresh `agda/Trial.agda` and run
`(cd agda && agda --no-libraries Trial.agda)`.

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

The closed [tables](../../agda/Trinity.agda) list every allowed
origin in each account. Their vocabulary, the signature `Σ₀`,
distinguishes people from principles and names the Father a, the Son b,
and the Spirit c. While `begets` and `proceedsTo` each link a principle
to a person, two other relations record how the principle is built.
`isSingle` links one person to the principle and `isJoint` links two
ordered persons to it.

The product `both` pairs people with people and principles with
principles. Each name goes with itself. A fact holds exactly when
the same relation holds on both sides.

| Fact | sole | jointPrinciple | Product principle |
| --- | --- | --- | --- |
| begets b | single a | single a | split (single (a,a)) |
| proceedsTo c | single a | joint a b | mixed |

For the Son’s generation the two accounts give us the same construction.
We can put the pair (a,a) in a single place. For the Spirit’s procession
the constructions differ, yet we can still pair the principles. The
pair `mixed` = (`single a`, `joint a b`) witnesses procession to c
because each side supplies the required fact (`common`). Since each
table allows just one answer, this witness is unique (`onlyMixed`).
`mixedLeft` and `mixedRight` recover the exact terms shown.

Now ask how to build that principle from paired people. An `isSingle`
or `isJoint` row ending at `mixed` would give us two equations, one
in each table. Pairing the equations would give a term splitting to
`mixed`, which `noMixedTerm` rules out. Thus `noSingleRow` and
`noJointRow` exclude every such row. The projections preserve facts
about construction, but a row on one side alone need not lift to the
product. Here the unique witness to procession lies outside both
constructor graphs.

Maps that preserve sorts, names, and facts are called homomorphisms.
Given two such maps from a common model, one into each table, we can
pair their values to get a map into the product. By the
[product law `unique`](../../agda/Patterns.agda), any map with those
projections agrees with it at every element of every sort.
Even `mixed` is fully determined by its two coordinates, although
no term constructs it from paired people.

## Check the example

The product keeps the two accounts separate. In Case 09 we can
instead pool the readers’ premises and ask whether the Spirit
proceeds from Father and Son jointly. Florence supplies the
affirmation throughout. When the reader of `381` temporarily adds
“alone”, the rule `solejoint` gives the pool a signed denial of
joint origin as well. The answer changes from `SUPPORTED` to
`BOTH` and back to `SUPPORTED` on withdrawal.

The proof that no term splits to `mixed` supplies no such denial
in either case. A term cannot have one place in one projection and
two in the other. Only because we closed the tables can we conclude
that **every** witness to the Spirit’s procession in their product
has this mismatch. To apply `sole` to the creed in Case 09 or to
John in Case 13 we would still need evidence that naming the Father
excludes the Son.

For the dialogues, Agda checks a different argument. To certify
that exclusivity is `OPEN` for the creed and for John, answers 78
and 139 in `Sessions.agda` rule out a derivation of either sign
in each reader’s initial context. Neither reader has a premise or
rule that establishes exclusivity. To rule out a denial the proofs
must also account for `jointnotsole`. Neither the creed nor John
supplies the joint origin that lets the reader of Florence apply
that rule.

The interpreter works forward from the premises, while the
certificate generator searches backward from the claim and its
denial. Both use the same premises and rules. Agda checks each
verdict against the context the generator supplies. We still have
to check that the context records the dialogue faithfully, that
the passage was transcribed accurately, and that it warrants the
premises the editor drew from it.

To check the tables and replay the dialogue from the repository root, run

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

## What if each projection forgets the order?

Order told us whom to pair. In Florence’s *ex utroque* (“from both”),
names can do the same work. The [catalog note for 1439](../../sources/catalog.json#L255)
identifies Father and Son from the preceding clause. Suppose instead
that each reader reports two participants, retaining repetitions,
with no rule for matching names across reports.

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

Preserving names would exclude the crossed row. Allowing swaps here
changes only the comparison, leaving the grants of `1439`, the ordered
constructor graph and the product law intact. A swap cannot change the
number of places, so the mixed case persists.

The [finite check](../../tests/test_theorem_symmetry.py) groups all 16
ordered joints over two people per side. Eight of the nine report pairs
have one reconstruction up to a whole swap. The table shows the sole
exception.

```sh
python3.12 -B -m unittest tests.test_theorem_symmetry
```

## Can the first pair settle a comparison of three readings?

Does agreement on one principle help us extend a match between two
readings to a third? Consider *ex utroque ... ab uno principio*. The
[local catalog](../../sources/catalog.json#L255) records the phrases
under `florence-principle`, document `1439`, *Laetentur caeli*
([Clerus.org, Denzinger §1300, concluding clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm)).
A tentative local gloss is “from both ... from one principle.” If
*uno* counted persons, the pair indicated by *utroque* would pose a
difficulty. It qualifies *principio*, so the
[case mapping](../../sources/09-florence/case.json) lets two persons
share one principle. Only the local excerpt, editorial note and mapping
were consulted. The preceding clause identifying the pair lies outside
the excerpt.

In [`ThreeViews`](../../agda/Origins.agda#L142) we hold the count
at one source for the Spirit and vary who participates in the third
reading. Repeating the closed `sole` table fixes the first two positions.
Neither copy attributes exclusivity to `381`.

| First two sources | Third source | One term over triples of people? |
| --- | --- | --- |
| `single a`, `single a` | `single a` | `single (a , a , a)` |
| `single a`, `single a` | `joint a b` | Impossible |

The first two sources give `single (a , a)` in both rows (`firstPair`).
In the first row we can extend the pair to a triple. In the second,
the third source needs two places. We still have a witness in the
product because `processionWitness` combines two copies of `proceeds`
with `together`. But `thirdObstruction` rules out a term projecting
to that witness.
Since the tables allow no other witness for procession to c,
`noUniform₃` rules out every such term. This constructive impossibility
supplies no signed denial to the dialogue.

### Which comparisons suffice?

For arbitrary P, Q and R in `Set`, `split₃` projects each participant
of a source over P × (Q × R) onto each coordinate. A `Preimage₃` of
(x,y,z) consists of a term and its projection equation. It exists
**exactly when** `SameShape` holds, meaning shape x = shape y and
shape y = shape z. The second comparison already detects the failure
in the table. There can be no further obstruction once both pass.

Each constructor projects to three sources with that constructor
(`necessary`). A change of constructor therefore contradicts one of
the two shape equalities. When both hold, `rebuild₃` gathers the
participants of three singles into one triple or, for joints, the
first slots into one triple and the second slots into another.

For example, `joint a a`, `joint b b` and `joint a b` determine
`joint (a , b , a) (a , b , b)`. Reversing the last source alone
reverses the two triples. Since `split₃Injective` recovers every
coordinate of each ordered slot, `preimage₃TermUnique` gives equality
of the terms for any two witnesses with the same projections. As
before, this leaves equality of equation proofs and records unclaimed.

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

One `single a` among reports of `joint a b` prevents reconstruction
even if everyone counts one principle. The pair and triple illustrate
a general rule for **ordered** reports. What takes the place of a
pair or triple when we have no fixed list of readings?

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
(`IndexedSources.pairwise`). Conversely, if the shapes agree in pairs,
any one reading j supplies the common shape (`IndexedSources.fromIndex`).
In `ThreeViews` the middle reading serves this purpose. If we can
prove there are no readings, there is nothing to check. Both a single
empty assignment and a joint of two empty assignments work
(`IndexedSources.emptyChoices`). So it suffices to have either an
index or a proof of emptiness.

Without either, the difficulty is choosing a constructor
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

The shape test settles whether three ordered reports can come from
one term. Suppose instead that three readers of *ex utroque* set
aside the common names and propose identifications in pairs. All
three sources are joint, but now we must respect the proposed
pairings as well.

Call the readings X, Y and Z, each with local labels a and b. A
report `aa, bb` pairs a with a and b with b, in either order. In
both examples each reading contributes the same two labels to its
two comparisons.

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
