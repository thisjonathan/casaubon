# An atlas of theological positions

[Open the prepared atlas](atlas.html) · [The geometry of agreement](research/agreement-topology.md) · [What a summary preserves](research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)

## From the passage to a comparison

The single HTML file opens offline. On GitHub, **Download raw file**
saves the page for a browser. A short edition identifier in the footer
depends on the data, the opening view and the renderer. The archive
includes this edition. Generating `passage` from the same checkout
reproduces it byte for byte.

**Passage** begins with two participles in Cyril’s Twelfth Anathema.
The editor treats suffering and crucifixion in the flesh as separate
direct claims. Choosing **Record only crucifixion** preserves what
Cyril’s excerpt establishes under the editor’s rules. The table shows
why the difference reappears when we ask what he shares with Gregory.
The two hypothetical readers illustrate how much depends on accepting
the inference itself. The second table changes the unit of comparison,
starting each time from the complete clauses.

**Follow this reading into the triangle** carries the chosen record
to Topology. Switching between the two records removes or restores a
side. With the full record, **Support families** shows what happened
to the proof carried by both witnesses. The smaller diagram can be
checked against the [explicit list of collapses](research/agreement-topology.md#a-certificate-for-the-shape-of-the-loop).

The last three rows in **How large is a witness?** try a [fourth
witness](research/agreement-topology.md#a-fourth-witness). John of
Damascus supplies the Marian title, suffering and crucifixion in
IV.7. His discussion of Christ’s mind in III.6 changes the second
loop only if both chapters count as one witness. These rows always
start with the registered collection.

## How to generate a fresh edition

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
mkdir -p dist
python3.12 -B -m casaubon visualize passage -o dist/reading.html
python3.12 -B -m casaubon visualize topology -o cycles.html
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

## What fills the triangle?

**Topology** opens on the [triangle of agreements](research/agreement-topology.md)
between Gregory, Cyril and Constantinople II. The solid sides show a
common proof of the Passion. The dashed side joins witnesses who share
a proof of the Marian title. Switching the second question to Christ’s
human mind preserves the same loop, which also survives when all three
questions are allowed. The panel reports the dimension of first
cohomology over the field of two elements for the full collection.
A separate calculation checks whether this particular triangle
survives among all the other witnesses.

Withholding **Cyril12 · suffering** removes a side. After **Reset**,
recording suffering directly at **553 · Anathema 3** fills the face.
The council’s own [wording](research/agreement-topology.md#what-did-the-council-itself-say)
warrants testing this second reading. Both edits preserve every
individual verdict. Selecting 553 shows which proofs the council can
now supply. With all edits reset, **Shared verdicts** fills the same
face by asking only whether each witness affirms suffering. The
**Anathema I** option adds the Marian title to the excerpt from XII.
With the human mind selected, the loop then survives for the pair
but bounds a face in the three-question union.

Withholding **553 · title** brings a fourth witness into view. The
declaration of 1994 can connect Gregory and the council through two
different proofs of the title. The number of pairs with nonzero
first cohomology rises from two to six. The census lists every
nonzero pair, including those outside the picture. Each option
changes only this experiment. The source notes retain the registered
mapping throughout.

**Support families** gives the other side of the document–proof
relation. Its vertices are the maximal supplier families in the full
corpus. Selecting a letter reveals the argument, the witnesses and the
intersections with other families. **All labelled supports** includes
proofs with smaller or identical supplier sets. Each entry pairs a
conclusion with a set of premises. For example, Leo’s assertion of
crucifixion can support two conclusions, crucifixion itself and the
Word’s suffering. These count as two entries even though the premise
is the same. Repeating the proof of suffering from crucifixion adds
no further entry.

With the original reading, **Passion + title + mind** followed by **Collapse free faces**
reduces the five-family nerve to a circle. A crossing of lines alone
carries no information. The list of maximal faces specifies exactly
which groups have a witness in common.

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

Could the second formulation have come from recombining documents?
Both witnesses that grant the Word’s human birth directly, 553 and
1994, also grant the title. That implication between direct grants
survives every union and intersection, so the hypothetical reading
falls outside the generated lattice. The warning in **Proof** names
the witnesses and the missing premise. It disappears after intersection
with 451, which removes the extra grant.

The [membership test](../casaubon/agreement.py) works on all direct
grants. For each proposed premise, intersect all the documents
supplying it. A missing supplier or an intersection that forces an
unwanted grant rules out the proposal. Conversely, when each
intersection stays inside the proposal, their union recovers it.
For the empty proposal the intersection of all documents must itself
be empty. This checks membership without generating the entire lattice.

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

The **Exchange** sequence pairs 553 with the Quicumque and 431 with
Augustine. It raises the first count from 45 to 75 and halves the
largest remaining group from 24 to 12. The **Six witnesses** sequence
keeps that first test, then uses 451, Augustine and Gregory together,
leaving 431 alone for the last test. With all five questions visible
the successive counts are **18, 75, 162 and 216**. These counts are
optimal even if later tests may depend on earlier answers.

Selecting two profiles reveals a question and a pool that distinguish
them. Removing an observable can merge previously separate groups.
Even the finest resolution recovers only the available proofs. The
empty set and the single grant `god(word)`, for instance, supply none
of these proofs, so no intersection can distinguish them on these five
questions. The marks represent formal possibilities, without a claim
that each was historically espoused.

### Why adaptivity cannot improve those counts

A test retains a subset of the original eleven premises and reports
the same five answers. For an upper bound we can even allow subsets
that no pool of witnesses supplies. Nine binary coordinates describe
the proof profiles, as the [finite check](../tests/test_atlas_recovery.py)
verifies. They record direct grants in the original premise set.

| Coordinates | Meaning in order | Constraint |
| --- | --- | --- |
| $D,I,T$ | Birth of the Word, birth of the child, Marian title | $D\Rightarrow T$ |
| $X,K,S$ | Child suffered, Word crucified, Word suffered | $X\Rightarrow I$ |
| $J,F,L$ | Joint origin, procession from the Father, procession from the Son | $L\Rightarrow F$ |

The remaining two premises are the Word’s divinity and the identity
of the child with the Word. In the generated lattice both birth
grants imply divinity and the child’s birth implies identity.
Consequently these two premises never vary the availability of a
proof once the nine coordinates are fixed. A test can still remove
either premise. For instance retaining the child’s birth without
identity disables that proof of the Word’s birth.

**One test.** Initially the birth and title answers are
$(D\lor I,T\lor D\lor I)$. The six admissible triples split into
two singleton groups and a group of four where both answers hold.
In that last group only one triple lacks the direct title. If the
test retains the title, the other three can differ only on birth.
If it removes the title, the new title answer depends only on the
new birth answer and whether the test retained divinity. Either way
the group yields at most three new answers, giving at most five
records altogether.

The procession answers $(J\lor F,J\lor L)$ likewise split six
triples into groups of one, one and four. Keeping joint origin ties
three members of the last group together. Dropping it leaves at
most three combinations of $F,L$. Suffering, initially
$X\lor K\lor S$, gives at most three records since only an initial
affirmation can split. Within each initial answer the bounds multiply.
Summing these products over initial answers gives at most
$5\cdot5\cdot3=75$ records, even if that initial answer determines
the choice of test.

**Two tests.** Fix the birth and procession triples. At any point in
an adaptive strategy only the suffering answer can now branch. Three
birth triples lack $I$, forcing $X$ to be absent and leaving at most
four possibilities for $K,S$. For the other three birth triples a
negative initial answer still determines all three suffering grants,
while an initial affirmation allows at most four records after two
binary tests. Including the six procession triples gives at most
$(3\cdot4+3\cdot5)\cdot6=162$ records. The fixed six-witness sequence
attains both bounds and then recovers every profile.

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
