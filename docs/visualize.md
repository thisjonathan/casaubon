# An atlas of theological positions

[Open the prepared atlas](atlas.html) and choose **Record only crucifixion**
in **Passage**. Compare the highlighted **Short** column with **Both**.
For **Cyril alone**, suffering still follows. In the row **Only shared
premises**, the answer changes from **Follows** to **Open**.

## From the passage to a comparison

Why does only the last row change? Both columns start from the same
Greek in Cyril of Alexandria’s Twelfth Anathema. Cyril uses two
participles to say that the Word of God, the Son, suffered in the
flesh and was crucified in the flesh. In **Both** the editor records
each claim as a *premise* or *grant*. In **Short** the editor grants
only crucifixion and infers suffering from it.

For Gregory of Nazianzus (Letter 101), the editor records Christ’s
suffering directly and leaves crucifixion open.
**Pooled with Gregory** keeps what either witness supplies, so even
with Cyril’s short record we have both routes to suffering. **Only
shared premises** rules out crucifixion before we can draw the
inference. Without Cyril’s first clause the shared premises and
rules establish neither suffering nor its denial. That is what
**Open** means here.

The first clause can also conceal a disagreement between readers
of Cyril. Under **Who accepts the inference?** the two hypothetical
readers work from the same record. Choose **Record both clauses**
and both can cite suffering directly. Shorten the record again and
only Reader A can still affirm it. Reader B withholds the inference
without denying the event.

Who shares Cyril’s proof from crucifixion? Leave his record
short and choose **Follow this reading into the triangle**.
In **Topology** the Gregory–Cyril side is missing, but crucifixion
still connects Cyril to the Second Council of Constantinople (553).

Could we lose the link to Gregory even with Cyril’s first clause intact?
Gregory’s adjective describes Christ as *capable* of suffering.
The editor takes the wider argument of Letter 101 to affirm that
Christ *did* suffer. [The geometry of agreement](research/agreement-topology.md)
shows what happens if we withhold that attribution. The same side
disappears, but now we can no longer establish the event from
Gregory’s record alone. The diagram cannot tell us whether the
letter warrants the step from capacity to event.

## How to generate a fresh edition

The prepared atlas includes the whole comparison. On GitHub,
**Download raw file** saves the page for offline use in a browser.

<details>
<summary>Generate the atlas with a chosen opening view</summary>

Each HTML command sets a different opening view. Switching
views preserves a comparison where the questions coincide. The footer
identifies the edition by its data, opening view, and renderer. From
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

</details>

## What fills the triangle?

In **Topology**, select **Reset** to restore Cyril’s first clause.
Why does the [triangle of agreements](research/agreement-topology.md)
close but stay empty? The solid sides concern Christ’s suffering
(the Passion). The dashed side links Gregory and the council through
Mary’s title *Theotokos*, Mother of God. Each pair shares a proof,
but no one proof of either claim serves all three.

