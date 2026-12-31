# An atlas of theological positions

[Open the prepared atlas](atlas.html) and choose **Record only crucifixion**.
Compare the highlighted **Short** column with **Both**. Suffering
still follows for **Cyril alone**. The row **Only shared premises**
changes from **Follows** to **Open**. On GitHub, **Download raw file**
saves the page for offline use in a browser.

## From the passage to a comparison

The two participles in Cyril of Alexandria’s Twelfth Anathema say
that the Word of God, the Son, suffered in the flesh and was crucified
in the flesh. In **Passage** the editor infers suffering from crucifixion.
A claim taken directly from a text is a *premise* or *grant*. Pooling
Cyril’s premises with Gregory’s keeps whatever either supplies, so
the proof from crucifixion still works in the pool.

Gregory of Nazianzus describes Christ as *capable* of suffering.
The atlas reads his wider argument in Letter 101 as affirming that
Christ *did* suffer. Even on that reading, Gregory can share only
Cyril’s first clause. His excerpt supplies no crucifixion premise.
Cut the first clause and their common evidence leaves suffering
**Open**, establishing neither the claim nor its denial.

Choose **Record both clauses**. The hypothetical readers under
**Who accepts the inference?** can both cite suffering directly.
Shorten Cyril again and only Reader A can still affirm it. Reader B
withholds the inference without denying the event.

**Follow this reading into the triangle** shows the missing agreement
as a missing side in **Topology**. Select **Reset** to restore it.
[The geometry of agreement](research/agreement-topology.md) asks
whether Gregory’s letter warrants the step from capacity to event.

## How to generate a fresh edition

Each HTML command sets a different opening view. Switching
views preserves a comparison where the questions coincide. The footer
identifies the edition by its data, opening view and renderer. From
the same checkout, `passage` reproduces the archived edition byte for byte.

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

With the original reading restored, trace the [triangle of agreements](research/agreement-topology.md)
in **Topology**. The solid sides both concern the Passion, Christ’s
suffering. Gregory and Cyril can cite suffering directly, while Cyril
and Constantinople II (553) can infer it from crucifixion. To get back
to Gregory along the dashed side we change questions. Gregory and the
council both call Mary *Theotokos*, Mother of God. The middle stays
empty because no one argument for either claim serves all three.

