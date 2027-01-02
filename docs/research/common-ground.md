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
editor reads it. Among the 22 fragments we compare, John and Augustine
form one of **18 pairs** whose agreement we would understate by
keeping only their shared premises. Two different proofs can conceal
an argument available to both witnesses. Once we know how to find
such an argument, we can ask how far it extends. Can we cite a whole
group of passages together, or substitute one passage for another?

## How little evidence produces the difference?

Which part of Augustine’s argument lets us say with John that the
Spirit proceeds from the Father? We give two hypothetical readers,
J and A, the premises the editor takes from John 15:26 and Augustine’s
*De Trinitate* V.14.15 respectively. A third voice, C, receives only
the premises common to both lists. The lists have no entry in
common, so C receives nothing. All three begin without books,
commitments, or choices of reading.
Each + adds a premise for the named reader, and each ? asks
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

### What would John’s reader have to concede?

John’s reader J affirms that the Spirit proceeds from the Father.
Augustine’s reader A infers it from the joint origin of the Spirit
in Father and Son. The readers share no premise, so even with every
rule available they have nowhere to begin a common proof.

Suppose J concedes that joint origin for the sake of argument.
John’s relative clause supplies no such premise. We can now ask
separately what the readers grant and what they let each other infer.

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
We count each grant and each permission once per reader. Every rule needs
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
gives a way to ask who would have to yield. We hold the common grants
fixed and consider every proof available under the full set of rules.
For each proof, we list the rules that one or both readers still need
to accept. If one list contains everything on a shorter list, we
can set the longer one aside. Any successful extension of the common
rules must contain a surviving list, since the proof it makes possible
either supplied such a list or required even more. Conversely, once
each reader accepts the rules on a surviving list that they still
lack, both can use the proof.

