# When does agreement survive intersecting grants first?

[Investigations](README.md) · [Sources for procession](../../sources/13-procession/README.md) · [Executable comparison](../../tests/test_inquiry_common_ground.py)

The Gospel of John names the Father in speaking of the Spirit’s procession.
Augustine, at the close of an argument in *De Trinitate*, counts one
principle. If the count itself names no one, on what grounds do we
say that the two passages agree about procession from the Father?

On the readings adopted here, each passage warrants that conclusion,
yet no proof of it can begin from premises common to both. John and
Augustine form one of **18 pairs** of witnesses whose agreement we
would understate if we began with what they grant in common. The
difficulty lies in recognizing such a pair. A witness who grants
outright what another must infer may also supply every premise of
the other’s inference. One proof on each side establishes agreement.
To show that the agreement is lost when we retain only shared premises,
we must account for every way of proving the claim.

In the [local Latin excerpts](../../sources/catalog.json#L207-L253),
[`John1526`, Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
supplies the relative clause *qui a Patre procedit*. The [mapping](../../sources/13-procession/case.json)
takes this clause as direct warrant for `proceeds(spirit,father)`,
leaving open whether the Father is the sole origin. The words preserved
for [`Augustine5`, De Trinitate V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
*relative ad Spiritum Sanctum unum principium*, speak of one principle
in relation to the Spirit. Taken alone, they give us `count(principles,one)`
without naming the persons counted together.

According to the catalog, Augustine’s preceding argument identifies
Father and Son together as the origin. On that reading the editor
admits joint origin as a second premise. From it the rule
[`jointfather`](../../casaubon/corpus.py) derives what John grants directly.
Even for a question that mentions only the Father, then, the answer
depends on how much of Augustine’s argument we admit. We rely here on
the local records, without independent consultation of the linked editions.

## How little evidence produces the difference?

A hypothetical dialogue lets us separate the two contributions of
Augustine’s argument. J takes John’s premises and A takes Augustine’s.
C speaks for their common ground and receives only what both grant
directly. In this instance C receives nothing. All three begin without
books, commitments or choices of reading. The lines marked + supply
the only premises available when each speaker answers the same question.

```text
use none
J + proceeds(spirit,father)
A + count(principles,one)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

J and A answer SUPPORTED, while C answers OPEN. If we withhold joint
origin and leave A with the
[count alone](observations.md#a-family-of-mappings-for-augustine),
A too answers OPEN. On that narrower reading the fragment warrants
neither an affirmation nor a denial of procession from the Father.
What if we keep joint origin and drop the count?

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

Across the collection, ten of the 26 losses of a shared conclusion
require only two premises, counting each premise once per side.
Eight require three and eight require four. If we keep each fragment’s
mapping intact, however, the minimum rises to three grants. Only John
paired with Augustine or with [`1439`, Florence](../../sources/09-florence/case.json)
attains that minimum. Could the two readers recover a common argument
simply by agreeing to draw another inference?

### What would John’s reader have to concede?

On the registered readings even an editor free to use every rule
has nowhere to begin. The two lists of premises have nothing in
common. Suppose instead that J concedes for argument’s sake that
Father and Son together are the origin of the Spirit. Though John’s
relative clause supplies no such premise, the concession gives the
readers a common starting point. They can still disagree over the
very next step.

Let J retain John’s direct statement and allow no inference, while
A takes joint origin alone and allows only `jointfather`. Each can
still affirm procession from the Father. Yet J might take the joint
attribution to concern Father and Son only as a pair and ask what
warrants naming either contributor separately. **The editor reads
“from” inclusively** at precisely this step. A accepts that reading
for the inference to the Father. J can withhold it without withdrawing
the affirmation learned from John. These permissions belong to the
constructed readers. The Latin excerpts give us no exchange of
concessions between their authors.

Only J’s acceptance of `jointfather` is needed. The other
[rule](../../casaubon/corpus.py) concluding procession from the Father,
`solefather`, requires an exclusive origin which neither grants and
no rule derives. Thus even agreement on every other rule would leave
the common question OPEN in this fragment. Accepting `jointfather`
leaves each reader’s conclusions about procession intact, but now both
can cite the same argument.

This example is minimal if we count each grant and permission once
per reader and require a repair by rules alone. A repair needs at
least one premise held by both, since every rule requires evidence.
That premise cannot be the answer itself, or the readers would already
share a proof. Each therefore needs at least one further input to
succeed privately. J’s direct affirmation and A’s permission bring
the total to four. Dropping J’s concession preserves both answers
while putting repair beyond the reach of any rule change. Reading
Augustine’s excerpt as a count alone goes further and costs A the
answer itself. To defend the premise one would need the identification
of the contributors in the preceding argument. To defend the inference
one would also need grounds for naming the Father separately.

The [least support argument](#why-do-all-the-denials-survive) explains
both this result and the [two routes to suffering](../studies/04-ephesus.md#can-two-readers-agree-on-every-premise-and-still-lack-a-common-proof).
Fix the common grants and allow any additional registered permissions.
For each proof on those grants, retain just the rules still missing
from the common stock. Discard proper supersets, since a smaller request
already suffices. Every successful extension contains a remaining
request, as we can take its proof and remove redundant requirements.
Conversely, once each reader accepts the rules still missing on their
side, both can replay the proof. In the suffering example either reader can
yield, one by accepting `cross`, the other by accepting `passion`.
Here there is just one request. The two private answers alone tell us
neither who must yield nor whether a rule could help at all.

Returning to the documents, we can now hold all the editor’s rules
fixed and ask how often the premises themselves prevent agreement.

## Which pairs lose a sign?

The [pooling study](hidden-bridges.md) found that every affirmation or
denial obtainable by combining whole documents already followed from
one of them alone. The [passion example](../laws/KnowledgeOrder.md)
turns the question around. Where two witnesses can establish the
same claim independently, how much of their agreement survives if
we restrict both to the premises they share?

For each of the 231 unordered pairs of distinct fragments, G and H
stand for the signed claims the two witnesses grant directly, ignoring
citation labels. C now denotes closure, the grants together with
everything that follows under the 61 rules. The ordinary [comparison](../../casaubon/dialogue.py#L484-L489)
allows each witness the full use of its own premises and so gives
C(G) ∩ C(H). Restricting the witnesses to shared premises at the outset
gives C(G ∩ H). Any proof from G ∩ H goes through unchanged on either
side. Intersecting first can therefore cost us a conclusion, but it
can never add one.

Among the 22 fragments, **152 pairs have no signed conclusion in common,
61 share at least one and retain all they share, and 18 lose at least
one sign**. A pair can agree on several claims, so counting each signed
conclusion once per pair gives 244 matches. Of these, 218 survive.
All 26 losses are affirmations (+). Every one of the 85 shared denials
(!) survives. A denial counts as a signed claim in its own right and
leaves open whether the corresponding affirmation is also derivable.

The table groups the matches by the number of witnesses who grant
the conclusion directly. If both do, the conclusion survives because
it is itself a shared premise. John’s case belongs in the middle
row, where one witness grants what the other must infer.

| Direct sides | Kept + | Kept ! | Lost + | Lost ! |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 123 | 24 | 0 | 0 |
| 1 | 2 | 0 | 24 | 0 |
| 0 | 8 | 61 | 2 | 0 |

The middle row comes close to identifying the losses. Two affirmations
there survive, while two in the last row disappear although both
witnesses infer them. All four exceptions concern the Word’s human
suffering.

The losses fall under five claims. Within each group every key on the
left pairs with every key on the right. A pair recurs whenever it
loses more than one claim.

* **Procession from the Father** pairs `381`, `John1526`, `Quicumque`
  with `1439`, `Augustine5`. The two pairs involving `Quicumque`
  also lose **procession from the Son**.
* **Human birth of the Word** pairs `431`, `451` with `1994`, `553`.
  Those four pairs also lose **Theotokos**, as do the same two
  witnesses on the left when paired with `681`, `Gregory101`.
* **Human suffering of the Word** pairs `431` with `Cyril12`,
  `Gregory101`, `Leo28`, `553`, and pairs `Gregory101` with `Leo28`, `553`.

## Can the last step predict survival?

The [proof comparison](../compare/README.md#find-direct-grants-that-another-fragment-derives)
displays one proof per witness for each match in the middle row,
a direct grant on one side and an inference on the other. Whenever
a direct grant is available it takes precedence, even if an inference
would do as well. Counting every such contrast as a loss gives us
exactly the right total. The two counts are **26 each, with only 24
in common**.

In the two cases of survival in the middle row, the displayed proofs
look much like those of John and Augustine.
[`Cyril12`, Anathema 12](../../sources/04-ephesus/README.md#god-suffered)
grants that the Word suffered in his humanity, whereas `Leo28` and `553`
each infer his suffering from his crucifixion in the flesh. What the
display leaves out on Cyril’s side is that the anathema also grants
the crucifixion. When we restrict Cyril to what he shares with either
witness, he loses the direct warrant for suffering but retains the
very premise from which the other witness infers it by `cross`.

The two losses the comparison misses come into view when we put
Cyril’s second letter, `431`, in place of `Cyril12`. Now both sides
infer suffering. While `Leo28` and `553` still proceed from crucifixion,
the letter identifies the child who suffered with the Word and so
attributes human suffering to the Word by `passion`. Neither inference
goes through on the shared premises.

Among all the losses, only **three** admit distinct final rules on the
two sides, even when we consider every proof. Here a direct grant
does not count as a rule. The third case pairs `431` with `Cyril12`.
The anathema still permits the inference by `cross` that preserved
its agreement with Leo, but Cyril’s letter lacks the premise of
crucifixion.

Even where both witnesses can finish with the same rule, the argument
may fail further back. In the four pairs that lose the Word’s human
birth, both sides can also derive the Marian title by `title`. They
share one premise of that rule, `god(word)`. The other is the very
claim about birth that the pair loses.
[`431`](../../sources/04-ephesus/case.json) and
[`451`](../../sources/05-chalcedon/case.json) infer the Word’s human
birth from the birth and identity of the child, whereas `1994` and
[`553`](../../sources/06-one-nature/case.json) grant it directly.
Since neither route to the birth survives, the title goes with it.
These four losses of the title are the only losses in which both
sides can finish with the same rule.

For agreement to survive, the witnesses need only have one proof
available to both. Every proof from the intersection meets that
condition. Conversely, if both witnesses grant all the starting
premises of a proof, it goes through on the intersection however
different the displayed proofs may be. We can therefore establish
survival from a single displayed proof by finding all its starting
premises among the other witness’s grants. If even one is missing,
we have ruled out only that proof.

## Why do all the denials survive?

Of the 85 agreements on a denial, 61 require an inference on both
sides. Why does none of these go the way of the two inferences to
human suffering? For an affirmative question, Agda’s
[`VerdictMeet.shared-opposite`](../../agda/KnowledgeOrder.agda#L1016-L1021)
identifies a denial in the meet of the verdicts with a pair of proofs
of that denial, one in each context. Those proofs may use different
premises. The [general bound and passion example](../../agda/KnowledgeOrder.agda#L1023-L1075)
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

Uniqueness explains survival. The size of the support tells us
exactly how to break the original agreement. For a singleton we can
withdraw the supporting grant from either witness, and these are the
only two single withdrawals that erase the match. Every other withdrawal
leaves both witnesses with a sufficient premise. How many agreements
can depend on the same premise?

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
Father alone. Asked whether the Father is the sole origin, the three
positions answer OPEN, OPPOSED and OPEN respectively. Augustine’s
selected words leave the question unsettled. The agreement disappears
before comparison, when the editor withholds a premise from one side.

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

In the [triangle of agreements](agreement-topology.md), Gregory and
Constantinople II turn to Mary’s title because they cannot prove the
Word’s human suffering from premises they share. Suppose we insist on
human suffering throughout. Could every pair find common grounds for
that affirmation while the whole company fails to do so?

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
supplies the child’s identity and
suffering together. It shares no proof of the event with any other
fragment. Among the others only two routes remain.

The [independent check](../../tests/test_inquiry_common_ground.py)
builds a graph for each sign. Its vertices are the individual
fragments that prove it, with an edge wherever the intersection of
two fragments’ direct grants proves it too. A maximal clique is a
group of mutually connected vertices to which no further vertex
can be added, including an isolated vertex on its own. Sixty signs
have one maximal clique each, four have two and human suffering has
three. Every maximal clique passes the joint test by forward inference.
Since every clique in a finite graph extends to a maximal one, and
removing readers can only enlarge the common ground, **pairwise proofs
suffice for every nonempty selection of individual suppliers**.

### What changes when each reader brings two letters?

The distinction between capacity and event matters here. In the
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

Withholding just Gregory’s attribution of the event breaks the
agreement between CG and GL. Counting suffering as a separate direct
grant in Leo instead gives all three pools a common proof, even though
Leo’s own answer stays the same. On the registered readings **three
is sharp** for readers allowed to pool whole documents. Singletons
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

The question requires us to keep the **original names**. For a fixed
sign, a nonempty group succeeds if the intersection of its members’
direct grants proves the sign. Preservation means that every group
keeps its answer, including every failure. A partition replaces each record by
the union of the grants in its block. Thus a question about Augustine
and the creed now compares the entire John–Augustine block with the
creed. Asking instead whether *someone* in that block already shared
a proof with the creed would conceal the change. Pooling the entire
collection would conceal it too, since the total stock stays fixed.

For `proceeds(spirit,father)` the maximal successful groups on the
registered reading are {381, John1526, Quicumque} by direct grant and
{1439, Augustine5} by joint origin. Their nonempty subsets give us
seven groups and three more. If the John–Augustine record counts as
one witness, we obtain **nine successful groups** on the quotient.
The two maximal groups still have three and two members, but the
merged witness now belongs to both. Each of the nine comparisons
was already possible with a suitable choice of passage. John can
stand for the merged record in every proof by direct grant and
Augustine in every proof by joint origin.

What happens if we cite Augustine where John stood for the record?
Pulling the comparisons back to the original names puts both names
in each maximal group. The groups of four and three now overlap in
two names, so we count $15+7-3=19$ distinct successes. Among the gains
is the pair `Augustine5` and `Quicumque`. Their common proof now begins
with the premise supplied by John.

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
shows why the choice of observation matters even with the registered
premises. Joining the Second Letter (`431`) to Anathema XII (`Cyril12`)
leaves the number of independent loops for suffering with the title
at one. For suffering alone we find precisely the difficulty we met
in John and Augustine. Each of the nine successful groups on the
quotient has representatives, yet the ten original successes grow
to 19 when we restore the names. Gregory can now share the direct
attribution of suffering with the letter under its old name, because
XII supplies it. For the title the transfer runs the other way.
XII gains the letter’s proof through the child’s identity and can
now share it with [`451`, the final confession at Chalcedon](../../sources/05-chalcedon/case.json#L10-L24).
The successful groups for the title grow
from 18 to 22, while all 31 groups for a human mind remain unchanged.
The merger changes which arguments a reader can cite under Cyril’s
name without changing the reading of either passage.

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
the family bound and the partition argument. The partition test compares
expanded groups with forward closure on every nonempty subset of the
individual suppliers before and after each merger. It also projects
each old success to the blocks it meets. Those images are exactly
the groups admitting representatives, since we can drop all but one
name per block without losing the common proof.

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
