# An atlas of theological positions

What can we learn about the grounds of a judgment from the judgment
itself? Consider an editor who accepts Cyril’s argument that Mary bore
the Word in his humanity. Entering that conclusion among the direct
premises would appear to make no difference, since it already follows
from the reading of the letter. Yet it changes what the editor can
establish on common ground with another witness.

The atlas follows that difference from a single inference to the
structure of agreement across the collection. Each command produces
the same self-contained page with a different opening view. The page
works offline, and selecting another view preserves the comparison
where the two views share a question.

```sh
python3.12 -B -m casaubon visualize quotient -o positions.html
python3.12 -B -m casaubon visualize proof -o ephesus.html
python3.12 -B -m casaubon visualize agreement -o agreement.html
python3.12 -B -m casaubon visualize lattice -o lattice.html
python3.12 -B -m casaubon visualize obstruction -o procession.html
python3.12 -B -m casaubon visualize history -o history.html
python3.12 -B -m casaubon visualize quotient --json -o positions.json
```

The output path must be new. Without `-o`, the command writes to standard
output. The browser uses the same versioned data available through
`--json`. [The model](../casaubon/visualize.py) reads the registry and
the local catalog, while [the renderer](../casaubon/figures.html)
arranges the resulting sets and answers. No external scripts, styles,
or fonts are required.

## How the same answers can conceal different premises

In **Proof**, the two formulations of [Ephesus](studies/04-ephesus.md)
agree on the membership of every one of the 65 signed conclusions
reached anywhere in the collection. Each establishes 14 of them. Only
the second formulation adds the Word’s birth as a direct premise.
This is a hypothetical change to the editor’s mapping.

**Shared with 1994** retains just the direct premises that also occur
in the Catholic–Assyrian declaration. Neither the child’s birth nor
the identification of the child with the Word survives the intersection.
The second formulation nevertheless retains the Word’s birth and with
it the Marian title. **Shared with 451** reverses the situation. Here
both readings can recover the birth from the child’s identity and birth,
although neither can count on the extra premise.

Each node discloses the corresponding claim, grounds and Agda certificate.
The unchanged Ephesus panel uses the book grant. The other certificates
treat the displayed premises as local assumptions, so that reading a
whole document cannot restore a premise the comparison has removed.
The certificate can be saved as `Inspection.agda` alongside the project’s
`Base.agda` and `Councils.agda`. A catalog excerpt can supply context
without directly warranting a displayed premise. For example,
`cyril-birth` warrants the denial that Mary gave divinity its beginning.
The positive argument draws on the wider mapping.

## Which witnesses share a proof?

For a signed conclusion q, **Agreement** assigns a vertex to every
document whose grants establish q. A nonempty family of vertices forms a
simplex when the intersection of their grants still establishes q. A
minimal support S supplies a convenient description of this entire
complex. All documents containing S form a simplex, and every simplex
lies in one of these families because its common grants contain some
minimal support. Removing duplicate and strictly contained families
therefore gives precisely the facets.

For human suffering, Cyril’s twelfth anathema shares an explicit
affirmation with Gregory and a proof from crucifixion with Leo. Gregory
and Leo share neither. This failure of transitivity has a simple shape.
Gregory lies at the end of an edge attached to a filled triangle at
Cyril. The triangle contains Leo and Constantinople II as well. Ephesus
is an isolated vertex.

There is consequently no loop around a hole in this example. In fact,
**all 65 complexes have zero first cohomology over the field of two
elements**. Except for suffering, the maximal families of each conclusion
are disjoint. The atlas computes the first Betti number from the number
of edges less the ranks of the edge and triangle boundary maps. A test
compares an unfilled three-edge cycle with a filled triangle. The
conclusion depends on the current mappings and the restriction to one
signed conclusion at a time.

The **History** view keeps each document separate. Dated councils and
agreements appear in sequence, with other witnesses in a separate list.
Direct, derived, opposed and open answers make it possible to follow a
claim through the selected fragments without inferring dependence
between authors. A document key such as `John1526` encodes a reference,
not a date.

## What can another question distinguish?

The [common-ground study](research/common-ground.md) finds five
affirmations that some pair establishes separately but loses on
intersection. **Lattice** projects each witness onto the direct premises
appearing in minimal proofs of one selected affirmation. Closing those
projections under union and intersection gives the displayed finite
lattice. Its lines are covers under inclusion. Some combinations have
no single documentary witness.

**Quotient** considers the five affirmations together. The distinction
between a set of premises, a profile of available proofs and an answer
matters at each stage.

1. The minimal proofs use eleven distinct direct premises. Closing the
   projected documents under union and intersection generates 336 sets.
2. Two sets have the same proof profile when they contain exactly the
   same minimal supports. This gives 216 profiles. A support S survives
   intersection with a pool M precisely when it was available already
   and S is contained in M. Thus each test has a well-defined answer
   on a profile, even when several sets realize it.
3. Recording only which conclusions follow gives 18 distinct answers.
   The answer affirming all five conceals 96 profiles. Each successive
   test retains the original premises shared with the union of the
   named documents’ grants. The observer keeps earlier answers too.

| Observations retained | Distinct records | Largest group |
| --- | ---: | ---: |
| Original answers | 18 | 96 |
| Add Ephesus and the Quicumque | 45 | 24 |
| Add Constantinople II and Augustine | 144 | 2 |
| Add Gregory’s Letter 101 | 216 | 1 |

Selecting two profiles reveals a question and a pool that distinguish
them. Removing an observable can merge previously separate groups.
Even the finest resolution recovers only the available proofs. The
empty set and the single grant `god(word)`, for instance, supply none
of these proofs, so no intersection can distinguish them on these five
questions. The marks represent formal possibilities, without a claim
that each was historically espoused.

## What if an editor’s choices must cohere?

**Obstruction** follows the [procession study](studies/13-procession.md)
and the [compatibility argument](research/theory.md#an-obstruction-that-every-pair-misses).
For a single stipulated respect, suppose the number of contributors and
the number of principles each range over one and two. The Quicumque
names two contributors. Augustine supplies one principle. Each reading
is compatible on its own with an additional editorial convention equating
the two counts. Together the three constraints exclude every assignment.
Selecting a cell identifies which constraints exclude it. The example
locates the difficulty in a proposed way of counting, without attributing
that convention to either witness.

[Independent checks](../tests/test_visualize.py) compare every family of
suppliers with closure on its common premises and recalculate each
profile’s answers on every underlying premise set.
