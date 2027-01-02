# Which source pairs come from one term?

The creed attributed to Constantinople I says that the Holy Spirit
proceeds “from the Father”. On our reading of the decree of Florence,
the Spirit proceeds from Father and Son jointly. Does Florence
contradict the creed about the Spirit’s procession, his eternal
origin?

The creed names both Father and Son when it speaks of worship.
Why name only the Father for procession unless the writers meant
to exclude the Son? That inference assumes the clause on procession
names everyone from whom the Spirit proceeds. On the
[inclusive reading in Case 09](../../sources/09-florence/README.md),
we take [381, Exposition of the 150, Spirit](../../sources/03-constantinople/case.json)
to affirm procession from the Father directly. Whether the Spirit proceeds
from the Father alone remains `OPEN` for `381`. The selected premises
and rules yield neither that claim nor its denial.

The joint origin we grant in
[1439, Laetentur caeli, procession](../../sources/09-florence/case.json)
supports two distinct inferences. By `jointfather` we can
cite Florence alongside the creed for procession from the Father.
By `jointnotsole` we can also cite Florence against “the Father alone”.
If we supplied “alone” in the creed, the two accounts would still
agree about the Father’s part but would disagree about the Son’s.

How much can we infer from the names alone? In Case 13 the relative
clause in John 15:26 gives us the Father without “alone”. The
*Quicumque* names both Father and Son. On a distributive reading
we grant procession from each separately. No rule combines those
grants into joint origin or tells us how many principles, or
sources, to count.

Augustine gives us the count in *De Trinitate* V.14.15. A reader
could accept that count while questioning the editor’s identification
of Father and Son from the preceding argument. For Augustine, as for
Florence, we grant joint origin and one principle separately.

Suppose, then, that two readers agree on the count. Each allows
just one principle of the Spirit’s procession. One identifies it
with the Father alone, the other with Father and Son jointly.
The first reader goes beyond what we granted on the evidence of
the creed of 381 or John. We can record these hypothetical answers
side by side. Can we also write one expression for a source, called
a *term*, from which we can recover both answers?

In [the Origins model](../../agda/Origins.agda) a stands for the
Father and b for the Son. The first reader’s term `single a` has
one place for a person, and the second reader’s `joint a b` has
two ordered places. We call these ways of building a term
*constructors*. The constructor determines the *shape* of the
term, single or joint. To describe two readings in one term, we
put a pair of people in each place, one from each reading.
The operation `split` gives two *projections* by collecting left
and right entries separately. For example, `joint (a , b) (a , a)`
gives `joint a a` on the left and `joint b a` on the right.

Each projection takes one entry from **each** pair, so both
projections of a joint are joint. A single likewise projects to
two singles. No term can give our two readers’ answers in either
order.

For any two types of people P and Q in Agda’s `Set`, a term over
pairs P × Q that splits into (x,y) is a *preimage* of that pair.
**A preimage exists exactly when x and y have the same constructor.**
The argument for the two constructors proves `splitShape`. By
`Preimage.projects` the projections are x and y, so x and y must
agree in shape. Conversely, `rebuild` pairs
the participants of two singles or matches first with first and
second with second for two joints. It supplies both the term and
the projection equation.

Could two terms give the same answers? Together the projections
recover both entries of each place in order. Equal projections
therefore determine equal terms (`splitInjective`), even when the
same pair fills both places. For two preimages of (x,y),
`preimageTermUnique` combines one projection equation with the
reverse of the other to show that `splitInjective` applies.
It proves equality of the `term` fields only, leaving equality
of the `projects` proofs and of the complete records unclaimed.

In the example above, both left entries are a. Only the right
projection distinguishes the first pair from the second. The
following check asks Agda to prove that every preimage of `joint a a`
and `joint b a` has exactly the term we started with. Put the code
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

If no term recovers both readers’ answers, can we still say that
both readers give the Spirit a source? To ask just that question,
we need a place to record a principle before asking how each
reader constructs it.

