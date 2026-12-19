# When do two boundary witnesses combine?

In the [fourfold comparison](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold),
an outgoing bit asks for an arrow **to** the boundary. An incoming bit asks
for an arrow **from** it. The query point itself can lie outside the boundary.

## A converse for either bit

Fix types X and Y in Agda's `Set` and a predicate D on X × Y.
Write L(u) for a witness v with D(u,v), and R(v) for a witness u with
D(u,v). In [Fourfold.Boundary](../../agda/Fourfold.agda), the following
three conditions imply one another.

* `Rectangle` lets us construct D(u,v) from L(u) and R(v) for every u,v.
* `RebuildOut` says that if x points into L and y points into R, then
  (x,y) points into D. This must hold for **all** binary relations E on X
  and F on Y and all x,y.
* `RebuildIn` says that if x receives an arrow from L and y receives one
  from R, then (x,y) receives one from D, with the same quantifiers.

The product relates two pairs exactly when both coordinate arrows hold.
The coordinate projections preserve arrows. For any D, `projectOut` and
`projectIn` use the same boundary pair to supply both projection witnesses.
In reverse, `rebuildOut` and `rebuildIn` use `Rectangle` to admit the pair
selected by the two arrows, even if the original partners differ.

For `outForcesRectangle` and `inForcesRectangle`, choose equality for both
relations. Given L(u) and R(v), the two loops supply the factor witnesses.
The only possible joint endpoint is (u,v), so reconstruction gives D(u,v).
This concerns existence. It imposes no uniqueness on proofs or maps.
For a **fixed** pair of relations the converse can fail. With no arrows,
both reconstruction implications hold vacuously even on a diagonal.

## One edge tests both directions

Use one vertex sort, one immediate binary arrow, no names and two copies
of the chain a → b → c. Take D to be the three diagonal pairs. Both
projections are full. In the nine-vertex product consider the edge
(a,b) → (b,c).

| Query | Separate witnesses | Only possible joint witness | In D? |
| --- | --- | --- | --- |
| Outgoing at (a,b) | b and c | (b,c) | No |
| Incoming at (b,c) | a and b | (a,b) | No |

In `Diagonal`, `separateOut` and `separateIn` give the witnesses.
`noOut` and `noIn` eliminate any proposed joint witness into the empty
type. These are constructive impossibility proofs. No signed dialogue
denial or historical grant is involved.

## A missing pair that the chain cannot detect

Keep the same arrows and take all nine pairs except (a,c). In
`WithoutAC`, every u has partner b and every v has partner b. In
particular (a,b) and (b,c) witness L(a) and R(c). Joining those
projections would give the excluded (a,c), so `notRectangle` rules
out `Rectangle`.

Yet (a,c) is isolated. No chain arrow ends at a, so the first coordinate
of a product target rules out (a,c). No chain arrow starts at c, so the
second coordinate of a product source rules it out too. Thus `chainOut`
and `chainIn` can pair the supplied arrows directly at every query.
The very edge (a,b) → (b,c) that failed the diagonal tests now supplies
`exampleOut` at (a,b) and `exampleIn` at (b,c).

Across all nine queries the outgoing bit holds exactly on {a,b} × {a,b}
and the incoming bit on {b,c} × {b,c}. Both agree with the projected
tests everywhere. Switching to equality arrows puts a loop at (a,c)
and makes both reconstructions fail there. This is why the converse
quantifies over relations even when the fixed chain has real witnesses.

Run from the repository root.

```sh
python3.12 -B -m unittest tests.test_law_fourfold
(cd agda && agda --no-libraries All.agda)
```

The [finite test](../../tests/test_law_fourfold.py) checks both directions
at all nine points. For equality arrows it tries all 512 boundaries and
expects precisely the missing pairs in L × R to obstruct reconstruction.
For chain arrows it checks all rectangles, the diagonal and the boundary
missing only (a,c). Python uses membership in
finite sets for inhabitation and [product](../../casaubon/explore.py) for
paired edges. Agda checks the proof independently. The correspondence
between these representations remains informal.
