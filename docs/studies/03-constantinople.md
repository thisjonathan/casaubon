# Constantinople · Does shared worship settle whether the Spirit is created?

Could a creature be worshipped together with Father and Son? If such
worship belongs only to the uncreated, the creed of 381 settles the
question simply by naming the company in which the Spirit is worshipped.
Much depends on that *if*. Where the local reading of the creed
expressly denies creation, the subject is the Son.

In Casaubon’s dialogue the claim that the Spirit is created,
`created(spirit)`, is initially `OPEN`. From the selected clauses and
rules we can establish neither the claim nor its denial. Yet when
the reader adds the next synod’s letter of 382, the answer becomes
`OPPOSED`. Has the letter supplied the missing premise about worship?

If the letter supplied only a reason to exclude creatures from such
worship, we would still need the creed to tell us that the Spirit
receives it. The letter as read here suffices on its own. The editorial
paraphrase of its confession already denies that the Spirit is created.

<a id="381--follow-the-two-clauses"></a>

## 381 · From whom? With whom?

The Son’s place in the Spirit clause matters here. The
[catalog record constantinople-spirit](../../sources/catalog.json#L79-L94)
attributes the creed to Constantinople I and locates the passage in the
**381 column, Spirit clause** of
[Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/).
According to the [case notes](../../sources/03-constantinople/README.md#L3-L5),
the edition prints the creed from the acts of Chalcedon. I give the
transcription and editorial gloss from the local catalog. The links
record provenance only. No external edition was consulted.

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**English gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

The comma divides two answers. Before it, ἐκ τοῦ πατρὸς names the
Father as the source of procession. Only after it, in σὺν πατρὶ καὶ υἱῷ,
do Father and Son appear together as those with whom the Spirit is
worshipped. The reading of
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
takes each answer as a premise in its own right. Casaubon calls a
premise accepted directly on the strength of a passage a grant.

In the first grant, `proceeds(spirit,father)`, the recipient comes first.
Reading “from the Father” as “from the Father alone” would add
`soleorigin(spirit,father)` and [exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Moving the Son across the comma into the list of sources would instead
give us `proceeds(spirit,word)`. The passage as mapped leaves both
exclusivity and procession from the Son open.

In the second grant, `coworship(spirit)`, the Spirit is the
[single person argument](../../casaubon/corpus.py#L24-L32) because
the predicate already specifies worship with Father and Son. It
leaves us to ask who could stand in that company.

None of the [rules](../../casaubon/corpus.py#L65-L105) takes us from
shared worship to a denial of creaturehood. A denial does appear under
[Exposition of the 150, Son](../../sources/03-constantinople/case.json#L8-L14).
In `!created(word)` the exclamation mark denies creation of the person
named inside the parentheses. That gives us a denial about the Word
where we need one about the Spirit.

<a id="382--locate-the-denial"></a>

## 382 · The subject of the denial

The [case notes and reading table](../../sources/03-constantinople/README.md#L3-L13)
treat the exposition of 381 and the next synod’s letter to Damasus
and the other western bishops as separate witnesses, although both
appear on the [same source page](https://www.papalencyclicals.net/councils/ecum02.htm).
Canon 1 helps situate the dispute, but naming a party there supplies
no rule for deciding what follows from the confession.

Under [Letter to the western bishops, confession of the Trinity](../../sources/03-constantinople/case.json#L21-L31),
the case reads the Spirit as belonging to the uncreated Trinity.
**The denial is explicit in the mapping** for `382`. As a direct grant,
`!created(spirit)` depends on neither the count of essences nor the
count of hypostases. The reading of the letter alone thus explains
the change in the dialogue. It opposes the claim that the Spirit is
created even as it leaves shared worship open.

How close can we come to the words of the denial? The
[Quicumque passage in study 13](13-procession.md#three-latin-excerpts)
lets us compare two grounds for the same signed grant. In
[quicumque-spirit](../../sources/catalog.json#L221-L237) (`Quicumque`,
Spirit clause following Filius a Patre solo), *nec creatus* applies
to *Spiritus Sanctus*. Here we can point to the denial in the Latin.
For `382` we have only the editorial paraphrase. The catalog supplies
no original-language excerpt from which to establish the letter’s
exact wording.

**Counterfactual.** If we assigned `!created(spirit)` to the Spirit
clause of 381, the first question about creation of the Spirit
would already receive `OPPOSED`. Adding the letter would then make
no difference to that verdict. A general rule
excluding creaturehood on grounds of shared worship would give the
same answers here, but it would also reach a speaker who accepted
worship as the sole premise. The distinction between reading a denial
in one passage and drawing it wherever a premise occurs is especially
clear in Gregory’s argument from procession.

## Where does Gregory’s inference begin?

In [Oration 31 §8, *De Spiritu Sancto*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744),
Gregory of Nazianzus challenges an interlocutor who allows nothing
between unbegotten and begotten. Where in that division would the
interlocutor put the Spirit who proceeds? Gregory appeals to the
Saviour’s words, then repeats the verb of procession as he draws
his conclusion.

> ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται· ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα·

My tentative local gloss is “who proceeds from the Father. Insofar as
he proceeds from there, he is no creature.” The [edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L786-L792)
identifies John 15:26. In the [local Greek verse](../../sources/_texts/john-wh.txt#L681)
the clause about procession leads into testimony. Gregory endorses
the clause and, with the second ὃ, begins his own argument. “From there”
points back to the Father. The source of procession gives Gregory
his reason to exclude creaturehood, whereas the next “insofar as”
answers a different objection. Since the Spirit is not begotten,
Gregory can exclude a second son too.

Where the Gospel quotation uses παρὰ with a finite verb, the creed
has ἐκ with a participle. The relation of origin is common to both.
Gregory’s emphasis on “from there” lends force to the reading that
procession from such a source excludes creation by its very meaning.
To make that inference available in every fragment granting
`proceeds(spirit,father)`, we would need an additional rule deriving
`!created(spirit)` from it.

The two synodal readings thus divide what Gregory holds together.
`381` gives his starting point and leaves his conclusion open, while
`382` gives his conclusion directly and leaves his starting point open.
The comparison locates the inference without settling its history.
Shared language cannot establish that the bishops borrowed Gregory’s
argument.

The [reader guide](../../sources/_texts/first1k/README.md) identifies the comparison text by the key
`oration-31`, which adds no grant. The dates in the [TEI header](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L54-L81)
belong to Arthur James Mason’s printed volume (1899) and the digital
publication (2014). Neither date belongs to the oration. The excerpt
follows the main text of Open Greek and Latin’s [First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)), with one line break
replaced by a space. The apparatus records that witness *f* omits
the repeated verb.

## Could the creed leave procession to inference?

Gregory argues **from** procession. Could an editor leave his starting
point for a reader of the creed to infer? The answer matters even
when two readers reach the same conclusion. To see what they can
each establish, we draw all the consequences of each text separately
and keep the affirmations and denials common to both. To find an
argument they can share, we begin with just the premises both grant
and ask what follows from those.

In the [mapping of 381](../../sources/03-constantinople/case.json#L4-L19)
the seven grants already exhaust the creed’s consequences. Withhold
any one and the remaining six yield just those six. This also settles
what happens with any shorter extract. If a missing grant followed
from the extract, the same proof would work with all six remaining
grants available. So for each withdrawal we need only distinguish
the witnesses that can establish the missing claim from those that
grant it directly.

Among the other 21 witnesses, the largest loss on both comparisons
comes from the Son article. Withhold the Word’s divinity, `god(word)`,
and we lose that agreement with seven witnesses, all of whom grant it
directly (`325`, `431`, `Nestorius`, `1994`, `451`, `553` and `681`).
The Spirit article reveals a difference that the larger loss conceals.
Withholding procession from the Father costs **four agreements in
conclusion but only two arguments from common premises**.

[John 15:26 and the Quicumque](../../sources/13-procession/README.md#three-readings)
(`John1526` and `Quicumque`) both grant procession from the Father
on the selected readings. [Florence](../../sources/09-florence/case.json)
(`1439`, *Laetentur caeli*, procession) and [Augustine](../../sources/13-procession/case.json)
(`Augustine5`, *De Trinitate* V.14.15) reach it by taking Father and
Son together as the Spirit’s origin. The [rule for joint origin](../../casaubon/corpus.py#L78-L79)
allows each to name the Father as a source. Since the creed never
grants joint origin, neither comparison with it had a common proof
to lose. Even the fourth agreement in conclusion depends on how
much of [Augustine’s argument](../../sources/catalog.json#L239-L252)
we accept as evidence. If we retain only the count in *unum principium*
and omit the identification of Father and Son together as that
principle, the rule has no premise from which to start.

Now suppose that ἐκ τοῦ πατρὸς means “from the Father **alone**.”
Keep that stronger premise in both versions of the creed and omit
the direct grant of procession from the second. An exclusive source
is a source, so [the reader can now infer procession](../../casaubon/corpus.py#L84-L89).
The two strengthened versions have identical consequences. All four
witnesses still agree with each version about the Father, yet the
same two shared arguments disappear. Neither John nor the Quicumque
grants the exclusivity on which the editor’s inference now depends.

The stronger reading illustrates [why equal conclusions can conceal
different premises](../research/theory.md#when-is-a-particular-comparison-safe).
Losing the two shared arguments alone cannot tell us whether the
editor lost the conclusion too.
The [comparison](../../tests/test_warrant_warrant_381.py) distinguishes
the readings by checking the creed’s own consequences. The price of
recovering procession in the trial is a denial of procession from the
Son, a point on which the registered creed is silent. To justify that
price we would need evidence that naming the Father here excludes
the Son. His appearance in the next clause tells us with whom the
Spirit receives worship. It leaves the force of “from” unsettled.
Even the exclusive reading gives us no rule against creaturehood,
so we still need the letter of 382 for the denial in the dialogue.

## Does shared worship establish unity of essence?

If the Spirit is uncreated and receives worship with the Father,
must the two share one divine essence? The letter of 382 now matters
for a second reason. Alongside the denial of creation its confession
supplies a count of one essence. We can see what turns on that count
by asking how far we would get if we took the denial from the
Quicumque instead.

Under the registered rules, every affirmation or denial we can
establish by pooling whole documents in this collection already
follows from one of them. The [theorem on pooling](../research/theory.md#one-theorem-about-all-selections)
explains why. For each rule we can find a premise such that every
document proving it already proves the conclusion.

The guide’s hypothetical [two-premise trial](../research/theory.md#a-rule-invisible-on-every-individual-document)
breaks this pattern. It allows shared worship and a denial of creation
together to establish `sameessence(spirit,father)` even when the two
premises come from different witnesses. Either denial will do.
**If we also require an explicit premise of unity, 381 and 382 still
suffice, but the pair of 381 and Quicumque needs a third witness.**
What that witness can tell us about the Spirit depends on whom we
think the count includes.

### Can one article of the creed sustain both comparisons?

The participle in `381` tells us that the Spirit receives worship
with Father and Son. It gives no count of essences. The Son clause
does speak of sameness of essence, but it relates the Word to the
Father. Substituting the Spirit for the Word would change the subject.
Nor does the [Latin Spirit clause](https://sourcebooks.fordham.edu/source/quicumque.asp)
in the [Quicumque mapping](../../sources/13-procession/case.json#L13-L22)
settle the count. Whether we read the two sources of procession
distributively or collectively, the denial of creation leaves the
number of essences undecided.

An editor citing 381 for its agreement with the letter of 382 on
shared essence must cite the article on the **Son**. For the agreement
with the Quicumque on procession from the Father, the citation shifts
to the article on the **Spirit**. Each comparison has a precise citation,
yet neither article can serve for both.
This is the simplest case of the [fixed selection criterion](../research/theory.md#a-criterion-for-a-fixed-selection).

The movement between articles matters because the letter and the
Quicumque themselves agree that the Spirit is uncreated. Follow the
agreements from the Son article through the letter and the Quicumque
and we arrive at the Spirit article. Treating the creed as one witness
closes that path into a circuit. For these three claims the
[merger argument](../research/agreement-topology.md#which-loops-survive-a-merger)
explains just what the editor contributes. The two ends are already
connected by the path, yet no other witness supplies both shared
essence and procession from the Father. Joining the articles therefore
adds one independent loop. Every premise along the path was available
before the editor joined them.

### What if we admit every question?

Across **all 65 reachable affirmations and denials**, that circuit
accounts for the only independent loop in the 22 documents’ agreement
on conclusions. We can also say exactly when a circuit of agreements
between passages reaches it. The editor must keep the two articles
of 381 together. Every other document may be divided along its
registered boundaries in any way.

The [check over the field of two elements](../../tests/test_passage_scale.py)
covers 259,840 groupings of 37 passages. Two observations do most
of the work. First, keep the two articles apart but join everything
else within each document. Removing the edge between the letter and
the *Quicumque* now cuts the only path between its endpoints. No
circuit can traverse that edge an odd number of times. Any finer
division maps into this picture, so it cannot supply the missing
circuit either.

Conversely, when the articles stay together, each pair of premises
needed at a corner of the triangle already occurs together there.
Even the rest of its own document cannot replace either premise
by inference. The circuit therefore survives when each group keeps
only its indispensable grounds. The edge from the letter to the
*Quicumque* belongs to no filled triangle even among all the document
conclusions, so the circuit still counts there.

The wider [Latin creed](https://sourcebooks.fordham.edu/source/quicumque.asp)
speaks of Father, Son and Spirit before saying *una est divinitas*.
Recording one divine essence preserves the loop. Recording specifically
that Father and Son share an essence fills it. Which of those claims
does the preceding list of names warrant? The calculation tells us
why the difference matters.

Whether the two creeds share a premise at all turns on how we read
the Latin *a Patre et Filio*.
Reading the complements separately gives both creeds the same premise
about the Father. Taking them together as a single grant of joint
origin puts the Quicumque alongside Florence and Augustine in the
[procession comparison](#could-the-creed-leave-procession-to-inference).
All four witnesses still agree with 381 in conclusion, but only John
now shares its premise. The circuit through the Quicumque survives
only when we compare conclusions.

The [passage comparison](../../tests/test_warrant_scope_381.py) thus
turns on how we read the Latin and how much of the Greek creed we
allow one citation to cover. Even on the distributive reading, tracing
the circuit gives us no reason to attribute Gregory’s argument from
procession to the bishops. To argue from shared worship to unity we
would likewise need evidence that a reader took the worship the Spirit
receives to reveal what the Spirit is.

### Can one passage of 382 speak for the letter?

The letter’s affirmation of the Son’s shared essence with the Father
and its attribution of a human mind to Christ each have four partners.
But a reader who already has the creed of 381 can recover only the
first from it. An editor shortening the letter for such a reader might
therefore omit the affirmation of shared essence. That would leave
the reader with the same conclusions while erasing the one premise
the two texts share.

Could the letter supply its own reason for that affirmation? A
[trial inference](../../tests/test_warrant_warrant_382.py) takes the count
of one essence as sufficient to identify the Father and Son as its
bearers. With that permission the shorter letter still shares a proof
with Alexandria in 362, which grants the count. Nicaea, Constantinople
in 381 and Chalcedon grant the relation directly and lack the count.
They lose the shared proof. The trial also assigns the relation to
Tertullian on the strength of a count alone. Requiring the count of
three hypostases as well spares us that last inference without
settling whose essence the letter counts.

For the circuit through the Quicumque we can narrow the citation of
`382` to its confession of the Trinity. The same passage relates the
Word to the Father by essence and denies that the Spirit is created.
It even supplies the count of one essence required by the stricter
trial. Why, then, would an editor ever need to cite the whole letter?

Consider what [Chalcedon](https://www.papalencyclicals.net/councils/ecum04.htm)
brings together in the [Definition, final confession](../../sources/05-chalcedon/case.json#L11-L25).
On the local reading, `451` affirms both that the Word shares the
Father’s essence and that he took humanity with a human mind.
The [mapping of 382](../../sources/03-constantinople/case.json#L25-L34)
assigns the first agreement to the confession alone and the second
to **Letter, full humanity** alone. Even with the same partner, the
two lists of eligible citations have no entry in common. This is the
[fixed selection criterion](../research/theory.md#a-criterion-for-a-fixed-selection)
with just one choice to keep fixed.

Allow the citation to change with the question and we recover every
individual proof available from the letter. Here we distinguish proofs
by their conclusion and the smallest sets of grants sufficient to
establish it. For each of the letter’s ten signed conclusions a single
grant suffices, and no minimal proof draws on both passages.
Across all 21 partners, replacing each passage name by `382` **after**
checking the premises gives exactly the shared proofs we find by
starting with the whole letter. What changes is which agreements
one citation can sustain at once.

To see the consequence, follow three agreements. From the confession
of `382` we reach `451` by the shared essence of Word and Father.
From `451` we reach Constantinople II (`553`) by the human mind, and
from `553` we return to the confession by the count of one essence.
The distinction between naming two who share an essence and counting
one essence matters here. The mapping gives Chalcedon only the former
and Constantinople II only the latter.

Three witnesses fill a triangle when all three share one proof for
any of these questions. With the passages separate, even combining
triangles from the entire collection cannot fill this circuit. Once
we cite the whole letter, **382–451–553** itself fills it. All three
now grant a human mind. The [merger theorem](../research/agreement-topology.md#which-loops-survive-a-merger)
explains the loss. Draw the same comparison with a point for each
premise and join premises that one witness supplies together. The
confession joins shared essence to the count, Chalcedon joins shared
essence to the mind, and Constantinople II joins the count to the
mind. Only the combined letter supplies all three. It fills this
second triangle without adding a single premise.

The result depends equally on how we cite `553`. In its
[six mapped passages](../../sources/06-one-nature/case.json#L7-L34),
Anathema 1 supplies the count and Anathemas 4–5 supply the mind.
If each citation must stay within one passage, the path from Chalcedon
arrives at a different passage from the one that leads back to the
confession. There is no loop to fill. The [comparison](../../tests/test_warrant_scope_382.py)
finds zero independent loops both before and after joining the letter,
where the whole council gave one and then zero. Joining just those
two passages of `553` restores the change.

Why allow the council a latitude we deny the letter? Holding the
[anathemas of 553](https://www.papalencyclicals.net/councils/ecum05.htm)
together lets us isolate the effect of changing the citation of `382`.
To defend that asymmetry as a practice of historical readers we would
want evidence that they cited Anathema 1 together with the clauses on
Christ’s humanity while taking the two parts of the letter separately.

A reader could equally take the letter as **one continuous confession**.
On that reading the bishops go on to describe the humanity assumed by
the very Word whose relation to the Father they have just confessed.
One citation then answers both questions from Chalcedon, and the
triangle is filled from the outset. The [case notes](../../sources/03-constantinople/README.md#L3-L13)
identify the subjects but give us no wording for the transition between
the two paragraphs. Does the letter expressly carry the identification
of the Word into its account of his humanity, or introduce a fresh
answer to a different objection? The former would favour reading across
the division, the latter citing each answer in its own setting. Even
an explicit link would leave us dependent on the humanity clause for
the human mind. Sharing the Father’s essence alone cannot establish it.

On the distributive reading of the Quicumque, the Spirit circuit
survives either way of citing `382`. The paragraph on humanity
contributes nothing to any of its three questions. Even when we pool
the confession with `381`, bringing the denial and the count together
with shared worship, the Spirit’s unity of essence with the Father
remains `OPEN` under the registered rules. Where might a reader find
grounds for taking the worship described in the creed as evidence of
the Spirit’s divinity?

### From receiving worship to deserving it

For Gregory the question is whether the Spirit deserves worship. In
[Oration 31 §28](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2562-L2574)
he names Father, Son and Spirit as God and professes *θεότητα μίαν*
(tentatively, “one Godhead”), undivided even in essence. After an
appeal to baptism he asks *εἰ δὲ προσκυνητόν, πῶς οὐ σεπτόν;* (my
tentative gloss, “If worthy of worship, how is it not worthy of reverence?”).
He goes on to ask how what deserves reverence could fail to be God.
How divinity bears on unity becomes clear in
[§10](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L875-L878),
where Gregory answers the question about consubstantiality with
*εἴπερ θεός* (tentatively, “if indeed God”).

These excerpts follow the main text of the same [local edition](../../sources/_texts/first1k/README.md),
`oration-31`, Open Greek and Latin [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
One line break in the question became a space.

A reader who hears in the creed an affirmation that the Spirit deserves
the worship he receives could follow Gregory from worthiness of worship
to divinity and thence to consubstantiality. On that reading there
would be no need to borrow a denial from another document. Yet by
the time Gregory asks about worship in §28 he has already named the
Spirit as God. To read that judgment back into the participle would
settle the very point in dispute.

Even if we accept both the report of joint worship and the denial of
creaturehood, we still have to say **what puts the Spirit inside the
unity being counted**. A count confined to Father and Word could
be one and tell us nothing about the Spirit. For the stricter trial
I read `count(essences,one)` across the documents as counting Father,
Word and Spirit by sameness of divine essence. On that hypothesis
the three belong to one class, so Father and Spirit belong together.

The [count predicate](../../casaubon/corpus.py#L24-L33) records neither
the domain nor the criterion, and the [coverage condition](../../agda/Counting.agda#L13-L31)
extends only to eligible bearers. Deciding who qualifies remains an
editorial judgment.

That judgment has a cost. Once we include all three in the domain
and count one class, neither worship nor the denial of creaturehood
is logically necessary to establish membership in it. The stricter
trial retains both as evidence required before applying the rule.
Neither trial transcribes Gregory or attributes a joint argument to
these witnesses.

### Which witness supplies the missing premise?

The stricter rule adds the count as a third premise to the guide’s trial.

~~~text
coworship(spirit), !created(spirit), count(essences,one)
    → sameessence(spirit,father)
~~~

Under the registered rules, `sameessence(spirit,father)` is `OPEN`
for every selection of these fragments. No grant or rule gives the
conclusion, and its denial never follows. In each trial the only
way to prove the conclusion is to apply the new rule. Since no
other rule uses that conclusion, the premises still obey
[additivity](../../agda/Closure.agda#L38-L54). Each premise available
to the pool must already follow from some individual document in it.
The answer therefore becomes `SUPPORTED` exactly when the pool contains
at least one supplier of each premise. Both trials are instances of
the guide’s result for a new, unused conclusion.

Only `381` supplies worship. In the first trial we can complete the
proof by pairing `381` with either `382` or `Quicumque` for the denial.
These are the two minimal pairs. The stricter trial separates them
because the [confession in 382](../../sources/03-constantinople/case.json#L25-L30)
also supplies the count. If we take the denial from `Quicumque` and
leave the letter aside, where can we find that count?

Two possibilities are
[`362`, *Tomus* §§5–6, and `Tert25`, *Adversus Praxean* 25.1](02-hypostasis.md#read-the-two-witnesses).
A third is [`553`, Anathema 1](../../sources/06-one-nature/case.json#L4-L11)
in the [Constantinople II mapping](https://www.papalencyclicals.net/councils/ecum05.htm).
For `362` and `553` I rely on local mappings. In `Tert25` the exact count
depends on how we read [*ad substantiae unitatem*](../../sources/catalog.json#L271-L283).
With that count accepted, the stricter trial has four minimal pools.

* `381 + 382`
* `381 + Quicumque + 362`
* `381 + Quicumque + Tert25`
* `381 + Quicumque + 553`

The letter appears only once because every successful pool containing
`382` already contains the first pair. Without the letter we need both
`381` and `Quicumque`, and any one of the three further witnesses
suffices. This proves minimality and accounts for every larger success.

The [audit](../../casaubon/theory.py#L31-L52) returns `381 + 382 + 362`
because it chooses a supplier separately for each premise. The triple
exhibits a failure of additivity even though it is larger than necessary.
We can drop `362` without losing the proof.

**What can a reader recover from the answers alone?** The most
informative pair is the one that drops out of the list. With
`381 + Quicumque` we have everything the first trial asks for and
lack just the count required by the second. Adding any one document
and asking again tells us whether that document supplies the count.
Even `382` reveals its contribution this way, although the first pair
on the list would have sufficed for the proof.

The argument works whenever we strengthen a monotone condition for
success by requiring one extra sign with additive supply. A pool that
passes the old test and fails the new one contains no supplier of that
sign. Since adding a document preserves the old success by monotonicity,
the only question is whether the enlarged pool supplies the sign.
By additivity it does so exactly when the added document supplies it.
One such pool therefore lets us identify *every* supplier. If there
is no such pool, every old minimal success already includes a supplier
and the extra requirement changes no answer.

For `Tert25` the answer turns on the rival reading in [study 02](02-hypostasis.md).
Suppose unity describes what the three share without specifying an
exact number. Withholding just the count returns `381 + Quicumque + Tert25`
to `OPEN` and removes only that triple from the list. The Greek clause
and the Latin denial stay fixed. Requiring the same document to supply
both denial and unity would have a much wider effect. Only the first
pair would remain.

The [offline test](../../tests/test_structure_bridge.py) compares both
trials with registered closure on all 1,794 selections of zero through
three whole documents, without personal commitments or reading choices.
All 22 singletons remain unchanged. Three documents suffice to witness
any success because we need at most one supplier per premise. The
trials pool grants in Python, outside the dialogue rules and emitted
certificates.

Could a creature be worshipped together with Father and Son? The
change of verdict in the dialogue leaves that question intact. The
reading of the letter already denies that the Spirit is a creature,
so we need draw no inference from shared worship. When we ask about
unity of essence, the advantage of the letter over the Quicumque
becomes clear. By supplying both the denial and the count, the letter
allows the pair of 381 and 382 to stand even in the stricter trial.
What the count establishes about the Spirit still turns on our grounds
for including the Spirit among those counted.

**Reproduction of the unity trials.** From the repository root,
the first two commands display Gregory’s argument about worship
and his answer about consubstantiality. The test compares both
hypothetical rules with the registered answers and checks the
minimal pools.

~~~sh
python3.12 -B -m casaubon.patristics oration-31 28
python3.12 -B -m casaubon.patristics oration-31 10
python3.12 -B -m unittest tests.test_structure_bridge
~~~

## Reproduction

For the question of creaturehood, the catalog search below finds
`constantinople-spirit`. The next command replays the [original nine judgments](../../sources/03-constantinople/dialogue.txt).

The final query isolates the Latin denial. It returns `OPPOSED` on
the strength of the Quicumque grant alone.

```sh
python3.12 -B -m casaubon catalog --case 03 'συμπροσκυνούμενον'
python3.12 -B -m casaubon run 03
python3.12 -B -m casaubon source Quicumque 'created(spirit)'
```

### Does procession alone suffice?

The [case 13 mapping](../../sources/13-procession/case.json#L4-L11)
lets us isolate Gregory’s starting point because it gives `John1526`
just one grant, drawn from the Latin Nova Vulgata relative clause.
The [Greek catalog parallel](../../sources/catalog.json#L355-L365)
has no grants. The first command displays Gregory’s §8 for comparison.
Each subsequent query uses a single document independently.

```sh
python3.12 -B -m casaubon.patristics oration-31 8
python3.12 -B -m casaubon source John1526 'proceeds(spirit,father)'
python3.12 -B -m casaubon source John1526 'created(spirit)'
python3.12 -B -m casaubon source 382 'proceeds(spirit,father)'
```

For `John1526`, procession is `SUPPORTED` while creation stays `OPEN`.
Adding Gregory’s inference as a hypothetical rule would change the
second answer to `OPPOSED`. The last query shows why we cannot
reconstruct that inference from the letter alone. Although the
mapping for `382` directly denies creation, it leaves procession `OPEN`.

### Dialogue setup

For each block below, start a [fresh session](../dialogues/README.md)
with `python3.12 -B dialogue.py` at the root. The hypothetical speakers
begin without documents, commitments or selected readings. Comments
give the expected judgments. For `+` and `-` the verdict describes
the speaker’s position immediately before the commitment.

### Check the canonical change

Keeping only lines 2, 4, 9 and 10 of the original dialogue removes
the intervening questions while preserving the change of verdict.
The creed is shared throughout, but A alone adds the letter.

```plaintext
use 381
A ? created(spirit)  # OPEN
A uses 382
A ? created(spirit)  # OPPOSED
```

**Hypothetical early denial.** A personal commitment lets us simulate
the stronger reading for A without changing either document. The
denial is still open when A makes it. Once A has committed to it,
both questions about creation receive the same answer.

```plaintext
use 381
A - created(spirit)  # OPEN
A ? created(spirit)  # OPPOSED
A uses 382
A ? created(spirit)  # OPPOSED
```

### Test each witness alone

Each `uses` line selects a document for one speaker only. This lets
us compare the letter’s answer on its own with the answer when the
speakers pool their evidence. The final speaker isolates worship.

```text
Creed uses 381
Creed ? proceeds(spirit,father)    # SUPPORTED
Creed ? coworship(spirit)          # SUPPORTED
Creed ? proceeds(spirit,word)      # OPEN
Creed ? soleorigin(spirit,father)  # OPEN
Creed ? created(word)              # OPPOSED
Creed ? created(spirit)            # OPEN
Creed ? !created(spirit)           # OPEN

Letter uses 382
Letter ? coworship(spirit)         # OPEN
Letter ? created(spirit)           # OPPOSED
Letter ? !created(spirit)          # SUPPORTED

Creed&Letter ? created(spirit)     # OPPOSED
Creed ? created(spirit)            # OPEN

# Hypothetical trial with worship as the only premise
Trial + coworship(spirit)          # OPEN
Trial ? created(spirit)            # OPEN
```

With `381` neither sign of `created(spirit)` follows. The reading of
`382` alone yields the denial but gives no proof of the affirmation,
even as it leaves shared worship open. Each `OPEN` concerns only
the selected fragment, commitments and rules. It tells us nothing
about whether the council tolerated belief in a created Spirit.

The pooled question borrows both sets of grants for one turn, so
Creed’s next question still draws on `381` alone. To compare what
the two witnesses establish independently, use
`python3.12 -B dialogue.py --common 381 382`. This intersects their
separate closures, the sets of signed claims each can establish.
Only `sameessence(word,father)` is common to both.

Trial begins empty and commits to worship alone. The final answer
stays `OPEN` where the proposed general rule would give `OPPOSED`.

### Certificate scope

Forward closure and backward certificate search use the same grants
and rules. In the emitted context for [answer 16](../../agda/Sessions.agda#L248-L258),
the certificate rules out derivations of both signs. When A adds the
letter, [answer 20](../../agda/Sessions.agda#L321-L332) still has to
account for both. One part of the certificate derives the denial from
`382`. The other maps any derivation of the affirmation to the empty
type. The signed denial alone cannot discharge this second obligation,
the constructive negation of derivability.

[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The additional trials run in Python. Whether the words about worship
warrant the further step to a denial of creaturehood remains a question
of historical interpretation.