The [closed tables of origins](../../agda/Trinity.agda) list every
origin each hypothetical account allows. Their vocabulary, the
signature `Σ₀`, distinguishes people from principles and names the
Father a, the Son b, and the Spirit c. The relations `begets` and
`proceedsTo` each link a principle to a person. Two further relations
record how the principle is built. `isSingle` links one person to
the principle and `isJoint` links two ordered persons to it.

The product `both` pairs people with people and principles with
principles. Each name goes with itself. A fact holds in the product
exactly when the same relation holds on both sides. Both accounts
trace the Son’s generation to the Father alone, so we can compare
that agreement with their different accounts of procession.

| Fact | sole | jointPrinciple | Product principle |
| --- | --- | --- | --- |
| begets b | single a | single a | split (single (a,a)) |
| proceedsTo c | single a | joint a b | mixed |

For the Son’s generation, a single place holds the pair (a,a).
For the Spirit’s procession, we can pair the principles even though
they differ in shape. Each side supplies the required fact, so
`mixed` = (`single a`, `joint a b`) witnesses procession to c
(`common`). The proofs `mixedLeft` and `mixedRight` show that the
projections recover the exact terms in the table. Since each table
allows just one answer, **every** witness to the Spirit’s procession
in the product must equal `mixed` (`onlyMixed`).

Could we build that principle from paired people? An `isSingle`
or `isJoint` row ending at `mixed` would give us two equations, one
in each table. Pairing the equations would give a term splitting to
`mixed`, which `noMixedTerm` rules out. Thus `noSingleRow` and
`noJointRow` exclude every such row. The projections preserve facts
about construction, but a row on one side alone need not lift to the
product. Here the unique witness to procession lies outside both
constructor graphs.

The uniqueness of `mixed` depends on the tables. The product law
makes a different claim about uniqueness. Maps that preserve sorts,
names, and facts are called homomorphisms. Given two such maps from
a common model, one into each table, we can pair their values to get
a map into the product. By the
[product law `unique`](../../agda/Patterns.agda), any map
with those projections agrees with it at every element of every
sort. Even `mixed` is fully determined by its two coordinates.
The product law does not require a term that builds it from
paired people.

## Check the example

What does the impossibility of building `mixed` tell us about the
creed in Case 09 or John in Case 13? The proof rules out a term
with the specified projections. It rules out every term for the
Spirit’s procession in this product only because the closed tables
allow no other witness. To use `sole` for either passage we would
still need evidence that naming the Father excludes the Son.

In the dialogues, a denial is itself a claim for which a reader
needs grounds. The impossibility proof supplies no such denial in
either case. To see what would justify denying joint origin, we
can follow the reader of `381` in Case 09. Instead of comparing the
readers’ conclusions separately, we pool their premises and ask
whether the Spirit proceeds from Father and Son jointly. Florence
supplies the affirmation throughout. When the reader of `381` adds
“alone”, the rule `solejoint` gives the pool a signed denial of
joint origin as well. The answer changes from `SUPPORTED` to
`BOTH` and back to `SUPPORTED` on withdrawal.

What grounds for exclusivity does the reader of the creed have
before the trial? We can ask the same question of John’s reader
in Case 13. In `Sessions.agda`, answer 78 for the creed and answer 139
for John certify `OPEN` by ruling out a derivation of either sign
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

The [Python test](../../tests/test_law_origins.py) checks which pairs
of principles we can build from paired people and compares all
constructor rows and both origin tables. It represents sources by
one-element and ordered two-element tuples. Each factor has 3 people
and 12 principles. Python’s one-sort product also contains cross-sort
pairs, which the test excludes from the two domains. The tuple
encoding and its correspondence to Agda are informal.

The test groups all 90 terms over the 9 paired people by projection.
Among 144 principle pairs, 9 single and 81 joint pairs each have exactly
one term, including repeated and reversed arguments. The other 54 have
none and split evenly between the two mixed orders.

The first command checks this finite example. The second replays
Case 09 so we can follow the pooled answer as the reader adds and
withdraws the premise of exclusivity. Run both from the repository root.

