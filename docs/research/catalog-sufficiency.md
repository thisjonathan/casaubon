# Can the excerpts preserve a distinction while losing its grounds?

Chalcedon’s final confession describes Christ *ἐν δύο φύσεσιν*,
“in two natures” in the [catalog gloss](../../sources/catalog.json#L156-L174).
Four adverbs follow. If we say that the natures are neither confused
nor divided, have we already said that they are united?

Consider three ways of hearing “one nature”. The speaker might mean
that divinity and humanity are united without fusion or division,
that they fuse, or simply that the number of natures is one.
**The excerpt singles out the first reading even when it gives us
too little to affirm it.**

Compare the claims an editor takes directly from the quotation with
those drawn from the [wider reading of the Definition](../../sources/05-chalcedon/case.json).
Casaubon calls each such claim a grant. The catalog entry
`chalcedon-natures` links the numeral to an exact count and the adverbs
to separate denials of fusion, change, division and separation.
The wider reading of Chalcedon (document key `451`) also grants
`union`. Under the [rules of the calculus](../../casaubon/corpus.py),
that affirmation together with the denials `!fusion` and `!divided`
establishes qualified union (`united`).

| Evidence at 451 | Qualified union | Fusion | Exactly one nature |
| --- | --- | --- | --- |
| Final confession and exclusions | SUPPORTED | OPPOSED | OPPOSED |
| Excerpt links alone | OPEN | OPPOSED | OPPOSED |

Imagine being told only which readings get the same answer. Fusion
and the numerical reading go together in both rows, since the adverb
excludes fusion and a count of two rules out one. Qualified union
stands apart in both. From that grouping alone we could never tell
whether the reader found grounds to affirm union or had to leave
the question unanswered. OPEN means that neither affirmation nor
denial follows from the selected evidence under these rules.

A reader who takes the qualifications themselves to affirm union
could restore the first answer without changing a single comparison.
The Greek here follows the local transcription of the [Early Church Texts
edition](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml).
For the wider passages we rely on the repository’s mappings and
notes, including its account of the linked council translation.

## Whose passage supplies the union?

The last word of the extract, *γνωριζόμενον* (“recognized”), suggests
another reading. If *ἀσυγχύτως* tells us to distinguish the natures
when acknowledging Christ, why take it to exclude fusion in the
union itself? On the catalog reading, we can recognize the natures
as distinct precisely because each retains its properties. The
[source note](../../sources/05-chalcedon/README.md) takes the wider
confession of one Son to supply the union.

To decide how much the extract warrants, we would need to see how
the Greek identifies the one recognized, how the adverbs attach to
the participle and how the construction leads into the clauses on
preserving each nature’s properties. If the council invokes those
properties to exclude confusion, its instruction about recognition
also tells us something about its object. If identifying the one
recognized already commits the speaker to union, even the short
extract supplies the affirmation missing from its five catalog links.

Where could a reader find the missing affirmation? Suppose we keep
the five links and can also consult [Constantinople II](../../sources/06-one-nature/case.json)
(`553`). No excerpt links to that council, and no rule concludes
`union`, so we need a passage that grants it directly. We count
one addition whenever we take all the grants assigned to one
passage in one document, even if we already have part of it.

Two passages qualify. Completing **451, Definition, final confession**
gives us the entire argument for `united` at Chalcedon. If we choose
**553, Anathemas 4–5**, we get union and a denial of division. We
can still prove `united` for the same price by borrowing the denial
of fusion from Chalcedon’s excerpt.

In the [dialogue about one incarnate nature](../../sources/06-one-nature/dialogue.txt#L5),
A has only `553`. On the union reading, [A’s proof](../../agda/Sessions.agda#L691-L712)
costs **two** passages because all three premises must come from
that council. Anathemas 4–5 supply two and Anathemas 7–8 exclude fusion.
The tie explains how to complete a pooled argument. It gives no reason
to assign the later council’s premise to the earlier excerpt.

Pooling Chalcedon’s excerpt with [Vincent of Lérins](../../sources/catalog.json#L286-L301)
costs nothing. In *Commonitorium* XIV (`Vincent14`), the catalog
takes *uniendo se homini* to warrant union and *non confundendo*
to exclude confusion. Vincent’s excerpt supplies the union missing
from Chalcedon’s, which in turn supplies the denial of division
missing from Vincent’s. Each leaves qualified union OPEN. Together
they prove it.

By the [theorem on selections](theory.md#one-theorem-about-all-selections),
whenever pooling whole registered documents proves a claim, some
document in the pool already proves it alone. The excerpts show
where the theorem’s condition fails after shortening. Every premise
of the rule has a supplier and neither excerpt proves its conclusion.

The [crosswalk calculation](../../casaubon/crosswalk.py) is an instance
of [minimal passage requirements](../provenance/README.md#find-minimal-passage-and-rule-requirements).
A linked premise costs nothing. For each further premise we record
the passage that supplies it. Combining the lists at each inference
counts a passage used twice only once. We can drop a list if another
proof needs only a subset of its passages, since adding the same
passages to both preserves that advantage or produces a tie. When
each list contains something the other lacks, we keep both until
we can compare the costs of the complete arguments.
An [independent forward check](../../tests/test_warrant_coverage.py)
tried all 256 subsets of the eight locators at `451` and `553` and
found the same two minima for both `union` and `united`.

## Which citations survive disagreement about recognition?

The tie depends on a denial that a reader of *γνωριζόμενον* might
withhold. Suppose one reader accepts all five links, another keeps
only the count of two natures and a third accepts none. Withholding
a denial gives no support to its opposite. Which **one selection
of wider passages** lets all three establish qualified union, even
if they use different arguments?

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

Here whatever works for the reader with no links works for the
other two. The [crosswalk search](../../casaubon/crosswalk.py) also
covers readers who each accept something the other withholds.
By the [minimal support argument](theory.md#can-we-still-tell-whether-the-witnesses-share-a-proof-of-the-title),
within any successful selection we can find, for each reader and
each requested affirmation or denial, a set of passages from which
none can be spared. Combining those sets stays within the selection.
Conversely, any such combination works because adding passages
preserves each reader’s proof. We count each passage in each document
once and choose the shortest lists **after** combining them.
We still need to know which citation each reader accepts.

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

Since the adverb occurs in the confession, both editors can already
cite Chalcedon. They disagree over how much of its wording they
need. The [note on Anathemas 7–8](../../sources/06-one-nature/README.md)
connects the exclusion to the danger of making a compound substance
of divinity and humanity. Agreeing on that citation would still
leave open whether Chalcedon’s adverb alone excludes such a compound.
The difference between citing a conclusion and supplying grounds
for it arises again when the later council names Mary.

## When can a reader leave out the explicit title?

At [Constantinople II](https://www.papalencyclicals.net/councils/ecum05.htm)
the council defends the title *Theotokos*, Mother of God, in Anathema 6.
A reader seeking the title alone can stop there. A reader who also
wants to establish that Mary bore the Word in his humanity has a
choice. In the [mapping of the six passages at `553`](../../sources/06-one-nature/case.json)
only Anathemas 2–3 supply that birth. We can add Anathema 6 for the
title or Anathema 10 for the Word’s divinity. Either way we need
two passages, since in the second pair the editor’s [rule `title`](../../casaubon/corpus.py#L76-L77)
lets us call Mary Mother of God because the person she bore according
to his humanity is divine.

If we also ask for the Word’s divinity, only Anathema 10 supplies
it. **Anathemas 2–3 and 10 together yield all three conclusions.**
Choosing the shortest proof of each separately would send us to
Anathema 6 for a title we can now infer. Since neither route to the
title includes the other, we keep both until we know which other
passages we need. Forward inference over all 64 subsets of the six
passages [confirmed both results](../../tests/test_warrant_coverage.py).

Two readers can also use the same selection differently. Suppose
one withholds the direct title at Anathema 6 while the other withholds
divinity at Anathema 10. We need all three passages to satisfy both,
though neither uses all three. If the second reader accepts divinity,
the indirect pair suffices for both. Keeping only that reader’s
shortest route would still charge us for Anathema 6.

Inferring the title still leaves us short of a citation for the
council’s **defence** of it. Even at Anathema 6 the mapping records
only the title. An explicit appeal there to the birth and divinity
of the one born would support attributing the editor’s reasoning
to the council.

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
difference in attribution. Only the first selection includes the
later council’s direct grant of the title in this mapping.
Without Chalcedon the first reader needs both Anathemas 2–3 and
Anathema 10, while the second still needs Anathema 6. The later
council alone can satisfy everyone, but it takes a third passage.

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
In all 112 selections where each reader could reach the title, some
pair shared direct premises sufficient for it. One argument for
that pair and another for the remaining reader therefore cover
every selection that works with unrestricted choice.

One might read the confession’s identification of the Son as itself
attributing the birth to the Word. The wording that governs the birth
clause, especially the subject to which it attaches the qualification
about humanity, would bear on that reading. Recording the Word’s
birth directly at `451` would let all three start with that premise
and divinity there, even with the three omissions in force. The
confession alone would then suffice. We would still need evidence from
Constantinople to say whether that council used the title. Here it
matters whether we count only the passage that defends it.

## What can Gregory and the council prove on the same grounds?

In its [second anathema](https://www.papalencyclicals.net/councils/ecum05.htm)
Constantinople II calls Mary Mother of God while recounting the
Word’s human birth. In Anathema 6 it gives reasons for calling her
that. An editor looking for a defence of the title has good reason
to index only the sixth, as the registered mapping does. A reader
collecting uses of *Theotokos* can also cite the second.

Suppose we have just the council’s passage on the birth (Anathemas
2–3) and a passage from Gregory of Nazianzus. In the [mapping of Letter 101](../../sources/12-gregory/case.json),
“Ep. CI, attribution of the passion and the Marian title” gives Mary
the title directly. If we **pool** the passages, Gregory’s testimony
alone settles the question. To cite **common grounds** we must start
from claims each witness grants. Count the name the council gives
Mary in passing and we can point to the title in both passages.
Require the defence in Anathema 6 and only Gregory supplies the
title in our selection.

Even adding Anathema 10 would give only the council a route from
birth and divinity to the title. Neither premise occurs anywhere
in Gregory’s mapping. The only argument the witnesses can share
for the title is the direct attribution itself.

Starting again with the catalog excerpts, we have Gregory’s claims
about suffering but lack his title. Of the eight passages we can
add, two complete the letter (`Gregory101`) and six come from the
council (`553`). On the registered reading, **one addition** suffices
for a pooled proof, either Gregory’s passage on the title or Anathema 6.
A shared proof needs **both**. Across all 256 selections,
[forward inference](../../tests/test_warrant_coverage.py) gives the
title in 208 pooled selections. Exactly 64 contain both attributions,
since each of the other six passages can be included or left out.

Counting the earlier occurrence as a grant raises the shared count
**from 64 to 96** across the same [256 selections](../../tests/test_occurrences.py).
The extra selections all include Gregory’s title and Anathemas 2–3
but omit Anathema 6. The pooled count rises **from 208 to 224**.
Here the earlier occurrence helps only when Gregory’s title and
Anathema 6 are both missing and we lack Anathema 10, which would
let us infer the title from the birth and the Word’s divinity.

**The whole documents give the same answers under either reading.**
With Anathema 6 always present, a second occurrence adds a place
to cite the title while leaving the council’s direct claims and
everything that follows from them intact.

This is the [common support criterion](theory.md#can-we-still-tell-whether-the-witnesses-share-a-proof-of-the-title)
applied to passage costs. For each minimal set of premises sufficient
for a conclusion, every witness must supply every premise. If one
is missing even from a witness’s full mapping, that route fails.
Otherwise we choose among [occurrences](../registry/README.md#when-one-claim-occurs-twice)
at each witness for the premises still missing from its excerpts.
Every successful selection contains such a route. Combining the
citations and counting each passage once gives all the
[minimum additions](../../casaubon/crosswalk.py) when we take the
shortest lists.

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

The [coverage audit](../coverage/README.md) counts direct links.
The [closure comparison](../../casaubon/coverage.py) tracks what follows
from them. To know whether the collection still distinguishes two
readings, the [witness theorem](observations.md) tells us to ask
whether any one witness gives them different answers. To recover
**who makes each distinction**, we must ask each witness separately.

Nicaea shows why the same care is needed on Arius’s side of the dispute.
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

Nicaea’s [Profession §1](../../sources/01-nicaea/case.json) names the
Father. That explains both the Defender’s answer and the pooled
answer on the next line. Only the separate question reveals whether
the Reader supplied an agent for Arius’s passive. Adding §3 settles
priority without settling agency.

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

To keep the letter of 382 from answering for the creed of 381,
we give each of the 22 fragments only the grants linked to it
across the 24 catalog entries. A fragment with no links starts
empty. The 32 linked grants out of 114 retain 47 of 177 conclusions
after inference, counting each affirmation or denial once per document.

Yet 632 of 704 questions keep their answers. Many were already OPEN.
We also ask each of 16 phrase and sense combinations both ways at
each document. Asking about the denial reverses the roles of the
two signs, so it adds no new test of equality.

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

At Chalcedon, qualified union had the only SUPPORTED verdict among
the three readings. When it became OPEN, it still stood alone.
At `681` the personal reading of “one will” was already OPEN. Losing
the count of natural wills makes the two readings indistinguishable.

The same test works for any phrase at a single witness here. Group
the readings that receive the same verdict. Removing premises cannot
create a proof, and none of the full fragments yields both signs of
a claim. So a changed verdict can only become OPEN. The grouping
survives a change exactly when **one whole group changes to OPEN
and no reading was already OPEN**.

Losing only part of a group splits a tie. Losing two groups, or one
alongside an existing OPEN, merges different answers. Moving one
whole group to an unused OPEN changes only its label. This argument
would fail if BOTH could shrink to either single sign.

There is a further hazard in restoring evidence piecemeal. At
[Constantinople II, anathemas 7–8](../../sources/06-one-nature/case.json)
(`553`), restoring only `!fusion` separates fusion from exactly one
nature. Restoring `count(natures,two)` as well makes both OPPOSED
again. Adding a witness preserves earlier distinctions. Adding a
premise within a witness need not.

## What would restore the record?

The last two columns give separate minimum costs. One restores
every tie and difference at each document. The other restores
each reading’s verdict. Trials count subsets of missing grants
that occur in proofs of either sign of a reading. The fifteen
unlisted keys each require one trial with no additions.

| Key | Trials | Linked differences | Full differences | Grants for differences | Grants for verdicts |
| --- | ---: | ---: | ---: | ---: | ---: |
| 362 | 4 | 0 | 2 | 1 | 2 |
| 382 | 4 | 0 | 2 | 1 | 2 |
| 431 | 8 | 0 | 1 | 1 | 3 |
| 451 | 4 | 4 | 5 | 1 | 2 |
| 553 | 128 | 0 | 7 | 4 | 7 |
| 681 | 4 | 0 | 6 | 2 | 2 |
| 2014 | 32 | 0 | 8 | 4 | 5 |

At Chalcedon (`451`) the one lost distinction concerns suffering.
The Definition’s exclusions deny that the Word suffered in his
divinity (`!suffered(word,divine)`) while leaving suffering in the
flesh open. Restoring that denial recovers all five distinctions.
Only when we ask what the council affirms about union do we need
the second grant. At Cairo the extra grant restores whichever count
of will the cheaper record omitted.

Each document needs at least its own minimum, and since no witness
borrows from another we can combine those minima freely.
**Fourteen grants** suffice in sixteen ways to recover the comparisons.
The choice between the two counts at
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