The [wording of Anathema 3](research/agreement-topology.md#what-did-the-council-itself-say)
gives us a choice. If we take the Word to be the one who willingly
endured the sufferings in the flesh, we can record suffering directly
at **553 · Anathema 3**. Select 553 to see the council’s second proof.
All three can now cite suffering directly, so the triangle fills.
For comparison, select **Reset** and withhold **Cyril12 · suffering**.
The Gregory–Cyril side disappears. Neither edit changes what any
witness can prove alone.

After **Reset**, **Shared verdicts** fills the same triangle without
adding anything to the council’s record. Each witness already
affirms suffering if we allow each its own argument. Return to **Common
proofs** and substitute Christ’s human mind for Mary’s title.
The same loop appears and survives even when all three questions
count.

Now add the title from **Anathema I** to Cyril’s XII. The three
witnesses can all cite the title, so including it among the questions
fills the triangle. If we ask only about suffering and Christ’s
human mind, the loop survives.

The title can also change the path back to Gregory. Select **Reset**,
return to **Suffering + Theotokos** and withhold **553 · title**.
The declaration of 1994 appears, connecting Gregory and the council
through two different proofs of the title. To follow this particular
triangle the atlas needs a separate check, since the count above
the picture measures independent loops across the whole collection
(the dimension of first cohomology over the field of two elements).
Across the collection the number of question pairs with a hole
grows from two to six, including pairs outside the picture. These
trials leave the source records unchanged.

When we attached the title from Anathema I to XII, we let two
passages count as one witness. How much depends on that choice?
In **Passage**, each row of **How large is a witness?** starts from
the registered collection, whatever your edits. The last three add
a [fourth witness](research/agreement-topology.md#a-fourth-witness).
John of Damascus supplies Mary’s title, suffering, and crucifixion
in *Exposition* IV.7, enough to fill the loop involving Mary’s title.
To fill the other loop we need Christ’s human mind from III.6 and
crucifixion from IV.7 in one witness. Citing the chapters separately
leaves that loop intact.

What matters here is which proofs a single witness can supply
together. In **Topology**, select **Reset** and open **Support families**.
Each letter gives a proof and the maximal family of witnesses
supplying it. A line joins two families when a witness belongs to
both. For larger groups read **Maximal faces shown**. Crossings
alone mean nothing. **Passion + title + mind** followed by
**Collapse free faces** reduces the five-family diagram to a circle.
Compare the [explicit list of collapses](research/agreement-topology.md#a-certificate-for-the-shape-of-the-loop).

The family alone cannot tell us which conclusion a premise supports.
**All labelled supports** restores entries with smaller or identical
families, pairing each conclusion with its premises. Leo’s assertion
of crucifixion supports two conclusions, crucifixion itself and the
Word’s suffering. Repeating the latter proof adds no third entry.

## How the same answers can conceal different premises

The **Agreement** view shows which witnesses share an argument.
The **Proof** view lets us follow one such argument back to its
premises. At [Ephesus](studies/04-ephesus.md) (431), for example,
the case for calling Mary *Theotokos*, Mother of God, turns on
whom she bore. Since
Mary bore the child and the child is the Word, we can infer that
she bore the Word in his humanity. The excerpt `cyril-birth`
warrants the denial that Mary gave divinity its beginning. The
positive argument draws on the wider mapping.

Suppose the editor also records the Word’s human birth directly.
Both readings establish the same 14 of the 65 signed conclusions
(affirmations or denials) reached anywhere in the collection.
To tell the readings apart we need a partner who can share the
extra premise without sharing the grounds for the inference.

**Shared with 1994** supplies just such a partner. The Catholic–Assyrian
declaration grants the Word’s birth directly but shares neither
premise of the inference. Only the hypothetical reading therefore
retains the Word’s birth and, with it, Mary’s title. Under **Shared
with 451** the extra premise drops out, but both readings can still
infer the Word’s birth from the child’s birth and identity.

Why does **Outside the document lattice** appear under **Shared
with 1994** when the alternative can still establish Mary’s title?
The warning concerns what the editor grants directly. Both witnesses
granting the Word’s birth directly, 553 and 1994, also grant the
title. However we pool records or keep only shared premises, we
can never keep the first grant without the second, as the alternative
does. Removing the extra grant with 451 clears the warning.

The [membership test](../casaubon/agreement.py) checks for such ties
without generating every combination of records (the lattice).
For each proposed premise, keep the grants common to all records
supplying it. If no record supplies the premise, or if the intersection
includes an unwanted grant, the proposal fails. Otherwise the union
of the intersections recovers it. The empty set requires that all
documents have no grant in common.

To check what follows from the premises that remain, select a node
for its claim, grounds, and Agda certificate. Only the unchanged
Ephesus panel uses the whole document as a book grant. Agda checks
the others under local assumptions so a discarded premise cannot
slip back in. Save `Inspection.agda` alongside `Base.agda` and
`Councils.agda`. Whether the passage warrants a premise remains a
separate judgment.

## Which witnesses share a proof?

**Proof** compares Ephesus with one partner at a time. In **Agreement**
we can see all the witnesses who affirm a claim and which of them
can prove it together. Choose suffering and look for Cyril’s Twelfth
Anathema under **Maximal families**.
Gregory’s line meets a filled triangle at Cyril. Leo and
Constantinople II complete the triangle. Ephesus stands alone.

The two clauses explain why Cyril belongs to both groups. Gregory
shares Cyril’s direct affirmation, while Leo and the council share
Cyril’s proof from crucifixion. Gregory and Leo share neither.
Each point represents a document establishing the selected conclusion,
and a group forms a face (simplex) exactly when the premises common
to the whole group still suffice.

To find such groups, start with a *minimal support*, enough premises
to establish the claim with none to spare. Every group that can
prove the claim together must share at least one such support.
Collect the witnesses for each support and discard duplicate groups
and those contained in larger ones. The remaining groups are the
facets.

Getting back to Gregory in **Topology** took a second question.
With the current mappings and one signed conclusion at a time,
none of the 65 diagrams has a hole. Only for suffering do distinct
facets overlap. In technical terms, all 65 complexes have zero first
cohomology over the field of two elements. The atlas computes the
first Betti number by subtracting the ranks of the edge and triangle
boundary maps from the edge count. A test contrasts an unfilled
three-edge cycle with a filled triangle.

For witnesses missing from the diagram, turn to **History**. It shows
direct, derived, opposed, and open answers for each fragment. Dated
councils and agreements appear in sequence, which alone cannot establish
influence. Other witnesses appear separately because keys such as
`John1526` identify passages rather than dates.

## What can another question distinguish?

**History** shows where two witnesses reach the same conclusion.
It leaves open whether they can defend it from shared premises.
The [common-ground study](research/common-ground.md) identifies
which pairs lose an affirmation when we keep only what both grant.
The losses concern five claims about the Word’s suffering and birth,
Mary’s title, and the Spirit’s procession from the Father and
from the Son.

Choose suffering in **Lattice**. Each witness contributes only
premises used in minimal proofs of suffering. By pooling sets
(union) and keeping shared premises (intersection) we can form
positions that no single witness need occupy. Lines connect smaller
sets to larger ones with no intermediate position.

Which of those differences could we detect from the answers alone?
**Quotient** lets us ask this across all five questions. Cyril’s
full **premise set** contains suffering and crucifixion. His **proof
profile** lists the minimal supports he can supply. Either premise
alone proves suffering. His **answer** records which of the five
claims follow. The short record loses one proof, yet both records
establish just one of the five claims, that the Word suffered.
[What a summary preserves](research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
explains why pooling cannot expose this particular difference
and comparing grounds can.

Combining records as in **Lattice** across the eleven premises used
in these proofs gives 336 premise sets. Sets with the same minimal
supports share a mark, leaving 216 proof profiles. At **Starting
point**, marks with the same answer fall into 18 groups. The largest
contains 96 profiles affirming all five claims.

The orange circle and blue square pick out two profiles in that
largest group. Look under **What would separate them?** The first
test pools Ephesus and the Quicumque, then keeps only the premises
each original set shares with that pool. The orange circle still
has a proof of suffering. For the blue square the question is open.
To try another pair, select a mark and choose the second profile
under **Compare with**.

Every set behind a mark gives the same result because a proof
survives exactly when the pool contains every premise it needs.
With all five questions visible, each row of **Original five witnesses**
retains the earlier answers.

| Observations retained | Distinct records | Largest group |
| --- | ---: | ---: |
| Original answers | 18 | 96 |
| Add Ephesus and the Quicumque | 45 | 24 |
| Add Constantinople II and Augustine | 144 | 2 |
| Add Gregory’s Letter 101 | 216 | 1 |

Gregory’s Letter 101 separates the last pairs. To distinguish
more profiles earlier, try **Exchange**. Pairing
553 with the Quicumque and 431 with Augustine raises the first
test’s count from 45 to 75 and halves the largest group from 24
to 12. **Six witnesses** keeps that first test, then uses 451,
Augustine, and Gregory together, leaving 431 alone for the last
test. With all five questions visible the successive counts are
**18, 75, 162, and 216**.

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

Two of the five questions concern the Spirit’s procession from
the Father and from the Son. Even knowing whom the texts name
leaves open how to count. In the
[procession study](studies/13-procession.md) the Quicumque names
two contributors and Augustine counts one principle. With **Identity
criterion** turned off in **Obstruction**, two contributors and one
principle fit both readings.

Suppose we allow one or two of each in a single stipulated respect
and the editor requires equal counts. To accommodate the creed the
editor can count two principles. To accommodate Augustine the editor
can count one contributor. The difficulty is that the editor must
now make the same choice for both texts. Restore **Identity criterion**
and select any cell to see which requirement fails. The
[compatibility argument](research/theory.md#an-obstruction-that-every-pair-misses)
locates the conflict in the editor’s convention, leaving both readings intact.

[Independent checks](../tests/test_visualize.py) compare every family of
suppliers with what follows from its common premises and recalculate each
profile’s answers on every underlying premise set.