```sh
python3.12 -B -m unittest tests.test_law_origins
python3.12 -B -m casaubon run 09
```

## What if each projection forgets the order?

For two ordered joints we could pair the first person with the
first and the second with the second. In Florence’s
*ex utroque* (“from both”), names can do the same work. The
[catalog note for 1439](../../sources/catalog.json#L255) identifies
Father and Son from the preceding clause. Suppose instead that each
reader reports two participants, retaining repetitions, with no rule
for matching names across reports. If we also lose the order, can
we still recover whom we paired?

In [`UnorderedJoints`](../../agda/Origins.agda), `Fits` allows each
projection to exchange its slots independently. In comparing two
reconstructions, `Matches` allows us to exchange only the two
**whole pairs**. Both rows below give the same unordered reports.

| Reconstruction | First projection | Second projection |
| --- | --- | --- |
| `joint (a , a) (b , b)` | `joint a b` | `joint a b` |
| `joint (a , b) (b , a)` | `joint a b` | `joint b a` |

Swapping whole pairs in the first row still pairs a with a. The
second row pairs a with b. So the same two reports admit different
reconstructions even up to a swap. This is the witness `obstruction`
in `Minimal`, where the two labels stand for `left` and `right`.

When do the reports determine the pairing up to a swap? For any
P and Q in `Set`, `Fibre x u y v` fixes reports `joint x u` and
`joint y v`. The aligned term pairs x with y and u with v. The
crossed term pairs x with v and u with y. Both fit. **Every fitting
term matches the aligned term exactly when x = u or y = v.**

To see why repetition is necessary (`necessary`), suppose every
fitting term matches the aligned one. The crossed term fits, so it
too must match. Comparing the first pairs gives y = v if the terms
are equal, and x = u if one is the reversal of the other.

Conversely, if one report repeats a participant, reversing that
report makes no difference. In any fitting term we can therefore
take the order of the other projection for both (`sufficient`).
The projections then agree in order with those of the aligned term
or its reversal, so `splitInjective` applies. A counterexample thus
needs two distinct participants on each side. No decision procedure
for equality is required.

Preserving names would exclude the crossed row. Allowing swaps here
changes only the comparison, leaving the grants of `1439`, the ordered
constructor graph, and the product law intact. A swap cannot change the
number of places, so the mixed case persists.

The [finite check](../../tests/test_theorem_symmetry.py) groups all 16
ordered joints over two people per side. Eight of the nine report pairs
have one reconstruction up to a whole swap. The table shows the sole
exception.

```sh
python3.12 -B -m unittest tests.test_theorem_symmetry
```

## Can the first pair settle a comparison of three readings?

Suppose two readers agree both on the number of principles and on
who participates. How much does a third reader concede by accepting
their count? Florence’s *ex utroque ... ab uno principio* lets us
see why the two questions can come apart. The
[local catalog](../../sources/catalog.json#L255) records the phrases
under `florence-principle`, document `1439`, *Laetentur caeli*
([Clerus.org, Denzinger §1300, concluding clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm)).
A tentative local gloss is “from both ... from one principle.” If
*uno* counted persons, the pair indicated by *utroque* would pose a
difficulty. The numeral *uno* qualifies *principio*, so the
[case mapping](../../sources/09-florence/case.json) lets two persons
share one principle. Only the local excerpt, editorial note, and mapping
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

Both rows start with the same term `single (a , a)` (`firstPair`).
In the first row we can extend the pair to a triple by adding a.
In the second row the third source needs two places. No extension
of the single can supply them.

As in the two-reader comparison, each table still gives the Spirit
a source. In the second row we combine two copies of `proceeds`
with `together` to witness procession in the product
(`processionWitness`). The proof
`thirdObstruction` rules out a term projecting to that witness.
Since the tables allow no other witness for procession to c,
`noUniform₃` rules out every such term. This constructive impossibility
supplies no signed denial to the dialogue.

### Which comparisons suffice?

The second row fails as soon as we compare the second source with
the third. If both adjacent comparisons succeed, can the three
reports still fail to fit together?

For arbitrary P, Q, and R in `Set`, `split₃` projects each participant
of a source over P × (Q × R) onto each coordinate. A `Preimage₃` of
(x,y,z) consists of a term and its projection equation. It exists
**exactly when** `SameShape` holds, meaning shape x = shape y and
shape y = shape z.

Each constructor projects to three sources with that constructor
(`necessary`). Conversely, the two equalities tell us that all
three sources have the constructor of the middle one. For three
singles, `rebuild₃` gathers the participants into one triple. For
three joints, it gathers the first slots into one triple and the
second slots into another.

For example, `joint a a`, `joint b b`, and `joint a b` determine
`joint (a , b , a) (a , b , b)`. The first two sources repeat
their participants, so reversing the last source alone reverses
the two triples. Since `split₃Injective` recovers every
coordinate of each ordered slot, `preimage₃TermUnique` gives equality
of the terms for any two witnesses with the same projections. As
before, this leaves equality of equation proofs and records unclaimed.

The criterion requires neither finiteness nor origin facts. Whether a
term witnesses procession depends on the tables. The product law still
determines maps pointwise from their projections in both rows.

How often would the first comparison alone mislead us? The
[finite check](../../tests/test_theorem_three_views.py) projects
27 singles and 729 ordered joints over triples of people. Of the 1,728
source triples on a, b, and c, exactly 756 occur, each once. Checking
only the first pair would admit 324 more, including the second row
above. The second command checks the general proof in Agda.

```sh
python3.12 -B -m unittest tests.test_theorem_three_views
(cd agda && agda --no-libraries Origins.agda)
```

## What if there is no first reading?

In the comparison of three readings, the middle source gave us a
shape to look for in the other two. For an arbitrary family of
**ordered** reports we may have no reading to start from. What
would we need to know to construct one source for the whole family?

Let I be a type of readings and P(i) the type of people in reading i,
all in Agda’s `Set`. For each i we are given a source x(i) over P(i).
Where we used a triple of people for three readings, we now use an
assignment f giving a person f(i) at each i. To project a source s
over assignments into reading i, `lift` evaluates each assignment
in s at i.

The theorem in [`IndexedSources`](../../agda/Origins.agda) says
that **a source projecting to x(i) at every i exists exactly when
we can give a shape k and show that every x(i) has shape k**.
Projection preserves the constructor, so s itself supplies k
(`IndexedSources.necessary`).

Conversely, given k and the shape equalities,
`IndexedSources.reconstruct` reads the first participant of each
report to form one assignment. If k is the joint shape, it reads
the second participants to form another, even where the two
coincide. The shape tells us which constructor to apply to these
assignments. At each index we recover the given report without
deciding equality of people or indices. No equality of functions
or uniqueness of the reconstructed term is asserted.

### Does pairwise agreement supply the shape?

Any reconstruction makes the shapes agree in pairs because they
all agree with its own shape (`IndexedSources.pairwise`). Conversely,
if the shapes agree in pairs and we have a reading j, we can take
the shape of x(j) for k (`IndexedSources.fromIndex`). Even a proof
that there are no readings suffices. There are then no projection
equations to check, so both a single empty assignment and a joint
of two empty assignments work (`IndexedSources.emptyChoices`).

What if we have neither an index nor a proof of emptiness? We
must choose a constructor before we know whether any report will
constrain it. **Turning pairwise agreement into a reconstruction
for every family is equivalent to [weak excluded middle](Fourfold.md)**.
For every proposition A this principle gives either a refutation
of A or a refutation of its negation.

We apply the principle to “some report is single”. If no report
is single, all reports are joint. In the other case we can refute
the claim that no report is single. A joint report would establish
just that claim, since every other report must agree with it in
shape. This rules out joints, so every report is single. Either
way we have the shape needed for reconstruction
(`IndexedSources.fromWeakEM`).

For the converse, suppose we have a procedure that reconstructs
a source whenever the shapes agree in pairs. To recover weak
excluded middle for an arbitrary A, we use proofs of A and
refutations of A as indices, tagged so we can tell which we have.
Each proof reports a single and each refutation a joint, using just
one possible person throughout. Opposite indices would contradict
each other, so the reports agree in pairs.

The procedure must now give us a source. If it is single, there
can be no refutation of A, since the projection at that index would
have to be joint. For the same reason a joint rules out A itself
(`IndexedSources.toWeakEM`). This reduction concerns the general
procedure. It adds no assumption to the Florence comparison, where
the readings are given, and supplies no new premise about procession.

The [finite check](../../tests/test_theorem_uniform_many.py) compares
all 864 families on four person sets of sizes 2, 1, 3, and 2 with the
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

Each of the readings X, Y, and Z uses the local labels a and b.
In the report XY, for example, `aa, bb` pairs X’s a with Y’s a
and X’s b with Y’s b. We may list the two pairs in either order.
In both examples each reading contributes the same two labels to
its two comparisons. Only the pairing between Y and Z changes.

| XY | XZ | YZ | Triples |
| --- | --- | --- | --- |
| `aa, bb` | `aa, bb` | `aa, bb` | `aaa, bbb` |
| `aa, bb` | `aa, bb` | `ab, ba` | Impossible |

In the `control`, following X’s a into Y and Z gives the very pair
recorded by YZ. In the `obstruction`, the same route still gives aa,
which the last comparison excludes. This is the
[inconsistent triangle](../research/observations.md#a-criterion-for-every-row)
with an additional requirement. A reconstruction must recover **both**
rows of every report, including multiplicity. Finding one assignment
in a join would account for only one row.

Why can’t we repair the second example by reversing the order of
the pairs in YZ? In `ab, ba` the Y labels run from a to b, as in
XY, but the Z labels run from b to a, the reverse of their order
in XZ. Reversing YZ would bring the Z columns into agreement at
the cost of reversing the Y column.

In [`UnorderedTriangle`](../../agda/Origins.agda) the participant
types P, Q, and R are arbitrary. Each coordinate occurs in two
reports. At each overlap we compare the two columns for that
coordinate. We can keep the order if the columns agree or reverse
one column if it is the other’s reversal. `Local` asks only that
each comparison be possible. **A reconstruction exists exactly when
we can choose an even number of reversals across the three overlaps.**

Starting with two triples in a common order, we need no reversals.
Reversing a report switches the choices at two overlaps, so the
number of reversals stays even (`necessary`). Conversely, we can
keep XY fixed. Reversing XZ switches the choices at X and Z,
reversing YZ switches them at Y and Z, and reversing both switches
them at X and Y. Together with leaving both reports alone, these
are the four constructors of `Compatible` and exhaust the even
choices. Once the columns agree, reading across them gives the
two triples (`sufficient`).

If a column repeats a participant, either order works there.
Given local matches at all three overlaps, we can then choose
the order at that column to make the total even (`repeated`).
A failure despite local agreement needs two distinct labels in
every reading.

Could different choices give different triples? Two reconstructions
recover the same three reports, so on each report their rows match
either directly or in reverse. At least two matches have the same
direction, and any two reports cover X, Y, and Z. In that direction
all three individual projections agree, so `split₃Injective`
determines both triples. Thus `uniqueRows` allows only an exchange
of **whole triples**, without deciding equality on the participant
types or identifying proofs of the matches.

The [finite check](../../tests/test_theorem_symmetry.py) finds 40 locally
matching report triples over two labels. The 64 ordered joints realize
36 of them, each in one class under row exchange. The four failures have
one crossed pairing in any of three positions or three crossed pairings.

In each failure at least one reader’s a is paired with another’s b.
Preserving Father and Son by name throughout would exclude those
choices at the outset. The count of one principle alone could
never select the correspondence. This hypothetical loss of names
changes neither Florence’s grants nor the product law for maps
preserving names and facts.

```sh
python3.12 -B -m unittest tests.test_theorem_symmetry
```
