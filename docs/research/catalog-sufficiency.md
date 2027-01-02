# Can the excerpts preserve a distinction while losing its grounds?

Chalcedon’s final confession describes Christ *ἐν δύο φύσεσιν*,
“in two natures” in the [catalog gloss](../../sources/catalog.json#L156-L174).
Four adverbs follow. If we say that the natures are neither confused
nor divided, have we already said that they are united?

Could a speaker who says “one nature” agree with Chalcedon?
The speaker might mean that divinity and humanity are united
without fusion or division, that they fuse, or simply that the
number of natures is one.
On the catalog reading, the first adverb excludes fusion and the
count of two rules out exactly one. To accept the first reading
by elimination we would have to assume that the council must
endorse one of the three.

What the first reading adds to the denials of fusion and division
is the affirmation of union. The editor finds it in the wider
confession of one Son.

Casaubon calls each claim an editor takes directly from a passage
a grant. The catalog entry `chalcedon-natures` supplies five grants.
The numeral fixes the count, and the adverbs separately exclude
fusion, change, division, and separation. The [wider reading of the Definition](../../sources/05-chalcedon/case.json)
(document key `451`) also grants `union`. Under the [rules of the calculus](../../casaubon/corpus.py),
that affirmation together with the denials `!fusion` and `!divided`
establishes qualified union (`united`).

| Evidence at 451 | Qualified union | Fusion | Exactly one nature |
| --- | --- | --- | --- |
| Final confession and exclusions | SUPPORTED | OPPOSED | OPPOSED |
| Excerpt links alone | OPEN | OPPOSED | OPPOSED |

In both rows fusion and the numerical reading receive the same
answer, and qualified union stands alone. **A record of those ties
and differences would hide the loss of the argument.** With the
five grants alone, qualified union is OPEN because neither affirmation
nor denial follows. A reader who takes the qualifications themselves
to affirm union could restore the first verdict without changing
the grouping.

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
the participle, and how the construction leads into the clauses on
preserving each nature’s properties. If the council invokes those
properties to exclude confusion, its instruction about recognition
also tells us something about its object. If identifying the one
recognized already commits the speaker to union, even the short
extract supplies the affirmation missing from its five catalog links.

Suppose we keep the five catalog links and look beyond the excerpt
for the affirmation of union. We can draw on the rest of Chalcedon
and on [Constantinople II](../../sources/06-one-nature/case.json)
(`553`), for which we have no catalog excerpt. Since no rule concludes
`union`, we need a passage that grants it directly. We count one
addition whenever we take all the grants assigned to one passage
in one document, even if we already have part of it.

Two passages qualify. Completing **451, Definition, final confession**
gives us the entire argument for `united` at Chalcedon. If we choose
**553, Anathemas 4–5**, we get union and a denial of division. We
can still prove `united` for the same price by borrowing the denial
of fusion from Chalcedon’s excerpt.

In the [dialogue about one incarnate nature](../../sources/06-one-nature/dialogue.txt#L5),
A has only `553`. On the union reading, [A’s proof](../../agda/Sessions.agda#L691-L712)
costs **two** passages because all three premises must come from
that council. Anathemas 4–5 supply two and Anathemas 7–8 exclude fusion.
The two additions tie only when we can draw on both councils.
Borrowing a premise from the later council gives us no reason
to attribute it to the earlier excerpt.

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
only the count of two natures, and a third accepts none. Withholding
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

Now suppose two readers seek **only the title**. Which passages
must we put before them so that each can establish it? The first
withholds the direct title at Anathema 6 and so needs Anathemas
2–3 and 10 to infer it. The second withholds the Word’s divinity
at Anathema 10 and so must cite Anathema 6. Between them they need
all three passages.

If the second reader accepts the Word’s divinity at Anathema 10,
both can use the first reader’s pair. Keeping only the second
reader’s shortest proof would still send us to Anathema 6.

Could we cite Anathemas 2–3 and 10 as the council’s **defence** of
the title? We have supplied the step from birth and divinity to the
title ourselves. Even at Anathema 6 the mapping records only the
title. An explicit appeal there to the birth and divinity of the
one born would support attributing the editor’s reasoning to the
council.

## Can every pair share an argument that the three lack together?

[Chalcedon’s Definition](https://www.papalencyclicals.net/councils/ecum04.htm)
gives the editor a third way to reach the title. On the registered
reading of the [final confession at `451`](../../sources/05-chalcedon/case.json),
Mary bore the child according to his humanity. Since the child is
the same person as the Word, the [rule `birth`](../../casaubon/corpus.py#L68-L69) attributes
that human birth to the Word. The confession also supplies his
divinity, so `title` applies. At `553` we can make the same last
inference using Anathemas 2–3 and 10. There we take the Word’s
human birth directly from Anathemas 2–3.

Two readers share an argument here if they can start from the same
**direct premises**. Once we drop any premise we can spare, these
three routes exhaust the possibilities. Only `title` yields the
title by inference, and only `birth` yields the Word’s human birth
by inference. Taking divinity from the confession or Anathema 10
makes no difference to this count.

Suppose now that three editors can each draw on both councils. Each
suspends just one attribution in the wider mappings, leaving the
excerpt links intact. The first withholds the title at Anathema 6,
the second the Word’s human birth at Anathemas 2–3, and the third the
child’s human birth in the confession. None denies the claim in question.

The first two editors can still start with the child’s birth at
Chalcedon. The first and third can start with the Word’s birth at
Constantinople II, while the second and third can cite the title
itself. **Every pair shares grounds, but each argument loses one
reader.** Even with all eight passages before them, the three
cannot agree on where to begin.

If we allow two arguments, **two passages suffice in exactly two ways**.
Chalcedon gives the first two readers the argument from the child.
The third can either cite Anathema 6 or combine the Word’s birth
in Anathemas 2–3 with his divinity at Chalcedon. Only the first
choice lets us cite the later council directly for the title on
this mapping. Without Chalcedon the first reader needs Anathemas
2–3 and 10, while the second still needs Anathema 6. The later
council alone can satisfy everyone at the cost of a third passage.

No selection forces the three readers to use three arguments. An
[independent check](../../tests/test_warrant_coverage.py) tried all
256 selections of the eight passages. In each of the 112 where all
three could establish the title, a pair could do so on the same
direct premises, leaving just one reader to argue separately.

The [common support criterion](theory.md#a-criterion-for-a-fixed-selection)
applies to any finite family of readers under fixed rules. For a
given selection, list beside each minimal argument everyone who
grants all its premises directly. **At most $k$ arguments suffice
exactly when at most $k$ lists cover everyone.** Anyone on a
list can use its argument, and anyone who uses that argument must
appear on its list. One list covering everyone gives
a proof on common grounds. With as many arguments as readers, each
need only reach the conclusion independently.

Requiring agreement on citations changes who appears on each list.
Recall the two editors who exclude fusion at Chalcedon. One cites
*ἀσυγχύτως* alone, the other the confession as a whole. Setting
citations aside before comparing premises gives them a common
denial. Comparing **each premise together with its citation** first
eliminates both attributions of that denial. We can then set the
citations aside and apply the rules to what remains.

For this stricter test, each way of assigning a source to every
affirmation or denial gets its own list of readers who accept all
those citations. A source is a catalog excerpt ID or a document key
with a wider passage locator. The [search](../../casaubon/crosswalk.py)
counts arguments by premises alone unless `preserve_suppliers=True`
requests these complete assignments. Neither convention changes
what an individual reader can prove.

Under either convention we can discard a choice if another uses
a subset of its passages and a subset of its arguments. Adding
the requirements of further readers preserves both inclusions.
We then keep the shortest passage lists within the argument limit.

What would let all three editors start with the Word’s birth?
The second editor withholds that premise at Constantinople II
but can still infer it at Chalcedon. The third withholds the child’s
birth, the starting point of that inference. If Chalcedon’s
qualification about humanity attaches to the Son identified as
the Word, a reader might take the confession to attribute the
birth directly to the Word. Recording that birth at `451` would
give all three both premises of `title` in the confession alone,
even with their omissions in force.

## What can Gregory and the council prove on the same grounds?

An editor could take the Word’s birth from Constantinople II and
his divinity from Chalcedon. To establish Mary’s title on grounds
that Constantinople II shares with Gregory of Nazianzus, we need
each witness to supply every direct premise of the argument.
Can we still leave out Anathema 6?

In the local excerpt from Constantinople II’s
[second anathema](https://www.papalencyclicals.net/councils/ecum05.htm),
the council calls Mary *mother of God and ever-virgin* while
recounting the Word’s human birth. According to the local account,
Anathema 6 explains why the title applies. The registered mapping
grants *Theotokos* directly only there. A reader collecting uses
of the title has reason to mark the earlier passage too.

The catalog has no excerpt from the council (`553`). We keep the
links for both excerpts from Gregory’s Letter 101 (`Gregory101`).
One contrasts the capacity to suffer in the flesh with impassibility
in divinity. The other gives Gregory’s maxim about healing. Neither
has a link to Mary’s title. We can add any of six council passages
and two from the [wider mapping of Letter 101](../../sources/12-gregory/case.json).

Suppose we choose Anathemas 2–3 and Gregory’s
“Ep. CI, attribution of the passion and the Marian title”.
On the registered reading Gregory alone supplies the title in this
selection. Adding Anathema 10 gives us the Word’s divinity to go
with his human birth from Mary in Anathemas 2–3. We can now establish
the title from the council independently of Gregory.

For **common grounds** we first keep only the premises both witnesses
grant directly, then ask what follows. Even the full mapping of
Gregory’s letter supplies neither the Word’s birth nor his divinity.
The only argument the two can share for the title starts with the
title itself.

If we **pool** the evidence, **one addition** to the excerpts suffices,
either Gregory’s passage on the title or Anathema 6. A shared proof needs
**both**. Of the [208 selections with a pooled proof](../../tests/test_warrant_coverage.py),
exactly 64 contain both passages, since each of the other six can
be included or left out.

Counting the use in Anathema 2 as a direct grant raises the shared
count **from 64 to 96** across all [256 selections](../../tests/test_occurrences.py).
The additional selections all include Gregory’s title and Anathemas
2–3 but lack Anathema 6. That leaves five passages free to vary.
Anathema 10 is one of them because the earlier use of the title
already gives the two witnesses common grounds.

For a pooled proof the extra citation helps only **when Gregory’s
title is missing**, since his testimony alone would suffice.
Even then, Anathema 6 would supply the title directly and Anathema
10 would let us infer it from the birth in Anathemas 2–3. Only
selections with the birth and neither alternative gain a proof,
raising the pooled count **from 208 to 224**.

**The whole documents give the same answers under either reading.**
Anathema 6 is always present, so the earlier occurrence adds a place
to cite the title without changing the council’s direct claims or
their consequences. If we count the council’s use of the title in
passing, we can cite the birth passage alongside Gregory for the
title itself. For the council’s defence we still need Anathema 6.

The [common support criterion](theory.md#can-we-still-tell-whether-the-witnesses-share-a-proof-of-the-title)
tells us which gaps a further citation can fill. Every shared proof
rests on some minimal set of premises that all witnesses grant.
If even one witness lacks a premise in its full mapping, as Gregory
lacks the birth, that route fails. Otherwise, for each premise missing
from a witness’s excerpts, we can choose among its [occurrences](../registry/README.md#when-one-claim-occurs-twice)
in that witness. We combine the citations, count each passage once,
and keep the shortest lists to find all the [minimum additions](../../casaubon/crosswalk.py).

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
generation by the Father, existence before the ages, divinity, and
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

At Chalcedon (`451`) the excerpt leaves both readings of *God suffered*
OPEN. The editor takes the denial of divine suffering
(`!suffered(word,divine)`) from the Definition’s exclusions.
Restoring it breaks the tie because suffering in the flesh remains
OPEN. That one grant recovers all five distinctions. We need the
second to affirm qualified union, which already stood apart from
its rivals. At Cairo the extra grant restores whichever count of
will the cheaper record omitted.

Each document needs at least its own minimum, and since no witness
borrows from another we can combine those minima freely.
**Fourteen grants** suffice in sixteen ways to recover the comparisons.
The choice between the two counts at
Cairo has three counterparts. At [Alexandria](../../sources/02-hypostasis/case.json)
(`362`), in the [synodal letter](../../sources/03-constantinople/case.json)
(`382`), and at `553`, either one essence or three hypostases suffices to
distinguish the readings of both hypostasis phrases. These four
independent choices disappear when the answers themselves matter.
**Twenty-three grants** are then needed in a unique minimum.

The [check of the minimum restorations](../../tests/test_inquiry_catalog_sufficiency.py) follows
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