Withhold **Cyril12 · suffering** to erase the Gregory–Cyril side.
Now select **Reset** and record suffering directly at **553 · Anathema 3**.
The council’s [wording](research/agreement-topology.md#what-did-the-council-itself-say)
describes what the Word willingly endured in the flesh. Select 553 to
see how this reading gives the council a second proof. All three can
now cite suffering directly, so the triangle fills. Both edits leave
every individual verdict intact.

After **Reset**, **Shared verdicts** fills the same triangle for a
different reason. Each witness already affirms suffering if we allow
each its own argument. Return to **Common proofs** and substitute
Christ’s human mind for Mary’s title. The same loop appears and
survives even when all three questions count. Add the title from
**Anathema I** to Cyril’s XII and the distinction matters. The loop
survives for suffering and mind alone, but adding the title to the
questions fills it because all three now grant it.

The count above the picture measures independent loops across the
collection (the dimension of first cohomology over the field of two
elements). A separate check follows this particular triangle. Select
**Reset**, return to **Suffering + Theotokos** and withhold **553 · title**.
The declaration of 1994 appears, connecting Gregory and the council
through two different proofs of the title. The census of question
pairs with a hole grows from two to six, including pairs outside
the picture. These trials leave the source records unchanged.

What if a witness spans several passages? Back in **Passage**, each
row of **How large is a witness?** starts from the registered collection,
whatever your edits. The last three add a [fourth witness](research/agreement-topology.md#a-fourth-witness).
John of Damascus supplies Mary’s title, suffering and crucifixion in
*Exposition* IV.7, filling the loop involving Mary’s title. The other
loop requires Christ’s human mind from III.6 and crucifixion from IV.7
in one witness.
Citing the chapters separately leaves that loop intact.

To see which proofs occur together, return to **Topology**, select
**Reset** and open **Support families**. Select a letter for a proof
and the maximal family of witnesses supplying it. Lines join families
with a common witness. For larger groups read **Maximal faces shown**.
Crossings alone mean nothing. **Passion + title + mind** followed by
**Collapse free faces** reduces the five-family diagram to a circle.
Compare the [explicit list of collapses](research/agreement-topology.md#a-certificate-for-the-shape-of-the-loop).

**All labelled supports** restores entries with smaller or identical
families. Each pairs a conclusion with its premises. Leo’s assertion
of crucifixion supports two conclusions, crucifixion itself and the
Word’s suffering. Repeating the latter proof adds no third entry.

## How the same answers can conceal different premises

Could we recover those proofs from the answers alone? In **Proof**,
[Ephesus](studies/04-ephesus.md) (431) infers that Mary bore the Word
in his humanity because she bore the child and the child is the Word.
A hypothetical alternative also records the Word’s birth directly.
Both readings establish the same 14 of the 65 signed conclusions
(affirmations or denials) reached anywhere in the collection.

Choose **Shared with 1994**. The Catholic–Assyrian declaration shares
neither premise of that inference. Only the alternative retains the
Word’s birth and, with it, Mary’s title. Under **Shared with 451**
the extra premise drops out, but both readings can infer the Word’s
birth from the child’s birth and identity.

Look for the warning **Outside the document lattice** under **Shared
with 1994**. Both witnesses granting the Word’s birth directly, 553
and 1994, also grant the title. Pooling records or keeping only shared
premises can never leave the first grant without the second, as the
alternative does. Removing the extra grant with 451 clears the warning.

The [membership test](../casaubon/agreement.py) checks all direct grants
without generating every combination (the lattice). For each proposed
premise, take the intersection of all records supplying it. A missing supplier or an
unwanted grant in any intersection rules out the proposal. Otherwise
the union of the intersections recovers it. The empty set requires that all documents
have no grant in common.

Select a node for its claim, grounds and Agda certificate. Only the
unchanged Ephesus panel uses the whole document as a book grant. Agda
checks the others under local assumptions so a discarded premise cannot
slip back in. Save `Inspection.agda` alongside `Base.agda` and `Councils.agda`.

Whether the passage warrants a premise requires a separate judgment.
The excerpt `cyril-birth` warrants the denial that Mary gave divinity
its beginning. The positive argument draws on the wider mapping.

## Which witnesses share a proof?

**Proof** shows one partner at a time. Choose suffering in **Agreement**
to see all the witnesses who affirm it. Gregory shares Cyril XII’s
direct affirmation, while Leo shares Cyril’s proof from crucifixion.
Gregory and Leo share neither. Under **Maximal families**, Gregory’s
line meets a filled triangle at Cyril. Leo and Constantinople II
complete the triangle. Ephesus stands alone.

Each point represents a document establishing the selected conclusion.
A group forms a face (simplex) when its common premises still suffice.
It must then share a *minimal support*, enough premises to establish
the claim with none to spare. Collect the witnesses for each support
and discard duplicate groups and those contained in larger ones.
The remaining groups are the facets.

Getting back to Gregory in **Topology** took a second question.
With the current mappings and one signed conclusion at a time,
none of the 65 diagrams has a hole. Only for suffering do distinct
facets overlap. In technical terms, all 65 complexes have zero first
cohomology over the field of two elements. The atlas computes the
first Betti number by subtracting the ranks of the edge and triangle
boundary maps from the edge count. A test contrasts an unfilled
three-edge cycle with a filled triangle.

For witnesses missing from the diagram, turn to **History**. It shows
direct, derived, opposed and open answers for each fragment. Dated
councils and agreements appear in sequence, which alone cannot establish
influence. Other witnesses appear separately because keys such as
`John1526` identify passages rather than dates.

## What can another question distinguish?

**History** leaves open whether witnesses who agree can defend their
answer together. The [common-ground study](research/common-ground.md)
finds five affirmations that some pair loses on keeping only shared
premises. They concern the Word’s suffering and birth, Mary’s title
and the Spirit’s procession from the Father and from the Son.

Choose suffering in **Lattice**. Keep only each witness’s premises
relevant to minimal proofs of suffering. Pooling sets (union) and
keeping shared premises (intersection) generates positions that no
single witness need occupy. Lines connect smaller sets to larger
ones with no intermediate position.

**Quotient** considers all five questions together. Recall Cyril’s
two clauses. His **premise set** lists what the editor records directly.
His **proof profile** lists the minimal supports available, including
both ways to establish suffering. His **answer** records only which
claims follow. Shortening Cyril changes the set and profile while
preserving the answer. [What a summary preserves](research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
explains why the difference matters.

Combining records as in **Lattice** across the eleven premises used
in these proofs gives 336 premise sets. Sets with identical minimal
supports share a mark, leaving 216 profiles. Grouping marks by answer
leaves 18 groups. The largest contains 96 profiles affirming all five claims.

Select two marks to find a question and a pool that distinguish them.
Each test keeps the original premises shared with the named documents
taken together. A proof survives exactly when the pool contains every
premise it needs, so every set behind a mark gives the same result.
The table tracks the **Original five witnesses** sequence with all
questions visible and earlier answers retained.

| Observations retained | Distinct records | Largest group |
| --- | ---: | ---: |
| Original answers | 18 | 96 |
| Add Ephesus and the Quicumque | 45 | 24 |
| Add Constantinople II and Augustine | 144 | 2 |
| Add Gregory’s Letter 101 | 216 | 1 |

Even after two tests some profiles still come in pairs. Gregory’s
Letter 101 separates the last of them. To distinguish more profiles
earlier, try **Exchange**. Pairing 553 with the Quicumque and 431 with
Augustine raises the first test’s count from 45 to 75 and halves the
largest group from 24 to 12. **Six witnesses** keeps that first test,
then uses 451, Augustine and Gregory together, leaving 431 alone for
the last test. With all five questions visible the successive counts
are **18, 75, 162 and 216**.

Hiding a question under **Observe** can merge groups. Even the finest
distinction recovers only the profile. The empty set and the single
grant `god(word)` supply none of these proofs, so no intersection can
distinguish them here. The marks represent formal possibilities without
assuming each had a historical advocate.

### Why adaptivity cannot improve those counts

Choosing the next test in light of earlier answers cannot beat
**Six witnesses**. The [finite check](../tests/test_atlas_recovery.py)
allows even subsets of the eleven premises that no pool supplies.
With the same five questions, the limits remain 75 records after
one test and 162 after two.

Each letter asks whether the original premise set contains a grant.
The first arrow explains the Ephesus warning. Wherever the Word’s
birth is granted directly, so is the title.

| Coordinates | Meaning in order | Constraint |
| --- | --- | --- |
| $D,I,T$ | Birth of the Word, birth of the child, Marian title | $D\Rightarrow T$ |
| $X,K,S$ | Child suffered, Word crucified, Word suffered | $X\Rightarrow I$ |
| $J,F,L$ | Joint origin, procession from the Father, procession from the Son | $L\Rightarrow F$ |

These nine answers fix the proof profile. In the generated lattice
either birth grant always comes with the Word’s divinity, and the
child’s birth comes with the child’s identity with the Word. Those
two further premises can still matter during a test. Keeping the
child’s birth while removing identity disables that route to the
Word’s birth.

<details>
<summary>How the check gets the limits of 75 and 162</summary>

**One test.** Read $\lor$ as “or.” The initial birth and title
answers $(D\lor I,T\lor D\lor I)$ divide six possible triples into
two singletons and four that affirm both claims. Among the four,
only one lacks the direct title. Keep the title and the other three
can differ only on birth. Drop it and the new birth answer and the
decision to keep divinity settle the title. Either way the four give
at most three records, hence five with the singletons.

The procession answers $(J\lor F,J\lor L)$ split six triples the
same way. Keeping joint origin ties three of the four together.
Dropping it leaves at most three combinations of $F,L$. For suffering
only an initial affirmation of $X\lor K\lor S$ can split, giving at
most three records. Multiplying the bounds within each starting answer
and summing over those answers gives at most $5\cdot5\cdot3=75$ records.

**Two tests.** Fix the birth and procession triples so only suffering
can change the course of questioning. Three birth triples lack $I$,
ruling out $X$ and leaving four possibilities for $K,S$. For the
other three, an initially open answer rules out all three suffering
grants, while an affirmation can split at most four ways in two tests.
With six procession triples the limit is $(3\cdot4+3\cdot5)\cdot6=162$.

</details>

## What if an editor’s choices must cohere?

Knowing whom the texts name in the Spirit’s procession leaves open
how to count. In **Obstruction**, turn off **Identity criterion**.
Two contributors and one principle fit both readings in the
[procession study](studies/13-procession.md). The Quicumque names
two contributors and Augustine counts one principle.

For a single stipulated respect, allow one or two of each. An editor
requiring equal counts can accommodate the creed by counting two
principles or Augustine by counting one contributor. Restore that
requirement and select any cell to see why it fails. The
[compatibility argument](research/theory.md#an-obstruction-that-every-pair-misses)
locates the conflict in the editor’s convention, leaving both readings intact.

[Independent checks](../tests/test_visualize.py) compare every family of
suppliers with what follows from its common premises and recalculate each
profile’s answers on every underlying premise set.
