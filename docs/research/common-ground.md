# When does agreement survive intersecting grants first?

[Investigations](README.md) · [Sources for procession](../../sources/13-procession/README.md) · [Executable comparison](../../tests/test_inquiry_common_ground.py)

The Gospel of John says that the Holy Spirit proceeds from the
Father. At the close of an argument in *De Trinitate*, Augustine
speaks of one principle, or source, of the Spirit. Can we cite both
passages for procession from the Father? To see whom Augustine
means by one principle, we have to look back in his argument.

In the [local Latin excerpts](../../sources/catalog.json#L207-L253),
the relative clause *qui a Patre procedit* in
[`John1526`, Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
names the Father. The [mapping](../../sources/13-procession/case.json)
records this as `proceeds(spirit,father)`, leaving open whether the
Father is the sole origin. A **grant** is a premise the editor takes
directly from a passage. In John’s case the claim we want to establish
is itself a grant.

The words preserved for
[`Augustine5`, De Trinitate V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
*relative ad Spiritum Sanctum unum principium*, give us the count alone,
`count(principles,one)`. Nothing in those words identifies the Father.
According to the catalog, Augustine’s preceding argument identifies
Father and Son together as the origin.
The editor takes that identification as a second grant. We rely here
on the local records, without independent consultation of the linked
editions.

Does naming Father and Son together warrant naming the Father separately?
The editor allows this step by the rule
[`jointfather`](../../casaubon/corpus.py). On that reading **both
passages support procession from the Father, yet they share no premise
from which to prove it**. John supplies the conclusion directly and
Augustine supplies the starting point for the inference.

Each **witness** here is a passage or group of passages as the
editor reads it. John and Augustine form one of **18 pairs** whose
agreement we would understate by keeping only their shared premises.
To recognize such a pair we have to look beyond the proofs Casaubon
displays. Either witness might have another argument available to
both.

## How little evidence produces the difference?

We can see which part of Augustine’s argument matters by giving two
hypothetical readers, J and A, the grants for John and Augustine
respectively. A third voice, C, receives only the grants common to
both lists. Here the lists have no entry in common, so C receives
nothing. All three begin without books, commitments or choices of
reading. Each + adds a premise for the named reader, and each ? asks
whether the Spirit proceeds from the Father. In the joint premise
`word` names the Son, also called the Word of God.

```text
use none
J + proceeds(spirit,father)
A + count(principles,one)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

J and A both answer SUPPORTED because each can establish the claim
and neither can establish its denial. C answers OPEN, meaning that
neither conclusion follows from the available premises and rules.
If we leave A with the
[count alone](observations.md#a-family-of-mappings-for-augustine),
A too answers OPEN. To see whether the numeral contributes anything
to A’s original proof, we can make the opposite cut.

```text
use none
J + proceeds(spirit,father)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

The count proves dispensable. Of the eight subsets of the original
commitments, only the two shown here give SUPPORTED for both J and A
while C answers OPEN. The shorter dialogue reaches the lower bound.
Since every rule requires a premise, J and A each need at least one
grant to answer affirmatively.

Could the readers recover a common argument simply by agreeing
to draw another inference?

### What would John’s reader have to concede?

With no shared premise, even a reader free to use every rule has
nowhere to begin. Suppose J concedes for the sake of argument that
Father and Son together are the origin of the Spirit. John’s relative
clause supplies no such premise. We can now separate the question of
what the readers grant from that of what they let each other infer.

J keeps John’s direct affirmation but allows no inference. J might
take the joint statement to describe the pair as a whole and require
separate evidence before naming either member. John provides that
evidence for the Father. A has only the joint statement and accepts
just `jointfather`, following **the editor’s inclusive reading of “from”**.
The Spirit can proceed from the Father without proceeding from the
Father alone. Both readers can thus affirm procession from the Father,
but on their shared premises and rules the answer is still OPEN.
The Latin excerpts record no such exchange between their authors.

If J accepts `jointfather`, both can use A’s proof without changing
either reader’s conclusions about procession. Even accepting every
other rule would leave the common answer OPEN. The only other
[rule](../../casaubon/corpus.py) concluding procession from the Father,
`solefather`, requires the Father to be the sole origin, a premise
neither reader grants and no rule derives.

Four inputs are the minimum if both readers must already have the
answer and be able to gain a common proof by accepting rules alone.
Count each grant and each permission once per reader. Every rule needs
evidence, so the readers need at least one premise in common. That
accounts for two inputs. The shared premise cannot be the answer
itself, or they would already share a proof. Each therefore needs
at least one more input to reach the conclusion independently.
J’s direct affirmation and A’s permission bring the total to four.

Withdrawing J’s concession puts a common proof beyond the reach
of any change in rules. Restricting Augustine to the count costs
A the answer itself. The preceding argument must identify the
contributors before it matters whether we may name one separately.

The [least support argument](#why-do-all-the-denials-survive)
gives a way to ask who would have to yield. Hold the common grants
fixed and consider every proof available under the full set of rules.
For each proof, list the rules that one or both readers still need
to accept. If one list contains everything on a shorter list, we
can set the longer one aside. Any successful extension of the common
rules must contain a surviving list, since the proof it makes possible
either supplied such a list or required even more. Conversely, once
each reader accepts the rules on a surviving list that they still
lack, both can use the proof.

Here only J can supply the missing permission. In the
[two routes to suffering](../studies/04-ephesus.md#can-two-readers-agree-on-every-premise-and-still-lack-a-common-proof),
either reader can yield. One can accept that crucifixion implies
suffering (`cross`). The other can accept that if the child who
suffered was the Word, we may attribute the child’s suffering to the
Word (`passion`). Knowing that the readers agree on the conclusion
tells us neither who must yield nor whether a rule could help at all.

For the rest of the comparison every witness may use all the
editor’s rules. Any remaining difference must come from the premises.

## Which pairs lose a sign?

The [pooling study](hidden-bridges.md) found that every affirmation or
denial obtainable by combining whole documents already followed from
one of them alone. The [passion example](../laws/KnowledgeOrder.md)
asks how much two witnesses can establish if each gives up every
premise the other lacks. Pooling would let Augustine’s reader borrow
John’s affirmation. Keeping only shared grants costs even John’s
reader that affirmation.

The 22 fragments give us 231 pairs, counting each pair of distinct
witnesses once. Let G and H be their lists of direct grants, ignoring
citation labels. A claim carries a sign indicating affirmation (+)
or denial (!). The **closure**
C(G) consists of G together with everything that follows from it under
the 61 rules. We can now write the two orders of comparison side by
side. The symbol ∩ keeps what occurs in both sets.

* C(G) ∩ C(H) gives the ordinary [comparison](../../casaubon/dialogue.py#L484-L489).
  Let each witness draw conclusions first, then keep the ones they share.
* C(G ∩ H) keeps only the shared premises first, then draws conclusions
  from them.

Any proof from G ∩ H works unchanged on either side. Intersecting
first can therefore cost us a conclusion, but it can never add one.

Why might we lose a conclusion? If both witnesses grant it directly,
it survives as its own proof. If only one does, as with John and
Augustine, we might expect it to disappear. The table puts that guess
to the test. Each match counts one signed conclusion for one pair.
A denial is a claim in its own right, compatible in this calculus
with a proof of the corresponding affirmation.

| Direct sides | Kept + | Kept ! | Lost + | Lost ! |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 123 | 24 | 0 | 0 |
| 1 | 2 | 0 | 24 | 0 |
| 0 | 8 | 61 | 2 | 0 |

The middle row seems to give us a shortcut. There are 26 matches
with a direct grant on just one side, exactly as many as there are
losses in the whole table. Yet **only 24 belong to both counts**.
Two affirmations survive in the middle row and two disappear in the
last, where both witnesses infer them. All four exceptions concern
the claim that the Word of God suffered in his humanity. We can see
why by turning from one passage of Cyril to another.

## Can the last step predict survival?

In [`Cyril12`, Anathema 12](../../sources/04-ephesus/README.md#god-suffered),
the twelfth of his formal condemnations, Cyril of Alexandria asks
his readers to affirm that the Word suffered in the flesh and was
crucified in the flesh. The editor reads both clauses as referring
to Christ in his humanity. For Leo’s Letter 28 (`Leo28`) the editor
records only crucifixion in the flesh and lets suffering follow by
`cross`.

Cyril and Leo thus **share a conclusion** about suffering. Of
Cyril’s two clauses, only the second gives them a **common direct
premise**, the crucifixion. For crucifixion their displayed proofs
are identical once we set aside the citations. Each simply points
to the passage.

For suffering the [proof comparison](../compare/README.md#find-direct-grants-that-another-fragment-derives)
shows **different proofs**. Casaubon displays one proof per witness
and gives a direct grant precedence over any inference. It stops at
Cyril’s first clause, while Leo’s proof goes back to crucifixion.
On the display the pair looks just like John and Augustine.

Reading on to Cyril’s second clause changes the comparison. It
supplies the very premise Leo needs, so both readers can infer
suffering by `cross`. **One argument available to both is enough**,
even when only one reader needs to use it. The same reasoning works
when the Second Council of Constantinople (`553`) takes Leo’s place.
These are the two matches the middle row keeps.

The two losses in the last row appear when we replace the anathema
with Cyril’s Second Letter (`431`). The letter identifies the child
who suffered with the Word, allowing us to attribute the child’s
suffering to the Word by `passion`. Leo and the council still rely
on crucifixion. Neither supplies all the premises of the letter’s
argument, and the letter lacks crucifixion. A search for a direct
grant on just one side misses both losses because everyone here
infers the event.

Even allowing every alternative proof, only **three** losses admit
different final rules on the two sides. A direct grant counts as
no rule. The third pairs `431` with `Cyril12`. Behind the anathema’s
direct affirmation lies the same inference by `cross` that saved
its agreement with Leo. The letter cannot use it.

Conversely, a shared last step can conceal a difference further
back. Consider Mary’s title *Theotokos*, Mother of God. The rule
`title` requires that the Word is divine and that Mary bore him in
his humanity. [`431`](../../sources/04-ephesus/case.json) and
[`451`](../../sources/05-chalcedon/case.json) infer the Word’s human
birth from the birth and identity of the child, whereas `1994` and
[`553`](../../sources/06-one-nature/case.json) grant it directly.
Pair either of the first two witnesses with either of the last two.
They share `god(word)` but lose the birth, so neither can complete
`title` from common grants. Only the latter witness grants the title
itself. These four losses of the title are the only losses in which
both sides can finish with the same rule.

The test works in both directions. Any argument the witnesses can
both make starts from premises in their intersection, where the same
rules still apply. Conversely, any proof from the intersection works
for each witness. A missing premise rules out just the proof we
traced. To establish a loss we must rule out every route, including
those hidden by a direct affirmation like Cyril’s.

Of the 231 pairs, 152 have no signed conclusion in common. Of those
that do, 61 retain everything they share and 18 lose at least one
sign. Since a pair may agree on several claims, that gives us 244
matches, of which 218 survive. All 26 losses are affirmations (+).
Every one of the 85 shared denials (!) survives.

The losses cluster around five claims for which different premises
can do the same work. Within each group every document key on the left
pairs with every key on the right. A pair recurs whenever it loses
more than one claim.

* **Procession from the Father** pairs `381`, `John1526`, `Quicumque`
  with `1439`, `Augustine5`. The two pairs involving `Quicumque`
  also lose **procession from the Son**.
* **Human birth of the Word** pairs `431`, `451` with `1994`, `553`.
  Those four pairs also lose **Theotokos**, as do the same two
  witnesses on the left when paired with `681`, `Gregory101`.
* **Human suffering of the Word** pairs `431` with `Cyril12`,
  `Gregory101`, `Leo28`, `553`, and pairs `Gregory101` with `Leo28`, `553`.

How much evidence do these losses require? Counting a premise once
per side, ten of the 26 losses need only two premises, as in the
shorter dialogue. Eight require three and eight require four. If we
keep each fragment’s mapping intact, the minimum rises to three
grants. Only John paired with Augustine or with
[`1439`, Florence](../../sources/09-florence/case.json) attains it.

## Why do all the denials survive?

The last row poses a further puzzle. Why do all 61 denials that
both sides infer survive when two affirmations in the same row
disappear? For an affirmative question, keeping the signs present
in both answers gives what mathematicians call the *meet* of the
verdicts. The proof checker Agda verifies in
[`VerdictMeet.shared-opposite`](../../agda/KnowledgeOrder.agda#L1016-L1021)
that a denial occurs in this meet exactly when each side can prove
the denial. Each proof can draw on its own premises.

The [general bound and passion example](../../agda/KnowledgeOrder.agda#L1023-L1075)
show why the distinction matters. A common context can yield at most
what both sides establish independently. To recover a denial in the
other direction we need to know what every proof of it requires.

The [test for shared grants](theory.md#when-can-a-single-grant-predict-every-pooled-and-shared-answer)
asks whether the grants common to all suppliers of a sign suffice to
prove it. Here an editor may separate even the count and the joint
origin that Augustine and Florence always supply together. In Agda’s
[vocabulary of grants](../../agda/Councils.agda#L79-L86), our stock Ω
therefore consists of the 46 distinct direct signs as local premises.
Using whole books as grants would keep their clauses together. We
allow every subset of Ω and make no assumption about pooling.

A sign is reachable if some selection of grants proves it.
For a reachable sign, **all pairs of grant sets preserve agreement
on intersection if and only if the sign has a unique minimal support**.
A support is a set of grants sufficient to prove the sign. It is
minimal if no proper subset suffices. Since Ω is finite, every
sufficient set contains a minimal support. Among its sufficient
subsets, one of smallest size will do. A unique minimal support
must therefore be a *least support*, contained in every sufficient set.
This is the hypothesis of
[`EvidenceLattice.least-implies-exact`](../../agda/EvidenceLattice.agda#L51-L53).
Whenever both witnesses prove the sign, they share every premise
of the least support. Its proof therefore goes through in their
intersection even if it needs several grants.

Conversely, [`EvidenceLattice.exact-implies-least`](../../agda/EvidenceLattice.agda#L46-L49)
starts with a minimal support M within Ω and assumes recovery for
every pair. For any other sufficient set, its intersection with M
must still prove the sign. By minimality that intersection contains
all of M, so M is least and no other minimal support can differ from
it. The theorem takes M as given. Here reachability and finiteness
supply it. For an unreachable sign recovery would hold vacuously
without any support at all.

Which signs meet the criterion depends on the rules and the grants.
In the [computed census](../../tests/test_inquiry_common_ground.py#L132-L145)
of 65 reachable signs, precisely the five affirmations that
account for the 26 losses have more than one minimal support. For
each of the 30 denials the unique minimal support consists of a single grant.
Thirteen denials are themselves direct grants, sixteen follow from
exact counts and one follows from joint origin. Consequently, however
many grants an editor withdraws, a denial that both witnesses can
still derive will follow from what they still grant in common.

There are exactly two ways to erase any such match with a single
withdrawal. We can withdraw the supporting grant from either witness.
Every other withdrawal leaves both witnesses with a sufficient premise.
How many agreements can depend on the same premise?

## What disappears when Augustine supplies only the count?

In the [local record for Florence](../../sources/catalog.json#L255-L269)
(`1439`, [*Laetentur caeli*, §1300, concluding clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm)),
*ex utroque* and *ab uno principio* occur in the same clause.
The catalog glosses them as “from both” and “from one principle”.
Its reading takes “both” to refer to the Father and Son identified
in the preceding clause. With that identification and the wider
reading of Augustine V.14.15, the two fragments agree on three
denials. They exclude two principles, three principles and the
Father as sole origin. Their shared premises sustain all three.

Restricting Augustine to *unum principium* separates the numerical
questions from the question of identity. The exact count still
excludes two and three principles for Augustine, for Florence and
on their common ground. But only Florence now supplies
the joint origin from which the rule `jointnotsole` excludes the
Father alone. Asked whether the Father is the sole origin, Augustine,
Florence and their common ground answer OPEN, OPPOSED and OPEN
respectively. Only Florence can establish the denial, and it has no
proof of the affirmation. Augustine’s selected words leave the question
unsettled. The agreement disappears before comparison, when the editor
withholds a premise from one side.

The reverse experiment keeps joint origin and withholds the count
from Augustine. The two witnesses still exclude the Father alone,
but now Augustine and the common ground leave both numerical questions
OPEN. This trial isolates the work of the numeral in the argument.
In the registered fragments the two premises always occur together,
so either one [predicts](theory.md#when-can-a-single-grant-predict-every-pooled-and-shared-answer)
agreement against two principles. Only the count suffices to prove
that denial, and withdrawing it erases two matches at once.

Although a single withdrawal can erase several matches, each of
the 85 original denial matches disappears in exactly two of the
114 trials. Removing each document grant in turn and comparing all
231 pairs therefore leaves
85 × 114 − 2 × 85 = 9,520 denial matches. Across these trials neither
order loses a denial that the other retains, although intersecting
first reduces the total number of signed matches from 27,300 to 24,400.

The restriction to registered grants matters. Suppose one speaker
grants exactly one principle and another grants exactly two. The
second premise lies outside the 46 direct signs. Under the same
rules both speakers now oppose **three** principles, each by a
different count. Their direct grants have empty intersection, so the
common answer is OPEN. Here the denial disappears only when we
intersect first. Nothing in the meaning of denial protects it from
the difficulty we first encountered in John and Augustine.

## When do pairwise proofs suffice?

The [triangle of agreements](agreement-topology.md) lets the question
change from pair to pair. If Gregory of Nazianzus’s Letter 101 affirms
that Christ actually suffered, Gregory and Cyril can cite the event
directly. Cyril and Constantinople II can infer it from crucifixion
if both accept `cross`. Dropping Cyril’s first clause would cost him
his common proof with Gregory even though all three would still
affirm suffering. Gregory and the council already lack a common
proof of suffering. What they grant together is Mary’s title.

Here we keep **one claim fixed**. If every pair can prove that claim
from shared premises, could the whole group still lack a common
argument?

For **any nonempty family of readers drawing grants from Ω**, a fixed
sign follows from the intersection of their grants exactly when they
share a minimal support for it. Indeed, a successful intersection contains
a minimal support by finiteness of Ω. Conversely, a support present
in every reader’s grants lies in the intersection, where its proof
still works under the same rules. This extends the reasoning of
[`EvidenceLattice.common-support`](../../agda/EvidenceLattice.agda#L20-L28)
from two contexts to a family. Unlike the least support test, it
allows different families to succeed for different reasons.

This gives a bound on how many readers we need to expose a failure.
If the sign has *m* minimal supports and none is common, each support
has a reader who lacks at least one of its grants. Taking one such
reader per support gives a group of **at most m readers** who already
rule out every proof. For a reachable
sign this gives a nonempty witness to failure, even if one reader
rules out several alternatives. Thus among readers who individually
prove the sign, a failure invisible in pairs requires at least three
minimal supports.

With the 46 direct signs and 61 rules fixed, the computation finds
60 reachable signs with one minimal support, three with two and two
with three. Only the Marian title and human suffering can therefore
pose the difficulty. For the title, the two fragments that grant
both the Word’s human birth and his divinity (`1994` and `553`) also
grant the title itself. Any group sharing those two direct grants
can therefore dispense with the inference. That leaves just the
direct title and the proof through the child’s birth to consider.
For suffering, the three routes remain distinct, but only `431`
supplies both the child’s identity and the child’s suffering. It
shares no proof of the event with any other fragment. Among the others only two routes remain.

The [independent check](../../tests/test_inquiry_common_ground.py)
joins two fragments proving a given sign whenever their shared grants
prove it too. A group in which every pair is joined is called a clique.
A **maximal clique** admits no further member, so an isolated fragment
also counts. Sixty signs have one maximal clique each, four have two
and human suffering has three. Forward inference succeeds on the
grants common to each maximal clique. Every clique in a finite collection
lies in a maximal one, and removing readers can only enlarge the set
of shared grants. Thus **pairwise proofs suffice for
every nonempty selection of individual suppliers**. The restriction
to individual fragments matters because a reader with two letters
can bring two different arguments to the comparison.

### What changes when each reader brings two letters?

Take the letters of Cyril, Gregory and Leo. Whether they supply
three distinct arguments depends first on what Gregory says happened. In the
[catalog’s `gregory-passion`](../../sources/catalog.json#L176-L190),
[Letter 101, contrast of flesh and divinity](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
παθητὸν σαρκί describes the capacity to suffer in the flesh.
The [mapping for `Gregory101`](../../sources/12-gregory/case.json)
goes further in taking the letter to attribute actual suffering
directly to the Word. By contrast, the [mapping for `431`](../../sources/04-ephesus/case.json)
joins the union and suffering passages of
[Cyril’s Second Letter](https://www.papalencyclicals.net/councils/ecum03.htm).
The identification with the Word lets us transfer the child’s
suffering in §2 without changing the respect in which he suffered.

In [Leo’s Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
the [local Latin excerpt](../../sources/catalog.json#L142-L155)
has *Filius Dei crucifixus dicitur*. The
[reading for `Leo28`](../../sources/04-ephesus/README.md#god-suffered)
accepts the attribution to the Son and uses the following contrast
to identify the human respect of the crucifixion. It leaves suffering
to follow by `cross`. These are readings of the local records. The
linked editions have not been independently consulted.

Let C stand for Cyril, G for Gregory and L for Leo. Each
reader pools the direct grants of two whole fragments before comparison.
The overlap is deliberate. **CG and CL** share Cyril’s premises for
`passion`, **CG and GL** share Gregory’s direct attribution, and
**CL and GL** share Leo’s premise for `cross`. No pair has a second
route. Across all three pools the only common grant is
`!suffered(word,divine)`, present in both Cyril and Gregory and hence
in every pool. Denying suffering in the divinity neither affirms nor
denies suffering in the humanity. The latter question remains OPEN
on these shared grants.

Withholding just Gregory’s attribution of the event costs CG and GL
their common proof, although each still infers suffering. Recording
suffering directly in Leo instead gives all three pools a common
proof, even though Leo’s own answer stays the same. On the registered
readings **three is sharp** for readers allowed to pool whole documents. Singletons
and pairs miss this failure. Checking every subfamily of up to three
readers always suffices, since pooling stays within Ω and every
reachable sign has at most three minimal supports there.

## Which comparisons survive a change of witness?

The Latin [`Quicumque`, Spirit clause following *Filius a Patre solo*](https://sourcebooks.fordham.edu/source/quicumque.asp)
brings John and Augustine back into the same argument. In the
[local excerpt](../../sources/catalog.json#L221-L236), does *a Patre et Filio*
give us two relations separately or identify Father and Son together
as the origin? On the [registered reading](../../sources/13-procession/case.json)
the creed grants each relation directly. It shares John’s premise for
procession from the Father, while its agreement with Augustine on that
conclusion rests on different grounds. An editor who combines John and
Augustine in one record can now cite a common premise with the creed
under **either** name. Which comparison has the editor changed?

To find out we must keep the **original names**. For a fixed sign,
a group succeeds if its members’ shared grants prove the sign.
Preservation requires every nonempty group to keep its answer,
including every failure. A partition divides the records into groups
called blocks. Each name now receives all the grants of its block,
so citing Augustine brings John’s premise with it. Asking whether
*someone* in the block already shared a proof with the creed would
conceal that change. So would pooling the entire collection, whose
total stock stays fixed.

A successful group is maximal when adding any other witness would
cost it its common proof. For `proceeds(spirit,father)` the maximal
groups on the registered reading are {381, John1526, Quicumque} by direct grant and
{1439, Augustine5} by joint origin. Their nonempty subsets give us
seven groups and three more. After merging John and Augustine, we
can count each block once. In this new collection, called the quotient,
the maximal groups still have three and two members. But the merged
witness alone now counts in both lists, leaving **nine successful
groups**. Each comparison was already possible with a suitable
choice of passage. John can stand for the merged record in every
proof by direct grant and Augustine in every proof by joint origin.

What happens if we cite Augustine where John stood for the record?
Pulling the comparisons back to the original names puts both names
in each maximal group. The groups of four and three now overlap in
two names. We subtract the three groups counted twice (John alone,
Augustine alone and the two together) to get $15+7-3=19$ distinct
successes. Among the gains is the pair `Augustine5` and `Quicumque`.
Their common proof now begins with the premise supplied by John.

On the [collective reading](../../sources/13-procession/README.md#three-readings)
joint origin replaces both direct relations in the creed, retaining
the denial of creation. Neither reading supplies a count of principles.
The creed moves to Augustine’s group, where both can use `jointfather`.
The sizes of the two groups exchange places, and once again the number
of successes rises from **10 to 19**. This time `John1526` gains a
common proof with `Quicumque` through Augustine, whose own comparison
with the creed already succeeded. The figures alone cannot decide even
which passage supplied the missing premise. Authorship of the creed
remains open. We use the local mapping
without independent consultation of the linked edition.

### A test on maximal groups

The [family result](#when-do-pairwise-proofs-suffice) gives the test
for any finite partition with grants in Ω and rules held fixed. For
each minimal support its suppliers are the records that grant all its
premises directly. The inclusion-maximal nonempty supplier sets are exactly
the maximal successful groups, since success amounts to sharing some
support. The same argument applies to the pooled blocks. Expanding a
group of blocks means taking all the original names in those blocks.

**Every comparison survives exactly when each expanded maximal group
of blocks is contained in an old maximal group.** Indeed, every old
success persists because each name retains all its grants. If all
comparisons survive, the expansion itself must have succeeded before
pooling, since repeating a block in an intersection changes nothing.
Conversely, if a group succeeds after pooling, the set of blocks
it meets succeeds too. That set extends to a maximal one. Under the stated
condition the original names in the test therefore lie in one old
successful group and share its proof.

This argument also puts a necessary restriction on each block. If it
meets an old maximal group, adding the rest of the block to that group
preserves success after pooling. Preservation on the original names
and old maximality then force the whole block to lie inside the group.
Thus two names may be joined only if they belong to exactly the same
old maximal groups.

We can now separate two ways a merger changes an answer. **Preservation
is equivalent to matching those memberships within each block and
requiring every successful group of blocks to admit a common proof
with one representative from each block before pooling.** Necessity
of the second condition follows by taking any such selection from a
successful expansion. Conversely, the representatives lie together
in some old maximal group. Matching memberships put their entire
blocks there, which proves containment. In the procession example
the representatives exist on either reading, but John and Augustine
belong to different maximal groups. The danger lies in substituting
one passage for the other.

### When can an editor use the old groups alone?

Suppose **each minimal support for the sign contains a premise with
the same suppliers as the entire support**, counting direct grants
throughout. Any block supplying the support must get that premise
from a member who already supplies the whole support. Conversely,
if no premise has this property, for each premise we can choose a
supplier lacking part of the support. Together those suppliers furnish
the support although none has it alone. This is the
[supplier argument](theory.md#one-theorem-about-all-selections)
applied to the conjunction of a proof’s starting premises. Knowing
only that some member already proves the conclusion would allow that
member to use an entirely different argument.

Under this premise condition, every successful group of blocks has
representatives automatically. Each block contains a supplier of the
very support the blocks share. Equality of membership in old maximal
groups therefore defines the **coarsest partition** preserving every
comparison for the sign. For several signs observed separately, the
same reasoning requires matching memberships for each sign at once.

The [finite check](../../tests/test_document_partition.py) finds the
premise condition in all 72 minimal supports counted with their
conclusion labels across the 65 reachable signs. Its force is clearest
where two witnesses have different arguments. The
[`1994` declaration, Union and Marian titles](../../sources/04-ephesus/case.json#L37-L50)
and [`681`, Exposition following the five synods](../../sources/07-wills/case.json#L4-L15)
both grant the title directly. Only the former also supplies the Word’s
human birth and divinity together. Since everyone supplying that route
already grants the title and neither record supplies the route through
the child’s identity, their maximal memberships coincide. Joining
them preserves all 18 successful groups for the title, although only
ten remain distinct when we count the merged record once.

The same rules allow a different outcome on **hypothetical** records.
Records a and b both grant the title. In addition, a identifies
the child with the Word, while b grants the child’s human birth and
the Word’s divinity. Record c combines those three premises without
granting the title directly. The maximal groups are
{a, b} and {c}. Only c supplies the entire argument by `birth` and
`title`, yet each premise also occurs in a or b. Joining a and b
assembles the argument they can now share with c. Here the memberships
match, yet **no choice of representatives** recovers the comparison
between the two blocks. Record c shares only identity with a. With
b it shares the child’s birth and the Word’s divinity, but lacks
the shared premise that would let them attribute the birth to the
Word. Four successes become seven
as both pairs with c and the triple gain a common proof.

The [Cyril scale table](agreement-topology.md#what-counts-as-one-witness)
records one independent loop for suffering with the title both before
and after joining the Second Letter (`431`) to Anathema XII (`Cyril12`).
To see what that count misses, follow the two passages separately.
For suffering, each of the nine successful groups on the quotient
has representatives, yet the ten original successes grow to 19 when
we restore the names. Gregory’s reader can now cite the letter
alongside Gregory’s direct attribution because XII supplies it.

For the title the transfer runs the other way. XII gains the letter’s
proof through the child’s identity and can now share it with
[`451`, the final confession at Chalcedon](../../sources/05-chalcedon/case.json#L10-L24).
The successful groups for the title grow from 18 to 22, while all
31 groups for a human mind remain unchanged. Just as John’s words
could be cited under Augustine’s name, the combined record lets us
cite one passage of Cyril for an argument we owe to the other.

**Reproduction.** The test starts with every direct grant or rule
conclusion, since no other sign can enter closure. Working backwards
through the acyclic rules, it records each possible final step together
with each set of direct premises that can support it. Even where a
grant finishes a branch, the search follows every alternative rule
until it reaches grants or exhausts the branch. For every pair, the
conclusions with a route available to both witnesses coincide exactly
with those obtained independently by forward inference from shared grants.

The test also compares the minimal leaf sets with the
[fixed-point calculation](../../casaubon/theory.py), then checks both
orders after each single withdrawal against the pairs and denials
predicted by the supporting grant at each witness. The finite argument
above connects uniqueness to Agda’s general recovery theorems. Agda
also checks verdicts in the emitted contexts. The census and the
mapping of passages to grants remain outside those proofs, as do
the family bound and the partition argument.

The partition test compares expanded groups with forward closure on
every nonempty subset of the individual suppliers before and after
each merger. It also projects each old success to the blocks it meets.
Those images are exactly the groups admitting representatives, since
we can drop all but one name per block without losing the common proof.

The [permission test](../../tests/test_warrant_public_proof.py) uses
`rule_repairs(left, right, claim)` in [standpoints](../../casaubon/standpoints.py).
Each pair lists extra rules for the left and right readers respectively.
An empty family means no repair is possible. A pair of empty sets
means the proof is already shared. The test independently tries each
single acceptance by forward inference after every deletion of the
four inputs, including deletion of none. Rule restrictions apply only
in this experiment. The dialogues above use the full calculus.

From the repository root, the first command prints the one relation
John and Augustine share. The second checks both orders of comparison
offline.

```sh
python3.12 -B dialogue.py --common John1526 Augustine5
python3.12 -B -m unittest tests.test_inquiry_common_ground tests.test_document_partition tests.test_warrant_public_proof
```