Here only J can supply the missing permission. In the
[two routes to suffering](../studies/04-ephesus.md#can-two-readers-agree-on-every-premise-and-still-lack-a-common-proof),
two hypothetical readers grant just three premises. Mary’s child
suffered in his humanity, the child was the Word, and the Word was
crucified in his humanity. One reader permits only the inference
from the child’s identity and suffering to the Word’s suffering
(`passion`). The other permits only the inference from crucifixion
to suffering (`cross`). Both can therefore affirm that the Word
suffered in his humanity, but they share no rule. Either reader
can give them a common proof by accepting the other’s rule.
Agreement on the conclusion alone tells us neither who must yield
nor whether a rule could help at all.

For the rest of the comparison every witness may use all the
editor’s rules. Any remaining difference must come from the premises.

## Which pairs lose a sign?

Each conclusion carries a sign of affirmation or denial. What can
two witnesses still affirm or deny when each gives up every premise
the other lacks?

The [pooling study](hidden-bridges.md) found that every affirmation or
denial obtainable by combining whole documents already followed from
one of them alone. The [passion example](../laws/KnowledgeOrder.md)
asks what happens when we take the opposite course. John’s Gospel
affirms that the Spirit proceeds from the Father. Augustine’s reader
infers it from the joint origin of the Spirit in Father and Son.
Pooling would let Augustine’s reader borrow John’s affirmation.
Keeping only shared grants costs even John’s reader that affirmation,
since Augustine’s record lacks it and John’s lacks the joint origin.

Can we recognize a loss like this simply by looking for different
proofs? We can test that suggestion by comparing two passages of
Cyril of Alexandria in turn with the same witness, Leo I.

In [Anathema 12](../../sources/04-ephesus/README.md#god-suffered)
(`Cyril12`), Cyril asks his readers to affirm both
that the Word of God suffered in the flesh and that he was crucified
in the flesh. The editor reads “in the flesh” as “in his humanity”
in both clauses.

For [Leo’s Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
the [local Latin excerpt](../../sources/catalog.json#L142-L155)
has *Filius Dei crucifixus dicitur*. On the
[reading for `Leo28`](../../sources/04-ephesus/README.md#god-suffered),
the editor takes Leo to attribute crucifixion to the Son of God
and identifies the Son with the Word. The editor relies on the
following contrast with divinity to place the crucifixion in the
Son’s humanity.

On this reading crucifixion in the flesh is a **common direct
premise**. Apart from the citations, the displayed proofs are
identical. Each points straight to the passage. For suffering the
witnesses **share a conclusion**, yet the [comparison of direct and inferred claims](../compare/README.md#find-direct-grants-that-another-fragment-derives)
shows **different proofs**. Casaubon displays one proof per witness
and prefers a direct grant to an inference. It stops at Cyril’s
first clause. Leo’s record grants only crucifixion, so his reader
must infer suffering.

When we set aside Cyril’s first clause because Leo lacks a corresponding
grant, both witnesses still supply the premise of the second.
If the Word was crucified in his humanity, he suffered in his humanity.
That is the rule `cross`. **One argument available to both is enough**,
even when only one reader needs to use it.

What if we keep Leo and change the passage of Cyril? The
[mapping for `431`](../../sources/04-ephesus/case.json) joins two
passages of [Cyril’s Second Letter](https://www.papalencyclicals.net/councils/ecum03.htm).
The editor reads the account of the union as identifying Mary’s
child with the Word and takes §2 to attribute suffering to the
child in his humanity. The rule `passion` lets us attribute that
suffering to the Word without changing the respect in which he suffered.
Leo’s record lacks the premises about the child,
and the letter’s record lacks crucifixion. Neither grants the Word’s
suffering directly. That exhausts the ways to establish it under the
editor’s rules.

A search for a direct grant on just one side thus picks out the
pair with a common proof and misses the pair without one.
The same reversal occurs when the Second Council of Constantinople
(`553`) takes Leo’s place. On the registered reading the council too
supplies crucifixion and leaves suffering to follow by `cross`.
It shares the letter’s identification of the child with the Word,
but only the letter’s record attributes human suffering to the child.
Without that premise the identification alone cannot carry the argument.

The 22 fragments give us 231 pairs, counting each pair of distinct
witnesses once. Let G and H be their lists of direct grants, ignoring
citation labels. We write + for affirmation and ! for denial.
A denial is a claim in its own right, compatible in
this calculus with a proof of the corresponding affirmation.
The **closure** C(G) consists of G together with everything that
follows from it under the 61 rules. The symbol ∩ keeps what occurs
in both sets.

* C(G) ∩ C(H) gives the conclusions both witnesses reach independently.
* C(G ∩ H) keeps only the shared premises first, then draws conclusions
  from them.

Any proof from G ∩ H works unchanged on either side. Intersecting
first can therefore cost us a conclusion, but it can never add one.

Each match in the table counts one signed conclusion for one pair.
The first column counts how many witnesses grant that conclusion
directly. When both do, the conclusion survives as its own proof.

| Direct sides | Kept + | Kept ! | Lost + | Lost ! |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 123 | 24 | 0 | 0 |
| 1 | 2 | 0 | 24 | 0 |
| 0 | 8 | 61 | 2 | 0 |

Of the 26 matches with a direct grant on just one side, **only 24
belong to the 26 losses**. The two matches kept in the middle
row and the two lost in the last row all concern the human suffering
of the Word. In each case we pair Cyril with Leo or the council.
The anathema accounts for the two matches kept, the letter for
the two lost.

## Can the last step predict survival?

Can we tell from the last step of two proofs whether the premises
common to both witnesses will suffice? On the editor’s reading,
Cyril of Alexandria’s Second Letter (`431`) and Leo I’s Letter 28
(`Leo28`) both warrant saying that the Word of God suffered in his
humanity. Cyril’s reader attributes the suffering of Mary’s child
to the Word because the child was the Word (`passion`). Leo’s reader
infers suffering from crucifixion (`cross`). These are the only two
rules for this conclusion. Neither witness grants it directly.
Cyril’s letter lacks the premise about crucifixion, and Leo’s
record lacks the premises about the child. No common proof remains.
The same loss occurs when the Second Council of Constantinople
(`553`) takes Leo’s place. The council grants crucifixion and the
child’s identity but lacks the premise that the child suffered.

Across the 22 fragments, we count one loss each time a pair reaches
a conclusion that its shared premises cannot establish. Of the 26
losses, only **three** admit different final rules on the two sides,
even allowing every alternative proof. A direct grant counts as
no rule. The third loss pairs the Second Letter with Cyril’s Anathema
XII (`Cyril12`). The anathema affirms suffering directly but also
supplies the crucifixion needed for `cross`. That gives it a common
proof with Leo. The letter lacks that premise.

Conversely, a shared last step can conceal a difference further
back. Consider Mary’s title *Theotokos*, Mother of God. The rule
`title` requires that the Word is divine and that Mary bore him in
his humanity. In [the Second Letter (`431`)](../../sources/04-ephesus/case.json) and
[the confession at Chalcedon (`451`)](../../sources/05-chalcedon/case.json),
the editor finds two premises for the rule `birth`. Mary bore
the child in his humanity, and that child was the Word. We can
therefore attribute the human birth to the Word. The Catholic–Assyrian
declaration (`1994`) and [Constantinople II (`553`)](../../sources/06-one-nature/case.json)
grant the Word’s human birth directly.

In each pairing across these two groups, both witnesses grant the
Word’s divinity, `god(word)`. But their shared premises neither
state nor establish that Mary bore the Word, so the common proof
breaks down before `title`. Only the witness in the second group
grants the title itself. These four losses of the title are the only losses in which
both sides can finish with the same rule.

One proof can settle the question if both witnesses grant all its
starting premises. Their agreement then survives intersection.
If a premise is missing, we have ruled out only that proof. To
establish a loss we must also rule out alternatives like the argument
from crucifixion hidden by Cyril’s direct affirmation.

Of the 231 pairs of fragments, 152 have no affirmation or denial
in common. Of those that do, 61 retain everything they share and
18 lose at least one affirmation or denial. Since a pair may agree on several claims,
that gives us 244 matches, of which 218 survive. All 26 losses are affirmations (+).
Every one of the 85 shared denials (!) survives.

The losses cluster around five claims for which different premises
can do the same work. In the list below, each document
on the left pairs with every document on the right. The numbers
standing alone identify documents by year, including the creed
of Constantinople I (`381`), Florence (`1439`), and Constantinople III
(`681`). The other keys name passages, including John 15:26
(`John1526`), Augustine’s *De Trinitate* V (`Augustine5`), Gregory of
Nazianzus’s Letter 101 (`Gregory101`), and the Latin creed known as
the *Quicumque*. A pair recurs whenever it loses more than one claim.

* **Procession from the Father** pairs `381`, `John1526`, and `Quicumque`
  with `1439` and `Augustine5`. The two pairs involving `Quicumque`
  also lose **procession from the Son**.
* **Human birth of the Word** pairs `431` and `451` with `1994` and `553`.
  Those four pairs also lose **Theotokos**, as do the same two
  witnesses on the left when paired with `681` and `Gregory101`.
* **Human suffering of the Word** pairs `431` with `Cyril12`,
  `Gregory101`, `Leo28`, and `553`. It also pairs `Gregory101` with
  `Leo28` and `553`.

How much evidence do these losses require? Counting a premise once
per side, ten of the 26 losses need only two premises, eight require
three, and eight require four. John and Augustine illustrate the
minimum. John grants that the Spirit proceeds from the Father,
while Augustine needs only the premise that Father and Son together
are the origin of the Spirit. If we keep each fragment’s mapping intact, Augustine’s
count of one principle comes with that premise and the minimum
rises to three grants. Only John paired with Augustine or with
[`1439`, Florence](../../sources/09-florence/case.json) attains it.

## Why do all the denials survive?

In comparing the 22 fragments, we count a denial only when a
witness can establish it. Failure to prove an affirmation does
not by itself establish its denial. Each time two witnesses reach
the same conclusion with the same sign, affirmative or negative,
we count one match. A conclusion that both grant directly
survives as a shared premise.

What happens when neither witness grants the conclusion directly
and both must infer it? Of the ten affirmative matches that meet
this condition, two disappear when we keep only shared premises.
All 61 denial matches that meet the same condition survive.
Could the witnesses have reached the same denial from different
premises?

For an affirmative question we record separately whether a witness
can prove the affirmation and whether it can prove the denial.
Keeping the signs present in both answers gives what mathematicians
call the *meet* of the verdicts.
The proof checker Agda verifies in
[`VerdictMeet.shared-opposite`](../../agda/KnowledgeOrder.agda#L1016-L1021)
that a denial occurs in this meet exactly when each side can prove
the denial. Each proof can draw on its own premises.

The [general bound and passion example](../../agda/KnowledgeOrder.agda#L1023-L1075)
show that a common context can yield at most what both sides
establish independently. To explain why we always recover the
denial here, we need to know which premises every proof of it
requires.

The [test for shared grants](theory.md#when-can-a-single-grant-predict-every-pooled-and-shared-answer)
asks whether the premises common to all witnesses that can prove
a given sign suffice to prove it. Comparing intact fragments can
hide a distinction here. On the editor’s reading, Augustine and
the Council of Florence both count one principle of the Spirit
and identify Father and Son together as the origin. Since these
premises always occur together in the records, the comparisons
alone cannot tell us which premise a proof needs.

We therefore let a reader take either premise without the other.
In Agda’s [vocabulary of grants](../../agda/Councils.agda#L79-L86),
we use the 46 distinct direct signs as local premises. Taking whole
books as grants would keep their clauses together. We allow every
subset of this stock Ω and make no assumption about pooling.

A sign is reachable if some selection of grants proves it. We call
any such selection a *support* for the sign. A support is *minimal*
if no proper subset suffices. For example, the count and the joint
origin together support procession from the Father. On the editor’s reading,
naming Father and Son together as the origin lets us name the
Father separately. Augustine’s proof needs only the joint origin.

For a reachable sign, **all pairs of grant sets preserve agreement
on intersection if and only if the sign has a unique minimal support**.
Since Ω is finite, every sufficient set contains a minimal support.
Among its sufficient subsets, one of smallest size will do.
A unique minimal support must therefore be a *least support*,
contained in every sufficient set.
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
exact counts, and one follows from joint origin.

Suppose we have seen just one witness’s proof of a denial. Once we
identify the single grant that suffices, we know that every other
witness to the denial must grant it too. However many grants we
withdraw, if both witnesses can still prove the denial, they can
prove it on common ground.

For a given pair, exactly two single withdrawals erase the match.
We can withdraw the supporting grant from either witness. Every
other withdrawal leaves that grant in both records.

## What disappears when Augustine supplies only the count?

In *De Trinitate* V.14.15 Augustine counts one principle of the
Holy Spirit. On the editor’s reading, the Council of Florence shares
both that count and Augustine’s identification of Father and Son
together as the origin of the Spirit.
Which denials can we still attribute to both witnesses if we take
only the count from Augustine?

In the [local record for Florence](../../sources/catalog.json#L255-L269)
(`1439`, [*Laetentur caeli*, §1300, concluding clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm)),
*ex utroque* and *ab uno principio* occur in the same clause.
The catalog glosses them as “from both” and “from one principle”.
Its reading takes “both” to refer to the Father and Son identified
in the preceding clause. With that identification and the wider
reading of Augustine V.14.15, the two witnesses share three denials.
The exact count excludes both two and three principles. From the
joint origin the rule `jointnotsole` excludes the Father as sole
origin.

Keeping Florence fixed, we first restrict Augustine to *unum principium*.
The shared count still excludes two and three principles.
Only Florence can still deny that the Father is the sole origin,
since only Florence supplies the joint origin. Neither record
affirms that the Father is the sole origin. Asked whether he is,
Augustine, Florence, and their common ground therefore answer
OPEN, OPPOSED, and OPEN respectively. Here the agreement disappears
**before comparison**. Augustine’s selected words already leave
the question unsettled.

The reverse experiment keeps joint origin and withholds the count
from Augustine. The two witnesses still exclude the Father alone,
but now Augustine and the common ground leave both numerical questions
OPEN. As long as we keep the registered fragments intact,
either premise [predicts](theory.md#when-can-a-single-grant-predict-every-pooled-and-shared-answer)
agreement against two principles. Only the count suffices to prove
that denial, and withdrawing it erases two matches at once.

For the full collection we withdraw one grant from one document
at a time, restoring it before the next trial. In one trial we remove
the count from Augustine, in another from Florence.
We compare all 231 pairs in each of the 114 trials. Each of the
85 original denial matches disappears in exactly two trials, leaving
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

Suppose every pair of witnesses can prove **one fixed claim** from
premises they share. Could the whole group still lack a common
argument? In the [triangle of agreements](agreement-topology.md)
the claim can change from pair to pair. Here we ask whether the
proof can change while the claim stays the same.

Let Ω be the collection of 46 distinct premises that the editor
takes directly from the fragments. Under the editor’s rules, each
denial reachable from Ω requires a particular grant that suffices
on its own. Any number of readers drawing from Ω who prove that
denial therefore share a proof. For an affirmation such as
the human suffering of the Word of God, one pair might appeal to crucifixion
while another shares a direct affirmation of suffering.

For either sign, affirmation or denial, a *minimal support* is a
set of grants that proves it and ceases to do so if we remove
any member. For **any nonempty family of readers drawing grants
from Ω**, a fixed sign follows from the intersection of their
grants exactly when they share a minimal support for it.
Since Ω is finite, we can remove grants from a successful
intersection until no further grant can be spared. Conversely,
a support present in every reader’s grants lies in the intersection,
where its proof still works under the same rules. This extends
the reasoning of
[`EvidenceLattice.common-support`](../../agda/EvidenceLattice.agda#L20-L28)
from two contexts to a family. Different families can succeed
for different reasons, even when no one support is common to all
who prove the sign.

This gives a bound on how many readers we need to expose a failure.
If the sign has *m* minimal supports and none is common, each support
has a reader who lacks at least one of its grants. Taking one such
reader per support gives a group of **at most m readers** who already
rule out every proof. For a reachable sign
this gives a nonempty witness to failure, even if one reader
rules out several alternatives. Thus among readers who individually
prove the sign, a failure invisible in pairs requires at least three
minimal supports.

With the 46 direct signs and 61 rules fixed, the computation finds
60 reachable signs with one minimal support, three with two, and two
with three. Only Mary’s title *Theotokos*, Mother of God, and the
Word’s human suffering can therefore pose the difficulty. What
happens if each reader brings just one of the 22 fragments?

For the title, the only two fragments that grant both the Word’s
human birth and his divinity, the Catholic–Assyrian declaration
(`1994`) and Constantinople II (`553`), also grant the title itself.
Any group sharing those two direct grants can therefore dispense
with the inference. That leaves just the direct title and the proof
that combines the Word’s divinity with a human birth inferred
from the birth and identity of Mary’s child.

For suffering, the three routes remain distinct, but only Cyril of Alexandria’s
Second Letter (`431`) identifies the child with the Word and
attributes suffering to the child. It grants neither the Word’s
suffering nor his crucifixion directly, so it shares no proof of
the event with any other fragment. Among the others only two
routes remain. In both examples, then, a failure among fragments
that each prove the claim would already show up in a pair.

The [independent check](../../tests/test_inquiry_common_ground.py)
joins two fragments proving a given sign whenever their shared grants
prove it too. A group in which every pair is joined is called a clique.
A **maximal clique** admits no further member, so an isolated fragment
also counts. Sixty signs have one maximal clique each, four have two,
and human suffering has three. Forward inference succeeds on the
grants common to each maximal clique. Every clique in a finite collection
lies in a maximal one, and removing readers can only enlarge the set
of shared grants. Thus **pairwise proofs suffice for
every nonempty selection of individual suppliers**.

### What changes when each reader brings two letters?

Can three readers agree in pairs about the Word’s human suffering
yet have no proof in common? To give each pair a different argument,
we let each reader bring two of three letters. In Cyril of
Alexandria’s Second Letter (`431`, C), the editor finds the two
premises of `passion`. Mary’s child suffered in his humanity,
and that child was the Word. Leo’s Letter 28 (`Leo28`, L) supplies
the crucifixion from which we infer suffering (`cross`).

Can Gregory of Nazianzus (G) supply a third argument? In the
[catalog’s `gregory-passion`](../../sources/catalog.json#L176-L190),
[Letter 101, contrast of flesh and divinity](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml),
παθητὸν σαρκί describes the capacity to suffer in the flesh.
The [mapping for `Gregory101`](../../sources/12-gregory/case.json)
goes further in taking the letter to attribute actual suffering
directly to the Word. We rely on the local records for all three
letters. The linked editions have not been independently consulted.

Each reader pools the direct grants of two whole fragments before
comparison. We write CG for the reader who brings Cyril and Gregory,
CL for Cyril and Leo, and GL for Gregory and Leo.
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
suffering directly in Leo while retaining Gregory’s attribution
gives all three pools a common proof, even though Leo’s own
answer stays the same. On the registered readings **three is sharp**
for readers allowed to pool whole documents. Singletons
and pairs miss this failure. Checking every subfamily of up to three
readers always suffices, since pooling stays within Ω and every
reachable sign has at most three minimal supports there.

## Which comparisons survive a change of witness?

When two readers pool letters before comparing their evidence,
we can still ask which letter warrants a particular inference.
What if the editor has already combined two passages in a single
record? John’s Gospel affirms that the Spirit proceeds from the
Father. On the editor’s reading of Augustine, the same conclusion
follows because Father and Son together are the origin. If the
combined record shares a proof with a third witness, are we free
to cite either passage?

In the Latin [`Quicumque`, Spirit clause following *Filius a Patre solo*](https://sourcebooks.fordham.edu/source/quicumque.asp),
the words *a Patre et Filio* in the [local excerpt](../../sources/catalog.json#L221-L236)
could name Father and Son together as the origin of the Spirit.
On the [registered reading](../../sources/13-procession/case.json)
the creed grants each relation separately. John shares its premise
for procession from the Father. Augustine reaches the same conclusion
from joint origin, a premise the creed does not supply on this reading.

To see what the merger changes, we count every nonempty group whose
shared grants prove `proceeds(spirit,father)`. A successful group is
**maximal** if adding any other witness costs it its common proof.
Before the merger there are two maximal groups. The creed of
Constantinople I (`381`), John (`John1526`), and the *Quicumque*
grant procession from the Father directly. That gives seven
successes, counting the three witnesses singly, the three pairs,
and the trio. Florence (`1439`) and Augustine (`Augustine5`)
share the argument from joint origin, giving three more.

A partition divides the records into blocks. Here John and Augustine
form one block and every other witness stands alone. Counting each
block as one witness gives us the *quotient*. The maximal groups
still have three and two members, but the merged record by itself
appears on both lists. Counting it once leaves **nine successful
groups**. In each we can still identify a passage that warrants
the comparison. John can represent the block in proofs by direct
grant and Augustine in proofs by joint origin.

Finding one passage for each proof still leaves us to ask whether
we can substitute the other. We keep the **original names** but
let either name give access to both passages. The merged record
now lets us cite John, Augustine, or both alongside the creed,
though only John supplied the shared premise. The group sharing
the direct grant now has four names, giving 15 selections once we
exclude the empty one. The group sharing joint origin has three
names, giving seven. John alone,
Augustine alone, and the two together occur on both lists, leaving
$15+7-3=19$ distinct successes. Pooling the entire collection would
hide the change, since the total stock of grants stays fixed.

On the [collective reading](../../sources/13-procession/README.md#three-readings)
joint origin replaces both direct relations in the creed, retaining
the denial of creation. Neither reading supplies a count of principles.
The creed moves to Augustine’s group, where both can use `jointfather`.
The groups exchange sizes, so the merger again takes us from
**10 to 19** successes. Yet now `John1526` gains a common proof with
`Quicumque` through `Augustine5`. The same totals conceal a reversal
in who supplies the missing premise. Authorship of the creed remains
open. We rely on the local mapping without independent consultation
of the linked edition.

### A test on maximal groups

When an editor merges records, each passage keeps its own premises
and gains those of its companions. Which mergers leave us free to
cite exactly the same groups of passages for a given affirmation
or denial? A nonempty group succeeds if its shared premises
prove the claim. It is maximal if no larger group containing it
succeeds. Every old success survives a merger. We need to detect
new ones.

We divide the witnesses into finitely many blocks and pool the
grants within each block. The rules stay fixed, and the grants
come from the stock Ω of 46 direct premises. A minimal support
is a set of premises sufficient to prove the claim with no premise
to spare. For each such support we list the witnesses that grant
the whole set directly. Every nonempty list therefore forms a
successful group. By the [family result](#when-do-pairwise-proofs-suffice),
every successful group lies on at least one list. Discarding empty
lists and those properly contained in another therefore leaves exactly
the maximal successful groups. We repeat the calculation for the
pooled blocks, then expand each group of blocks by restoring all
its names.

**Every comparison survives exactly when each expanded maximal group
of blocks is contained in an old maximal group.** Restoring several
names for one block repeats the same grants in the intersection,
leaving the common proof intact. So each expansion succeeds after
pooling. Unless it lies in an old maximal group, it is a new success.

Conversely, suppose a group of names succeeds after pooling.
The blocks it meets share the same proof. Since there are finitely
many blocks, we can extend that set to a maximal successful group.
If its expansion lies in an old maximal group, the names we started
with already shared that group’s proof.

John’s Gospel grants procession from the Father directly, while
Augustine’s reader infers it from the joint origin of the Spirit
in Father and Son. Neither passage supplies the other’s premise.
Why does their membership in different maximal groups rule out
joining them?

Whenever an old maximal group meets a block, adding the rest of the
block costs it nothing after pooling. If every comparison survives,
the enlarged group must already have succeeded. By maximality the
whole block was there all along. Thus names in one block must belong
to exactly the same old maximal groups.

With memberships matched, one question remains. For every successful
group of blocks, could we have made the comparison before pooling
with **one representative from each block**? If comparisons are
preserved, any choice works because the entire expansion already
succeeded. Conversely, one successful choice suffices. The representatives
lie together in an old maximal group and matching memberships put
their entire blocks there, proving containment.

Why insist on matching memberships as well? The Latin creed known
as the *Quicumque* names Father and Son in its account of procession.
If we read it as naming each separately, only John can represent
the merged record alongside the creed by supplying the direct premise.
If we read it as naming them jointly, only Augustine can supply
the joint premise. On either reading we have a representative but
cannot freely substitute one passage for the other.

### When can an editor use the old groups alone?

Suppose we want to combine records without changing which groups
of passages share a proof of a given affirmation or denial. Can we
decide which records to join from the old maximal groups alone?
These are the groups that would lose their common proof if we
added any other passage. Even if two records belong to exactly the
same maximal groups, pooling their premises might supply an
argument neither could make alone.

The records we join form a *block*. A record supplies a set of
premises if it grants every one directly. A *minimal support* for
a sign is a set of premises that proves the affirmation or denial
and has no sufficient proper subset. Suppose **each minimal support for the
sign contains a premise with the same suppliers as the entire support**,
counting direct grants throughout. Any block supplying the support
must get that premise from a member who already supplies the whole
support. Conversely, if no premise has this property, for each
premise we can choose a supplier lacking part of the support.
Together those suppliers furnish the support although none has it
alone. This is the
[supplier argument](theory.md#one-theorem-about-all-selections)
applied to the conjunction of a proof’s starting premises. Knowing
only that some member already proves the conclusion would allow that
member to use an entirely different argument.

Under this premise condition, whenever blocks share a proof we can
choose a minimal support they share and find a representative in
each block who supplies it in full. Together these representatives
share a proof, so some old maximal group contains them all. If
members of each block belong to exactly the same old maximal groups,
we can replace each representative by the whole block without
leaving that group. Conversely, joining witnesses with different
memberships would enlarge at least one old maximal group.
Joining all witnesses with identical memberships therefore gives
the **coarsest partition** preserving every comparison for the sign.
For several signs observed separately, the
same reasoning requires matching memberships for each sign at once.

The [finite check](../../tests/test_document_partition.py) finds the
premise condition in all 72 minimal supports counted with their
conclusion labels across the 65 reachable signs. Its force is clearest
where two witnesses have different arguments. The
[Catholic–Assyrian declaration (`1994`), Union and Marian titles](../../sources/04-ephesus/case.json#L37-L50)
and [Constantinople III (`681`), Exposition following the five synods](../../sources/07-wills/case.json#L4-L15)
both grant Mary the title *Theotokos*, Mother of God, directly.
Only the former also supplies the Word’s human birth and divinity
together, from which we can infer the title. Every witness supplying
those two premises already grants the title, so this proof adds
no maximal group. Neither record supplies the other argument,
which begins by identifying Mary’s child with the Word. The two
records thus belong to the same maximal groups. Joining
them preserves all 18 successful groups for the title, although only
ten remain distinct when we count the merged record once.

The same rules allow a different outcome on **hypothetical** records.
Records a and b both grant the title. In addition, a identifies
the child with the Word, while b grants the child’s human birth and
the Word’s divinity. Record c combines those three premises without
granting the title directly. The maximal groups are
{a, b} and {c}. Only c can infer that Mary bore the Word in his
humanity (`birth`) and use his divinity to establish the title
(`title`), yet each premise also occurs in a or b. Joining a and b
assembles the argument they can now share with c. Here the memberships
match, yet **no choice of representatives** recovers the comparison
between the two blocks. Record c shares only identity with a. With
b it shares the child’s birth and the Word’s divinity, but lacks
the shared premise that would let them attribute the birth to the
Word. Four successes become seven as both pairs with c and the
triple gain a common proof.

For each sign in the registered collection, every successful group
of blocks has representatives. What can we miss if we forget to
ask whether the passages we join belong to the same maximal groups?
The [Cyril scale table](agreement-topology.md#what-counts-as-one-witness)
counts independent loops in the pattern of groups sharing a proof
of either the Word’s human suffering or Mary’s title. It records
one independent loop both before and after joining Cyril of
Alexandria’s Second Letter (`431`) to his Anathema XII (`Cyril12`).

For suffering alone, each of the nine successful groups obtained
by counting the two passages as one has representatives. Yet the
ten original successes grow to 19 when we restore the names.
On the editor’s reading, Gregory of Nazianzus attributes suffering
directly to the Word in Letter 101. We can now cite Cyril’s letter
alongside Gregory for that direct attribution because XII supplies it.

For the title the transfer runs the other way. XII gains the letter’s
proof through the child’s identity and can now share it with
[`451`, the final confession at Chalcedon](../../sources/05-chalcedon/case.json#L10-L24).
The successful groups for the title grow from 18 to 22, while all
31 groups that establish that the Word had a human mind remain
unchanged. Merging John and Augustine let us cite John’s affirmation
of procession from the Father under Augustine’s name. Here too the
combined record lets us cite one passage of Cyril for an argument
we owe to the other.

**Reproduction.** The test for common ground starts with every
direct grant or rule conclusion, since no other sign can enter
closure. Working backwards through the acyclic rules, it records
each possible final step together with each set of direct premises
that can support it. Even where a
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
in this experiment. The dialogues above use the full calculus, as does the
[replay of the registered dialogues](../../casaubon/dialogue.py#L484-L489).

From the repository root, the first command prints the one relation
John and Augustine share. The second checks both orders of comparison
offline.

```sh
python3.12 -B dialogue.py --common John1526 Augustine5
python3.12 -B -m unittest tests.test_inquiry_common_ground tests.test_document_partition tests.test_warrant_public_proof
```
