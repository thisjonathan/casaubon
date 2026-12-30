# Can the excerpts preserve a distinction while losing its grounds?

Chalcedon’s final confession describes Christ *ἐν δύο φύσεσιν*,
“in two natures” in the [catalog gloss](../../sources/catalog.json#L156-L174).
On the catalog reading the adverbs that follow exclude confusion and
division from the union itself. Does a reader
who has those exclusions already have an affirmation of union? The
answer matters even if the reader can still tell two senses of “one
nature” apart.

The catalog entry `chalcedon-natures` links the numeral to an exact
count and the four adverbs to separate denials of fusion, change,
division and separation. The [wider reading of the Definition](../../sources/05-chalcedon/case.json)
at `451` also grants `union`. In the [calculus](../../casaubon/corpus.py)
the qualified union expressed by `united` requires that premise together
with `!fusion` and `!divided`. A reader who takes the qualifications
themselves to affirm a union could supply the missing premise here.
That would recover the wider answer without changing a single comparison
among the three readings.

| Evidence at 451 | Qualified union | Fusion | Exactly one nature |
| --- | --- | --- | --- |
| Final confession and exclusions | SUPPORTED | OPPOSED | OPPOSED |
| Excerpt links alone | OPEN | OPPOSED | OPPOSED |

Both rows set union apart. Only the first gives a reason to affirm it.
In the second, neither sign of qualified union follows from the selected
premises. Fusion still meets a direct denial and the count of two still
excludes one. OPEN records the limits of this fragment under these rules.
The Greek comes from the local transcription of the [Early Church Texts
edition](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml).
The calculation uses the local mappings and source notes. The
comparison of the two Marian titles below also draws on the linked
translation of the council.

## Whose passage supplies the union?

The last word of the extract, *γνωριζόμενον* (“recognized”), leaves
room for a different account of the four adverbs. A reader might
understand *ἀσυγχύτως* as an instruction to distinguish the natures
in acknowledging Christ. Moving from a constraint on recognition to
a denial of fusion in the union then needs an argument. On the
catalog reading, by contrast, what makes such recognition correct
is precisely that the natures retain their properties. The
[source note](../../sources/05-chalcedon/README.md) reads the wider
confession of one Son as supplying the union they enter into.

To decide between these readings we would need the governing Greek
that identifies the one recognized, the attachment of the adverbs
to the participle and the connection of that construction to the
clauses about preserving the properties of each nature. Even a clear
instruction about recognition could express a commitment about its
object. Evidence that the council itself invokes those properties
to exclude confusion would support that further step. Conversely,
if identifying the one recognized already commits the speaker to
union in the short extract, the gap disappears there. The five
catalog links leave that positive premise to the wider confession.

Keep the five links as they stand and allow a reader to draw on
[Constantinople II](../../sources/06-one-nature/case.json) as well.
No excerpt links to `553`, and no rule concludes `union`. The reader
must therefore find a direct grant. How much must the reader add?
Here one addition admits **all** the wider grants at one document key
and mapping locator. Even the partly represented final confession
costs one such addition to complete.

There are exactly two ways to recover `union` at that price. Completing
**451, Definition, final confession** lets Chalcedon supply the entire
argument for `united`. Admitting **553, Anathemas 4–5** also gives
`union` and a denial of division, but the reader still needs Chalcedon’s
denial of fusion. The two additions tie even for the qualified conclusion
because the reader kept that denial throughout.

In the [dialogue about one incarnate nature](../../sources/06-one-nature/dialogue.txt#L5),
A has only `553`. On the union reading, [A’s proof](../../agda/Sessions.agda#L691-L712)
uses three premises from that council. Recovering the answer from
its own catalog links costs **two** passages, since anathemas 4–5
supply two premises and the denial of fusion comes from anathemas 7–8.
The tie explains how to complete a pooled argument. It gives no reason
to assign the later council’s premise to the earlier excerpt.

[Vincent of Lérins](../../sources/catalog.json#L286-L301) makes the
danger particularly clear. In *Commonitorium* XIV (`Vincent14`), the
local mapping takes *uniendo se homini* to warrant union and *non
confundendo* to exclude confusion. It leaves division open. Thus
Vincent and Chalcedon each leave qualified union OPEN on their excerpt
links, yet pooling just those links proves it at no cost. The
[theorem on selections](theory.md#one-theorem-about-all-selections)
explains the change. Among these two excerpts every premise of the
rule has a supplier and neither excerpt supplies the head. The
supplier condition that holds for whole registered documents fails
after restriction.

The [crosswalk calculation](../../casaubon/crosswalk.py) is an instance
of [minimal passage requirements](../provenance/README.md#find-minimal-passage-and-rule-requirements).
Give a linked premise the empty requirement and a wider grant its
single locator within its document. At each inference take the union
of the requirements of its premises, so a passage used twice costs
only once. Keeping all alternative proofs allows us to discard strict
supersets safely, since union with further requirements preserves
inclusion. Only at the conclusion do we select the shortest sets.
An [independent forward check](../../tests/test_warrant_coverage.py)
tried all 256 subsets of the eight locators at `451` and `553` and
found the same two minima for both `union` and `united`.

## Which citations survive disagreement about recognition?

The tie depends on a denial that a reader of *γνωριζόμενον* might
withhold. Suppose one reader accepts all five links, a second takes
only the count of two natures from the excerpt and a third suspends
endorsement of the excerpt altogether. All three can still consult
the wider passages. We want **one selection of passages that lets
each reader establish qualified union**. Each may use a different
argument. Withholding a denial leaves a gap in that reader’s evidence
and gives no support to the opposite claim.

If all three accept the full [final confession at `451`](../../sources/05-chalcedon/case.json),
it alone succeeds at a cost of one passage. Anathemas 4–5 lose their
tie because two readers can no longer borrow the denial of fusion.
Now suppose the wider wording warrants union and excludes division,
but the objection about recognition still applies to fusion. For the
reader starting with no links, **Anathemas 7–8 become indispensable**.
Either the confession or Anathemas 4–5 supplies the two remaining
premises. Both pairs work for everyone, yet only the latter permits
us to locate all three premises at Constantinople II. If the wider
confession loses all three relevant grants, only that latter pair
survives. The [forward check](../../tests/test_warrant_coverage.py)
tried all 256 selections under each of these three conditions. The
restrictions are hypothetical throughout. Even locating all three
premises at one council leaves open whether it endorsed the editor’s
inference from them.

Here the least generous excerpt reading settles sufficiency because
the other two only add grants to it. The [crosswalk search](../../casaubon/crosswalk.py)
also allows readers whose grants are incomparable. This is an instance
of the [minimal support argument](theory.md#can-we-still-tell-whether-the-witnesses-share-a-proof-of-the-title).
For each reader and each requested sign, every successful selection
contains an inclusion-minimal set sufficient for that sign under that
reading. Their union still lies inside the selection and suffices for
everyone, since adding passages preserves derivability within each
reading. Conversely every such union works. We can therefore keep
just the shortest unions **after** combining the requirements, counting
the same locator at the same key once. The search retains each reader’s
suppliers separately. That distinction matters even when everyone
uses the same three premises.

Suppose one editor takes the denial of fusion from the confession
as a whole, withholding the link from *ἀσυγχύτως* alone. A second
accepts the link but declines to credit the wider mapping with a
separate warrant for that denial. Leave every other attribution
intact. Completing the confession now gives both editors **one
argument** for qualified union. Each can affirm union and exclude
fusion and division. Yet if asked to point to the evidence for the
second premise, they give different answers.

Require them to agree on a citation for each premise, and **both
shortest selections include Anathemas 7–8**. Only there do the two
editors accept the same warrant for excluding fusion. Either the
confession or Anathemas 4–5 supplies union and excludes division.
The latter choice lets them cite Constantinople II throughout.
Allow two arguments distinguished by their citations and the
confession alone suffices again. A [forward check](../../tests/test_warrant_coverage.py)
tested all three requirements over all 256 selections of the eight
passages at `451` and `553`.

The adverb occurs in the very confession we have counted separately.
If the question is which council excludes fusion, both editors can
already answer Chalcedon. The stronger test asks whether they agree
on how much of its wording warrants that answer. The [note on
Anathemas 7–8](../../sources/06-one-nature/README.md) connects the
exclusion to the danger of making a compound substance of divinity
and humanity. Agreement on that citation would still leave open
whether Chalcedon’s adverb alone excludes such a compound. The
difference between citing a conclusion and supplying grounds for it
arises again when the later council names Mary.

## When can a reader leave out the explicit title?

In the registered reading of [Constantinople II](https://www.papalencyclicals.net/councils/ecum05.htm)
the shortest route to Mary’s title runs through Anathema 6. Yet to
establish both the title and the Word’s human birth from Mary takes
two passages whether we cite Anathema 6 or leave it out. The reason lies
in the [mapping of the six passages at `553`](../../sources/06-one-nature/case.json).
Anathemas 2–3 alone supply the Word’s human birth from Mary. Once we
have admitted them, we can add either Anathema 6 for the explicit
confession of *Theotokos* or Anathema 10 for the divinity of the Word.
In the latter pair the editor’s [rule `title`](../../casaubon/corpus.py#L76-L77)
names Mary Mother of God because the person she bore according to
his humanity is divine.

The tie disappears if the reader also asks for the Word’s divinity.
Only Anathema 10 supplies it here, just as only Anathemas 2–3 supply
the birth. **Those two passages together already yield all three
conclusions.** Choosing the shortest proof of each conclusion separately
would send us to a third passage, Anathema 6, for a title we can now
infer.

Neither route to the title includes the other, so both survive until
we combine them with the requirements for birth. Forward inference
over all 64 subsets of the six passages [confirmed both results](../../tests/test_warrant_coverage.py).
The same example separates agreement on a selection from agreement
on a proof. Suppose one reader withholds the direct title at Anathema
6 while another withholds divinity at Anathema 10. To give each a
proof of the title we need all three passages, even though neither
reader uses all three. If the second reader now accepts divinity, the
indirect pair suffices for both. Keeping only that reader’s shortest
route would still charge us for Anathema 6.

What would a reader lose by citing only the winning pair? To show that
the council **itself calls Mary** *Theotokos*, we need the explicit
attribution recorded at Anathema 6. The rule alone cannot establish
that the council argued from these two passages. An explicit appeal
in Anathema 6 to the birth and divinity of the one born would be
evidence for attributing that reasoning to the council. The local
mapping records only the title there.

## Can every pair share an argument that the three lack together?

The difference between naming Mary and explaining the name becomes
sharper when we read Anathema 6 alongside [Chalcedon’s Definition](https://www.papalencyclicals.net/councils/ecum04.htm).
The [final confession at `451`](../../sources/05-chalcedon/case.json)
gives the editor a third way to reach the title. Mary bore the child
according to his humanity. Since the child is the same person as
the Word, the [rule `birth`](../../casaubon/corpus.py#L68-L69) attributes
that human birth to the Word. The confession also supplies his
divinity, so `title` applies. A reader who starts instead from
Anathemas 2–3 at `553` can take the Word’s human birth directly.
The two readers can agree on the last inference while disagreeing
about what warrants its first premise.

Count an argument by the **direct signed premises** sufficient to
establish the title, dropping any premise whose removal would leave
the rest sufficient. This gives exactly three arguments. A reader
can cite the title itself, combine the Word’s human birth with his
divinity, or combine the child’s human birth and identity with the
Word’s divinity. These exhaust the alternatives because only `title`
concludes the title and only `birth` can supply its first premise by
inference. Divinity can come from the confession or Anathema 10
without changing the argument.

Consider three editors who have both councils before them. Each
suspends just one attribution in the wider mappings, leaving the
excerpt links intact. The first withholds the title at Anathema 6,
the second the Word’s human birth at Anathemas 2–3 and the third the
child’s human birth in the confession. The first two can still start
with the child. The first and third can start with the Word, while
the second and third can cite the title itself. **Every pair shares
grounds, but each argument loses one reader.** Even the entire
collection of eight passages cannot give the three a common argument.
The omissions are trials of the mappings. None asserts a denial.

Allow two arguments and **two passages suffice in exactly two ways**.
In both, Chalcedon supplies the argument from the child for the first
two readers. Adding Anathema 6 lets the third cite the title. Adding
Anathemas 2–3 instead lets that reader combine the Word’s birth at
Constantinople with his divinity at Chalcedon. The tie conceals a
difference in attribution. Only the first selection preserves the
later council’s explicit use of the title. Without Chalcedon, the
first reader needs both Anathemas 2–3 and Anathema 10, and the second
still needs Anathema 6. This explains why the confession occurs in
every shortest selection even though the later council alone can
satisfy everyone.

The [common support criterion](theory.md#a-criterion-for-a-fixed-selection)
explains the result for any finite family under fixed rules. For a
given selection, associate each minimal argument with the readers
who have **all** its premises directly. At most $k$ arguments suffice
exactly when at most $k$ of these groups cover the readers. Indeed,
each reader can use an argument from any group containing that reader.
Conversely, each successful assignment puts every reader in the group
for the assigned argument. One group gives the usual test on common
grants. With as many arguments as readers we recover independent
derivability.

The same proof covers the dispute over *ἀσυγχύτως*. For each minimal
set of premises, choose one supplier for each sign. A supplier is
either a catalog excerpt ID or a document key together with its
wider passage locator. Each complete assignment defines a group of
readers who accept every indicated attribution. For one argument
we can therefore intersect the readers’ sets of **signed premises
paired with suppliers**, then forget the suppliers and apply the
rules. Forgetting them before intersection gives the original test
and lets the two Chalcedonian attributions count together. The
[search](../../casaubon/crosswalk.py) uses that original test by
default and counts complete assignments with `preserve_suppliers=True`.
Neither convention alters what follows for an individual reader.

To minimize citations under either convention the search keeps
both the passages used and the arguments used. A choice can safely
replace another when it requires a subset of each, since combining
either with further readers preserves both inclusions. After imposing
the argument limit we take the smallest passage sets. An [independent
check](../../tests/test_warrant_coverage.py) tried all 256 selections
for the three readers of the Marian title under the original convention.
In all 112 where each reader could reach the title, some pair could
also reach it from common direct premises. That pair and the remaining
reader account for the tie with unrestricted choice.

One might read the confession’s identification of the Son as itself
attributing the birth to the Word. The wording that governs the birth
clause, especially the subject to which it attaches the qualification
about humanity, would bear on that reading. Recording the Word’s
birth directly at `451` would let all three start with that premise
and divinity there, even with the three omissions in force. The
confession alone would then suffice. This change would still give us
no testimony that Constantinople used the title. For that question
the wording of Anathema 6 matters again when we turn to Gregory.

## What can Gregory and the council prove on the same grounds?

Omitting Anathema 6 changes what we can say about the council’s
agreement with Gregory of Nazianzus. In the [mapping of Letter 101](../../sources/12-gregory/case.json)
the passage headed “Ep. CI, attribution of the passion and the Marian
title” gives Mary the title directly. Neither premise of the council’s
indirect argument occurs among Gregory’s grants. Even if we restore
every other passage, the inference that saved us a citation at `553`
cannot supply an argument available to both witnesses.

The catalog already links Gregory’s passage to claims about suffering,
but leaves the title unlinked. A reader pooling the excerpts can
therefore recover *Theotokos* with **one addition**, either by completing
that passage at `Gregory101` or by admitting Anathema 6 at `553`.
A reader seeking a shared proof needs **both**. Of the 256 selections
of the two incomplete passages in the letter and the six missing
passages at the council, [forward inference](../../tests/test_warrant_coverage.py)
gave the title in 208 pooled selections. On the premises common to
both witnesses it succeeded in exactly the 64 selections containing
those two attributions. The other six choices were immaterial.

But the [council’s second anathema](https://www.papalencyclicals.net/councils/ecum05.htm)
already calls Mary Mother of God in the course of confessing the
Word’s human birth. The sixth takes up the title itself and gives
reasons for it. Is naming Mary in the first passage enough to count
as granting the title? If it is, a reader can cite either passage.
Across the same [256 selections](../../tests/test_occurrences.py)
the number with a shared proof rises **from 64 to 96**, and the
number with a pooled proof **from 208 to 224**. The full documents
give exactly the same answers. An editor requiring a passage that
actually defends the title has a reason to keep the narrower count.

This calculation applies the [common support criterion](theory.md#can-we-still-tell-whether-the-witnesses-share-a-proof-of-the-title)
to passage costs. A proof survives comparison exactly when every
witness supplies each of its direct premises. For each minimal set of
premises sufficient for the conclusion, each witness needs a passage
for each missing premise. If even one witness lacks a premise in
its full mapping, that route fails. Otherwise we can choose among
[occurrences](../registry/README.md#when-one-claim-occurs-twice) at
each witness. Every successful selection contains such a route.
Taking the shortest unions across those choices gives all
the [minimum additions](../../casaubon/crosswalk.py), counting a passage
only once even when it supplies several premises.

For suffering in the flesh, **no selection succeeds on common grounds**.
Gregory’s full record affirms the event, whereas the editor infers it
at `553` from crucifixion in Anathema 10. The only premises the full
records share are the title and the affirmation of a human mind.
Even together they leave suffering OPEN. Compare [Cyril’s Twelfth
Anathema and Leo’s Letter 28, V](../../sources/catalog.json#L125-L155).
Although Cyril also affirms suffering directly, both excerpts already
supply crucifixion in the flesh on the catalog reading. The editor
can therefore use the same inference for both at no additional cost.

Two textual decisions could move Gregory and the council in opposite
directions. In [Gregory’s contrast of flesh and divinity](../../sources/catalog.json#L175-L190),
*παθητὸν σαρκί* describes capacity. Unless the wider letter warrants
an event, Gregory loses even his independent affirmation. In the
other direction, [Anathema 3](agreement-topology.md#what-did-the-council-itself-say)
speaks of the sufferings the Word willingly endured in the flesh.
If the council’s refusal to separate the sufferer from the worker of
miracles warrants recording that event directly, the council and
Gregory on the stronger reading would share the affirmation itself.
Restoring Anathemas 2–3 under the present mapping brings back birth
and identity alone. No choice of passages can make that editorial
change for us.

## Why does one reader still need the anathema?

The [Nicene profession](../../sources/catalog.json#L33-L63) names the
Father in the very clause that calls the Son begotten. In *γεννηθέντα
οὐ ποιηθέντα, ὁμοούσιον τῷ πατρί*, however, the Father is named as the
one whose substance the Son shares. A reader might take him also to be
the agent of the passive. That would give the reader, in this short
excerpt alone, the point on which [the council agrees with Arius](../studies/01-nicaea.md#which-part-of-the-creed-agrees-with-arius).
The catalog leaves that attribution to the wider profession.

To recover both the agreement about who begot the Son and the dispute
about his prior existence, we need to know what Nicaea can establish
on its own. Borrowing the Father's agency from Arius would make the
pooled answer look the same even if the council were silent. Since
neither claim follows by rule, the passage calculation reduces to
finding a direct source for each. Starting with `nicaea-son` alone,
we need **Profession §1** for the Father's agency and **Closing
anathemas §2** for the denial of prior absence in the [mapping of
`325`](../../sources/01-nicaea/case.json). Adding the Latin rendering
changes neither requirement. Both excerpts warrant the same denial
of creation and affirmation of shared essence.

With all three entries, [only §1 remains to be added](../../tests/test_warrant_excerpt_nicaea_son.py).
What saves a passage is the editor's account of who is speaking.
“Before he was begotten he was not” in [`nicaea-before`](../../sources/catalog.json#L65-L78)
expresses the proposition Arius affirms. The council quotes it to
condemn it. A reader given the words without that framing would still
need §2 to establish the council's stance. Even when both readers
consult the same two passages, only the reader who accepts the framing
can set §2 aside and still cite a warrant for the denial.

## Which differences survive elsewhere?

If we keep the witnesses separate, how often can an excerpt still
distinguish readings after losing a premise?
The [coverage audit](../coverage/README.md)
counts direct links, and [the closure comparison](../../casaubon/coverage.py)
already identifies changed answers. The [witness theorem](observations.md)
makes the collection test a union of the distinctions obtained separately
at each key. What remains to find is how far the catalog lies from
recovering **who makes each distinction**, and how much more evidence
would recover what each witness says.

Even within one letter, the answer depends on which clauses we include.
In [Arius to Eusebius, §4](../../sources/catalog.json#L17-L31), “before he
was begotten” opens a series of alternatives. The catalog isolates the
first to record the Son’s prior absence. A reader might supply the Father
as the agent of the passive, but the clause leaves him unnamed. To see
why that choice matters, let the Reader take only the grant from §4,
then add the claim from [§3](../../sources/catalog.json#L2-L16) that the
Son came to be before the ages.

```plaintext
Reader + priorabsence(word)
Defender uses 325
Reader ? beforeages(word)             # OPEN
Reader ? begotten(word,father)        # OPEN
Defender ? begotten(word,father)      # SUPPORTED
Reader&Defender ? begotten(word,father) # SUPPORTED
Reader + beforeages(word)
Reader ? beforeages(word)             # SUPPORTED
Reader ? begotten(word,father)        # OPEN
```

The two consecutive affirmations come from the same source. Nicaea’s
[Profession §1](../../sources/01-nicaea/case.json) already names the
Father, so pooling would give the same answer even if the Reader supplied
him as the implied agent. Only the separate question exposes the choice.
Adding §3 settles priority without settling agency.

For [Arius alone](../../tests/test_warrant_excerpt_arius_before.py),
neither affirmation follows by rule. With only §4 indexed, the wider
mapping supplies both at one locator, *Church History* I.4, close of
letter. Recovering both therefore costs one additional passage, just
as recovering either does. With both excerpts indexed, only the
attribution to the Father still requires that passage.

## Can the Spirit clause answer a question about the Son?

In the [Constantinople dialogue](../../sources/03-constantinople/dialogue.txt),
only after admitting the synodal letter of 382 does the reader ask
whether the Word shares the Father’s essence. The answer is yes. Yet the
[proof of answer 22](../../agda/Sessions.agda#L345-L352) cites the
article on the Son in the Exposition of the 150 (`381`). A reader who
keeps only the [indexed Spirit clause](../../sources/catalog.json#L79-L94)
of that creed can reproduce **all nine answers**. Where does this
reader find the affirmation about the Son?

The Greek excerpt begins *τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον*. The gloss
twice says “who”, taking the one who proceeds from the Father to be
the one worshipped with Father and Son. The parallel participles
suggest a common subject, but the excerpt never names the Spirit.
The [placement in the confession about the Spirit](../../sources/03-constantinople/README.md)
supplies that identification. A reader who accepts the parallelism
but wants to see the antecedent before naming the subject would have
to suspend **both** attributions. The first and third questions would
then go from SUPPORTED to OPEN.

Even with the subject settled, a reader might hear “from the Father”
as “from the Father alone”. The Son is named in the worship clause.
Whether his absence from the procession clause excludes him depends
on whether the writer means to give an exhaustive account of origin.
An explicit exclusion in the surrounding confession would support
that stronger reading. In a [separate trial](../../tests/test_warrant_excerpt_constantinople_spirit.py)
we add sole origin to the two grants. Under the [editor’s rules](../../casaubon/corpus.py#L78-L89)
it yields denials of procession from the Son and of joint origin,
while the creation of the Spirit remains OPEN. Neither denial follows
from the indexed wording on the catalog reading.

Returning to the two grants alone, we lose every claim in the
[Son article](../../sources/03-constantinople/case.json) about the Word’s
generation by the Father, existence before the ages, divinity and
shared essence, as well as the explicit denial that he was created.
Only shared essence comes up among the nine questions. To see what
the letter contributes, ask that question on either side of its
introduction. Here the reader A starts with just the excerpt.

```plaintext
use none
A + proceeds(spirit,father)
A + coworship(spirit)
A ? sameessence(word,father)  # OPEN
A uses 382
A ? sameessence(word,father)  # SUPPORTED
```

With the whole mapping of `381`, the reader can already answer yes
before adding the letter. No rule concludes shared essence, so the excerpt
reader owes the answer entirely to the confession of the Trinity in
the [letter to the western bishops](../../sources/03-constantinople/case.json) (`382`),
which suffices on its own.
Remove the letter from both versions of the original dialogue and
**only this question separates them**. As in the example of Arius,
[agreement with one partner](theory.md#the-smallest-report-for-arbitrary-pooling)
can conceal a difference visible when each witness speaks alone.

## How often do the excerpts preserve a witness’s distinctions?

For the comparison below each of the 22 fragments receives exactly
the union of the direct grants linked to its key across the 24 catalog
entries. An unrepresented key receives nothing. No other witness can
supply its premises. After inference the 32 linked grants out of 114
retain 47 of 177 signed conclusions, counting each sign once per key.
An explicit denial counts as a sign in its own right. Of 704 questions
about readings, 632 keep their answers. That figure includes unchanged
silences and counts both orientations of each of 16 phrase and sense
combinations at each key. Asking the negative reverses the roles of
the signs, so it adds no new test of equality.

Among the seven phrases there are eleven unordered pairs of rival
readings, counting “one nature” and “one incarnate nature” separately.
The excerpts distinguish **nine of eleven** somewhere, but preserve
only **14 of 41** instances of a witness distinguishing a pair. They
introduce no new ones. The two losses across the whole collection are
“one will” and “two wills”. Neither [Constantinople III nor Cairo](../../sources/07-wills/README.md)
has a linked excerpt.

Restoring just `count(naturalwills,two)` from the Exposition on natural
volitions at `681` answers both questions on the natural reading while
leaving both personal counts open. Among the other 81 omitted grants,
only the same count at `2014` and `count(personalwills,one)` there
each suffice on their own. The last reverses which reading
receives an answer. Restoring either count alone from Cairo §8, p. 5
would therefore suffice to distinguish the readings while obscuring
the agreement’s attribution of **both** counts. The [withdrawal
study](fragile-readings.md) keeps them together when it removes whole
passages. Here the unit of restoration is one document and grant.

## When can the answer change without changing the distinction?

At a single witness, readings of a phrase fall into groups according
to their full verdict. Since none of the full fragments yields both
signs of a claim, restricting the premises can only leave a verdict
intact or turn it into OPEN. If any answers change, the grouping
survives exactly when **one whole group changes to OPEN and no
reading was already OPEN**.

Indeed, losing only part of a group splits a tie. Losing two groups,
or one alongside an existing OPEN, merges different answers. Conversely,
moving one whole group to an unused OPEN changes only its label.
This argument uses monotonicity of signed inference and would fail
if BOTH could shrink to either single sign. It explains why Chalcedon
can lose the affirmation, yet the count at `681` cannot disappear
without losing the distinction about will.

There is a further hazard in restoring evidence piecemeal. At
[Constantinople II, anathemas 7–8](../../sources/06-one-nature/case.json)
(`553`), restoring only `!fusion` separates fusion from exactly one
nature. Restoring `count(natures,two)` as well makes both OPPOSED
again. Adding a witness preserves earlier distinctions. Adding a
premise within a witness need not.

## What would restore the record?

The first cost below requires exactly the original ties and differences
at each key. The second requires the original verdict of every reading.
Trials count subsets of missing grants occurring in proofs of either
sign of a reading. The other fifteen keys each require one trial with
no additions.

| Key | Trials | Linked differences | Full differences | Grants for differences | Grants for verdicts |
| --- | ---: | ---: | ---: | ---: | ---: |
| 362 | 4 | 0 | 2 | 1 | 2 |
| 382 | 4 | 0 | 2 | 1 | 2 |
| 431 | 8 | 0 | 1 | 1 | 3 |
| 451 | 4 | 4 | 5 | 1 | 2 |
| 553 | 128 | 0 | 7 | 4 | 7 |
| 681 | 4 | 0 | 6 | 2 | 2 |
| 2014 | 32 | 0 | 8 | 4 | 5 |

Chalcedon needs one addition even though all its distinctions about
nature survive. The missing difference concerns suffering. The
Definition’s exclusions supply `!suffered(word,divine)`, leaving
suffering in the flesh open. Recovering the verdict on union costs
the second grant. At Cairo the extra grant instead restores whichever
count of will the cheaper record omitted.

Since choices at different keys are independent, every local minimum
is a lower bound on that key’s contribution and the local solutions
can be combined. **Fourteen grants** suffice in sixteen minimum ways
to recover the comparisons. The choice between the two counts at
Cairo has three counterparts. At [Alexandria](../../sources/02-hypostasis/case.json)
(`362`), in the [synodal letter](../../sources/03-constantinople/case.json)
(`382`) and at `553`, either one essence or three hypostases suffices to
distinguish the readings of both hypostasis phrases. These four
independent choices disappear when the answers themselves matter.
**Twenty-three grants** are then needed in a unique minimum.

The [test](../../tests/test_inquiry_catalog_sufficiency.py) follows
every possible last rule back to direct premises, including alternative
proofs of direct grants. Any proof after restoration is also a proof
in the full mapping, so an omitted grant outside these leaves cannot
help. Forward inference checks all 199 local subsets through the last
subset at each key, with no early cutoff. These are calculations on
the registered rules and hypothetical restrictions of the mappings.
The [Agda certificates](../../agda/README.md) cover their emitted
contexts. They do not certify these replacements or settle how to read
the four adverbs.

```sh
python3.12 -B -m unittest tests.test_inquiry_catalog_sufficiency
python3.12 -B -m unittest tests.test_warrant_coverage
```
