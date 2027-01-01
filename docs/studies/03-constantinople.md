# Constantinople · Does shared worship settle whether the Spirit is created?

The creed attributed to Constantinople in 381 describes the Holy
Spirit as “worshipped together with Father and Son.” Could a creature
receive that worship? If it belongs only to the uncreated, then
the creed has told us enough to rule out a created Spirit. Where
does the restriction come from?

In Casaubon’s dialogue the question whether the Spirit is created,
`created(spirit)`, initially receives the answer `OPEN`. Neither the
claim nor its denial follows from the selected clauses of the creed
and the rules in use. When the reader adds the next synod’s letter
of 382, the answer becomes `OPPOSED`. Now the denial alone follows.

Perhaps the creed tells us who receives this worship and the letter
tells us who can receive it. If that were all the letter contributed
to the argument, we would still need the creed to identify the
Spirit as a recipient. Yet **the letter alone gives the same answer**.
To see why, we need to follow the subject of each clause.

<a id="381--follow-the-two-clauses"></a>

## 381 · From whom? With whom?

The [catalog record constantinople-spirit](../../sources/catalog.json#L79-L94)
locates these words in the **381 column, Spirit clause** of
[Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/).
According to the [case notes](../../sources/03-constantinople/README.md#L3-L5),
the edition prints the creed attributed to Constantinople I from the
acts of Chalcedon. I use the local transcription and editorial gloss.
I have not consulted the linked external editions.

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**English gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

Where does the Son enter the sentence? Before the comma, ἐκ τοῦ πατρὸς
names the Father as the one from whom the Spirit proceeds. Only after
the comma, in σὺν πατρὶ καὶ υἱῷ, do Father and Son appear together.
They answer the question *with whom* the Spirit receives worship.
The editor records each answer under
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
as a **grant**, a premise accepted directly from a passage.

In `proceeds(spirit,father)` the Spirit comes first and the source
of procession second. Reading “from the Father” as “from the Father alone”
would add `soleorigin(spirit,father)` and
[exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Moving the Son across the comma into the list of sources would give
us `proceeds(spirit,word)`, where `word` names the Son. The editor
leaves both possibilities open.

The second “who” in the gloss brings us back to the Spirit.
He is the one described as συμπροσκυνούμενον, and the grant
`coworship(spirit)` needs only a
[single person argument](../../casaubon/corpus.py#L24-L32) because
worship with Father and Son is already part of what `coworship`
means.

The editor does record a denial of creaturehood under
[Exposition of the 150, Son](../../sources/03-constantinople/case.json#L8-L14),
where the exclamation mark in `!created(word)` denies that the Son
was created. To extend that denial to the Spirit on the strength
of the worship they receive together, a reader might reason that
no creature could receive such worship. None of the
[rules](../../casaubon/corpus.py#L65-L105) makes that inference.
Indeed, since no rule affirms or denies that anyone was created,
the denial we find on adding the letter must come from a grant.

<a id="382--locate-the-denial"></a>

## 382 · The subject of the denial

The [case notes and reading table](../../sources/03-constantinople/README.md#L3-L13)
treat the exposition of 381 and the next synod’s letter to Damasus
and the other western bishops as separate witnesses, although both
appear on the [same source page](https://www.papalencyclicals.net/councils/ecum02.htm).
Canon 1 helps situate the dispute, but naming a party there supplies
no rule for deciding what follows from the confession.

In the case notes the editor describes the Spirit as belonging to
the uncreated Trinity. Under
[Letter to the western bishops, confession of the Trinity](../../sources/03-constantinople/case.json#L21-L31),
the editor takes the Spirit himself to be uncreated and enters
`!created(spirit)` as a grant alongside the counts of one divine
essence and three hypostases, or persons. Neither count enters the
argument. A reader who accepts only the letter on these terms can
already deny that the Spirit was created while leaving open whether
he receives worship with Father and Son.

How close does this bring us to the bishops’ words? Compare the
[Quicumque passage in study 13](13-procession.md#three-latin-excerpts).
In [quicumque-spirit](../../sources/catalog.json#L221-L237) (`Quicumque`,
Spirit clause following Filius a Patre solo), *nec creatus* applies
to *Spiritus Sanctus*. We can point to the Latin words denying that
the Holy Spirit was created. For `382` **the denial is explicit in
the mapping**. We have only the editorial paraphrase, with no
original-language excerpt in the catalog against which to check
the letter’s wording.

A reader might hear the denial in the very act of confessing in
381 that the Spirit is worshipped with Father and Son. If the editor
recorded that reading as a further grant of the creed, the answer would be
`OPPOSED` both before and after the letter arrived. A general rule
excluding creatures from such worship would give exactly those
answers too. The difference emerges for a speaker who accepts only
that the Spirit receives this worship, without subscribing to the
creed. The rule would give that speaker grounds for the denial.
An extra grant attached to the creed would do nothing for someone
who had never accepted it.

For an example of an argument that the Spirit is no creature,
consider Gregory of Nazianzus. His reason lies in the relation the
creed names just before the worship clause.

## Where does Gregory’s inference begin?

In [Oration 31 §8, *De Spiritu Sancto*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744),
Gregory challenges an interlocutor who allows nothing between
unbegotten and begotten. Where in that division would the interlocutor
put the Spirit who proceeds? Gregory appeals to the Saviour’s words.

> ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται· ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα·

My tentative local gloss is “who proceeds from the Father. Insofar as
he proceeds from there, he is no creature.” The [edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L786-L792)
identifies John 15:26. In the [local Greek verse](../../sources/_texts/john-wh.txt#L681)
the Saviour goes on to say that the Spirit will bear witness to him.
With the second ὃ Gregory begins his own argument, repeating the
verb of procession. “From there” points back to the Father and
gives Gregory his reason for saying οὐ κτίσμα, “no creature”.
The denial thus falls outside the quotation from John.
The next “insofar as” answers a different objection. Since the Spirit
is not begotten, Gregory can exclude a second son too.

The Gospel quotation uses παρὰ with a finite verb and the creed
uses ἐκ with a participle. Both name the same source. Gregory’s stress
on “from there” lends force to the view that procession from such a
source excludes creation by its very meaning. A reader who accepted
that view could adopt a rule taking `proceeds(spirit,father)` to
`!created(spirit)` wherever the premise occurs.

The two synodal readings divide what Gregory holds together. The
creed gives his starting point and leaves his conclusion open. The
letter gives his conclusion directly and leaves his starting point
open. Neither resemblance establishes that the bishops borrowed his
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

Suppose an editor shortened the creed by leaving readers to infer
that the Spirit proceeds from the Father. Could they still recover
Gregory’s starting point? Even if they could, a reader of John might
well ask whether the two texts still gave the same reason for it.

To compare conclusions we let each text speak separately and keep
the affirmations and denials both can establish. To find a shared
argument we reverse the order. We begin with just the premises both
grant and see what follows.

In the [mapping of 381](../../sources/03-constantinople/case.json#L4-L19)
the seven grants exhaust the creed’s consequences. Withhold any one
and the remaining six yield just those six. No shorter extract can
recover the missing grant either, since any proof from fewer premises
would still work with all six. So we can measure the effect of a cut
by asking which other witnesses reach the missing conclusion and
which give it directly.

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

Here we can see [why equal conclusions can conceal different premises](../research/theory.md#when-is-a-particular-comparison-safe).
The loss of two shared arguments looks the same in both trials.
The [comparison](../../tests/test_warrant_warrant_381.py) tells them
apart by checking the shortened creed on its own. On the ordinary
reading it loses procession from the Father. On the exclusive reading
it recovers that conclusion at the price of denying procession from
the Son. To justify that price we would need evidence that naming
the Father excludes the Son. His appearance after the comma tells
us with whom the Spirit receives worship and leaves the force of
“from” unsettled. Even the exclusive reading gives us no rule against
creaturehood, so the dialogue still needs the letter for the denial.

## Does shared worship establish unity of essence?

If the Spirit is uncreated and receives worship with the Father,
must they share one divine essence? For this question it matters
where we found the denial. Both the letter of 382 and the Quicumque
supply it, but only the letter also supplies a count of one essence.

We are now **pooling** evidence. A reader can take one premise from
the creed and another from the letter. Even so, under the registered
rules every conclusion available from a pool of whole documents in
this collection already follows from one member. The
[theorem on pooling](../research/theory.md#one-theorem-about-all-selections)
explains why. Each rule has a premise whose every supplier already
proves the conclusion.

The guide’s hypothetical [two-premise trial](../research/theory.md#a-rule-invisible-on-every-individual-document)
lets a reader infer `sameessence(spirit,father)` from shared worship
and the denial of creation together. Either pairing succeeds.
**If we require a count of one essence as well, 381 and 382 still
suffice, but 381 and the Quicumque need a third witness.**

Before applying either rule, we need to distinguish counting one
essence from naming two who share it. Whom does the Greek creed name?

### Can one article of the creed sustain both comparisons?

In the **Son** article the creed agrees with the letter of 382 that
the Word shares the Father’s essence. To extend that claim to the
Spirit would change its subject. The **Spirit** article speaks of
shared worship and gives no count of essences.

Yet only the Spirit article agrees with the [Latin Spirit clause](https://sourcebooks.fordham.edu/source/quicumque.asp)
on procession from the Father. Whether we take Father and Son
separately or together as sources, the denial of creation in the
[Quicumque mapping](../../sources/13-procession/case.json#L13-L22)
leaves the number of essences undecided.

Each comparison has a citation in 381, but no single article serves
for both. This is the simplest case of the
[fixed selection criterion](../research/theory.md#a-criterion-for-a-fixed-selection).
Because the letter and the Quicumque both deny that the Spirit was
created, we can trace a path from the Son article to the letter,
on to the Quicumque and back to the creed **in a different article**.

Citing the whole creed brings the two ends of the path together.
For these three claims the [merger argument](../research/agreement-topology.md#which-loops-survive-a-merger)
explains why we gain one independent loop without adding a premise.
The articles were already connected by the path, and no other witness
supplies both the Word’s shared essence with the Father and the
Spirit’s procession from him.

### What if we admit every question?

Could a fourth claim unite all three witnesses? Draw a line between
two documents whenever they agree on a conclusion. If three agree
on one conclusion, fill in their triangle. Several filled triangles
can also cover a loop. Where two triangles meet, their common side
cancels, leaving only the outer edges. A loop counts as independent
if we cannot build it from the outlines of filled triangles and the
other loops already counted.

Across **all 65 reachable affirmations and denials** among the 22
documents, the circuit through 381, 382 and the Quicumque gives the
only independent loop. We can trace it back to agreements between
passages exactly when the two articles of 381 stay together, however
we divide the other documents along their registered boundaries.

The [check over the field of two elements](../../tests/test_passage_scale.py)
covers 259,840 groupings of 37 passages by considering two extremes.
In this calculation two traversals of a line cancel. First, separate
the articles of 381 but keep every other document whole. Removing
the line between the letter and the Quicumque now cuts the only path
between them. Any circuit that crosses that line must cross back.
Dividing the other documents cannot help, since any circuit we found
would still have to pass this test when we put them back together.

Now keep 381 whole and divide everything else as finely as possible.
At each corner the two premises needed there still occur together,
and neither can be inferred even from the rest of its document.
The circuit thus survives even if we keep only indispensable grounds.
It still counts when we return to all the documents’ conclusions,
since no filled triangle contains the line from the letter to the
Quicumque.

In the wider [Latin creed](https://sourcebooks.fordham.edu/source/quicumque.asp),
Father, Son and Spirit appear before *una est divinitas*.
If we record one divine essence, the Quicumque agrees with both
the letter and Alexandria in 362 on the count. Their filled
triangle now includes the very line we relied on.

To see why the loop survives, mark the four lines from the Quicumque
to witnesses that affirm procession from the Father. These lead to
381, John, Florence and Augustine. None of the four gives the count
or denies that the Spirit was created. A filled triangle that uses
one marked line must therefore rest on agreement about procession
and use a second marked line. Cancelling sides in pairs can never
leave just **one** marked side. Our loop has exactly one, from the
Quicumque to 381.

Does the list of names warrant saying specifically that Father and
Son share an essence? On that reading all three witnesses affirm
the same relation, filling the triangle at once.

Returning to the Spirit clause alone, we can read the two complements
in *a Patre et Filio* separately. Both creeds then share a premise
about the Father. Taking them together as a single grant of joint
origin puts the Quicumque alongside Florence and Augustine
in the [procession comparison](#could-the-creed-leave-procession-to-inference).
All four witnesses still agree with 381 in conclusion, but only John
now shares its premise. The circuit through the Quicumque survives
only when we compare conclusions.

The [passage comparison](../../tests/test_warrant_scope_381.py)
thus depends on both the sense of the Latin and the extent of the
Greek citation. Even a circuit of shared premises cannot show that
the bishops followed Gregory’s argument from procession or took
worship to reveal what the Spirit is.

### Can one passage of 382 speak for the letter?

Joining the articles of 381 created a loop. Joining the two passages
of the letter can make one disappear. The difference turns on a
claim about Christ’s humanity.

Four other witnesses agree with the letter that the Son shares the
Father’s essence, and four agree that Christ had a human mind.
An editor abridging the letter for someone who already has the creed
of 381 can omit the first claim without losing a conclusion. The
creed supplies it. Yet the cut erases the only premise the two texts
share. Omit the human mind instead and even the combined evidence
loses that conclusion.

Could the shortened letter recover the Son’s shared essence with
the Father on its own? A [trial inference](../../tests/test_warrant_warrant_382.py)
takes a count of one essence to identify Father and Son as its
bearers. Alexandria in 362 grants the count, so the shorter letter
still shares a proof with Alexandria. Nicaea, Constantinople in 381
and Chalcedon grant the relation directly and lack the count. They
lose the shared proof. The trial also credits Tertullian with the
relation on the strength of a count alone. Requiring three hypostases
as well avoids that inference without settling whose essence the
letter counts.

For the Spirit circuit we need only the confession of the Trinity.
It relates the Word to the Father by essence, denies that the Spirit
is created and even supplies the count for the stricter trial.
Compare what [Chalcedon](https://www.papalencyclicals.net/councils/ecum04.htm)
brings together in the [Definition, final confession](../../sources/05-chalcedon/case.json#L11-L25).

On the local reading, `451` affirms both that the Word shares the
Father’s essence and that he took humanity with a human mind.
The [mapping of 382](../../sources/03-constantinople/case.json#L25-L34)
assigns the first agreement to the confession alone and the second
to **Letter, full humanity** alone. Even with the same partner, the
two lists of eligible citations have no entry in common. This is the
[fixed selection criterion](../research/theory.md#a-criterion-for-a-fixed-selection)
with just one choice to keep fixed.

If the citation can change with the question, we recover every
individual proof. Here a proof is distinguished by its conclusion
and the smallest set of grants that suffices for it. Each of the
letter’s ten signed conclusions needs only one grant, so no minimal
proof spans both passages. Across all 21 partners, checking shared
premises first and then replacing each passage name by `382` gives
exactly the shared proofs we find with the whole letter. What changes
is which agreements one citation can sustain at once.

Follow three agreements from the confession of `382`. The shared
essence of Word and Father takes us to `451`, the human mind to
Constantinople II (`553`), and the count of one essence back to the
confession. Chalcedon names two who share an essence without giving
the count. Constantinople II gives the count without naming the pair
in that relation.

Here we fill a triangle when all three witnesses share a proof for
any one of these questions. With the passages separate, even combining
triangles from the entire collection cannot fill this circuit. Once
we cite the whole letter, **382–451–553** itself fills it because all
three now grant a human mind.

The [merger theorem](../research/agreement-topology.md#which-loops-survive-a-merger)
explains the loss. Draw a point for each premise and join premises
that one witness supplies together. The confession joins shared
essence to the count, Chalcedon joins shared essence to the mind,
and Constantinople II joins the count to the mind. Only the combined
letter supplies all three. It fills this second triangle without
adding a premise.

The result depends equally on how we cite `553`. In its
[six mapped passages](../../sources/06-one-nature/case.json#L7-L34),
Anathema 1 supplies the count and Anathemas 4–5 supply the mind.
If each citation must stay within one passage, the path from Chalcedon
arrives at a different passage from the one that leads back to the
confession. There is no loop to fill. The [comparison](../../tests/test_warrant_scope_382.py)
finds zero independent loops both before and after joining the letter,
where the whole council gave one and then zero. Joining just those
two passages of `553` restores the change.

Holding the [anathemas of 553](https://www.papalencyclicals.net/councils/ecum05.htm)
together isolates the effect of changing the citation of `382`.
To defend that asymmetry historically we would want evidence that
readers cited Anathema 1 together with the clauses on Christ’s
humanity while taking the two parts of the letter separately.

A reader could equally take the letter as **one continuous confession**.
The bishops go on to describe the humanity assumed by the very Word
whose relation to the Father they have just confessed. On that reading
one citation answers both questions from Chalcedon, and the triangle
is filled from the outset. The [case notes](../../sources/03-constantinople/README.md#L3-L13)
give us no wording for the transition between the two paragraphs.
An explicit reference back to the Word would favour reading across
the division. A fresh answer to a different objection would favour
citing each in its own setting. Even an explicit link would leave
us dependent on the humanity clause for the human mind. Sharing
the Father’s essence alone cannot establish it.

On the distributive reading of the Quicumque, the Spirit circuit
survives either way of citing `382`. The humanity clause contributes
nothing to its three questions. Yet even pooling the confession with
`381` leaves the Spirit’s unity of essence with the Father `OPEN`
under the registered rules. We have the worship, the denial and the
count. What reason might a reader give for drawing the conclusion?

### From receiving worship to deserving it

The creed says the Spirit **receives** worship. Gregory asks whether
the Spirit **deserves** it. In
[Oration 31 §28](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2562-L2574)
he names Father, Son and Spirit as God and professes *θεότητα μίαν*
(tentatively, “one Godhead”), undivided even in essence. After an
appeal to baptism he asks *εἰ δὲ προσκυνητόν, πῶς οὐ σεπτόν;* (my
tentative gloss, “If worthy of worship, how is it not worthy of reverence?”).
He goes on to ask how what deserves reverence could fail to be God.
In [§10](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L875-L878),
asked whether the Spirit is consubstantial, that is, of the same
essence, Gregory replies *εἴπερ θεός* (tentatively, “if indeed God”).

A reader who hears the creed affirming that the Spirit deserves
the worship he receives could follow Gregory from worthiness to
divinity and thence to consubstantiality. Such a reader would have
no need to borrow a denial of creaturehood from the letter. But
Gregory has already called the Spirit God when he asks about worship
in §28. Reading that judgment back into the creed’s participle would
settle the very point in dispute.

These excerpts follow the main text of the same [local edition](../../sources/_texts/first1k/README.md),
`oration-31`, Open Greek and Latin [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
One line break in the question became a space.

A reader who hesitates over that step might look instead to the
letter’s count of one essence. **Whom does the count include?**
If we count only Father and Word, the answer could be one and tell
us nothing about the Spirit. For the stricter trial I take
`count(essences,one)` across the documents to include Father, Word
and Spirit, grouping them by sameness of divine essence. If all
three belong to one class, Father and Spirit belong together.

That assumption does considerable work. The
[count predicate](../../casaubon/corpus.py#L24-L33) records neither
whom we count nor what makes two bearers alike, and the
[coverage condition](../../agda/Counting.agda#L13-L31) extends
only to eligible bearers. The editor must decide who qualifies.
Once all three are included in the single class, neither worship
nor the denial of creation is logically necessary. The stricter
trial retains both as evidence a reader requires before applying
the rule. Neither trial transcribes Gregory or attributes a joint
argument to the witnesses.

### Which witness supplies the missing premise?

The stricter rule adds the count as a third premise to the guide’s trial.

~~~text
coworship(spirit), !created(spirit), count(essences,one)
    → sameessence(spirit,father)
~~~

Under the registered rules, `sameessence(spirit,father)` stays
`OPEN` for every selection of these fragments. Neither sign has
a grant or rule to establish it. In each trial only the new rule
can establish the affirmation, and no rule uses it as a premise.
So the supply of the premises still obeys
[additivity](../../agda/Closure.agda#L38-L54). Each must come from
some individual document in the pool. Both trials thus illustrate
the guide’s result for a new, unused conclusion. The answer becomes
`SUPPORTED` exactly when the pool contains a supplier for each
premise.

Only `381` supplies worship. Pair it with either `382` or `Quicumque`
for the denial and we have the two minimal pairs for the first trial.
The [confession in 382](../../sources/03-constantinople/case.json#L25-L30)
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

Every successful pool containing the letter already contains the
first pair. Without it we need both creeds and any one of the three
other witnesses to the count. This proves minimality and accounts
for every larger success. The [audit](../../casaubon/theory.py#L31-L52)
returns `381 + 382 + 362` because it chooses a supplier separately
for each premise. That triple shows a failure of additivity, but
we can drop `362` without losing the proof.

**What can a reader recover from the answers alone?** Consider the
pair missing from the list. Since `381 + Quicumque` passes the first
trial and lacks only the count in the second, adding any one document
and asking again tells us whether it supplies the count. Even the
letter reveals its contribution this way, though it would have
sufficed with `381` alone.

The reasoning applies whenever success persists as we add documents
and the stricter test requires one extra affirmation or denial whose
supply is additive. A pool that passes only the old test has no
supplier of the extra sign. Adding a document preserves the old
success, so the enlarged pool passes the new test exactly when the
added document supplies that sign. One such pool lets us identify
*every* supplier. If none exists, every old minimal success already
includes a supplier and the new requirement changes no answer.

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

The letter’s denial settles the question of creaturehood even without
the creed. Its count allows the two texts together to satisfy the
stricter trial for unity. What that unity tells us about the Spirit
still depends on whom we count. And to exclude creaturehood on the
strength of the creed’s worship clause alone, we would still need
grounds for saying that only the uncreated can receive such worship.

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

The catalog search finds `constantinople-spirit`. The next command
replays the [original nine judgments](../../sources/03-constantinople/dialogue.txt).
The final query returns `OPPOSED` on the Quicumque grant alone.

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

Letter alone and the two speakers together both answer `OPPOSED`.
The pooled question borrows both sets of grants for one turn, so
Creed’s next answer is still `OPEN`. This verdict concerns only the
selected fragment, commitments and rules. It tells us nothing about
whether the council tolerated belief in a created Spirit. Trial’s
final `OPEN` isolates the missing step. A general rule excluding
creatures from shared worship would give `OPPOSED` here.

To compare the witnesses independently, use
`python3.12 -B dialogue.py --common 381 382`. This intersects their
separate closures, the sets of affirmations and denials each can
establish. Only `sameessence(word,father)` is common to both.

### Certificate scope

Forward closure and backward certificate search use the same grants
and rules. For [answer 16](../../agda/Sessions.agda#L248-L258)
the certificate rules out a derivation of either the affirmation or
the denial in the emitted context. When A adds the letter,
[answer 20](../../agda/Sessions.agda#L321-L332) derives the denial
from `382`. Why does the certificate still need two parts?
A denial alone would leave open the possibility of proving both
sides. To rule that out, the other part shows that any derivation
of the affirmation would yield an impossibility, an inhabitant of
the empty type. This is the constructive negation of derivability.

[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The additional trials run in Python. Whether the words about worship
warrant the further step to a denial of creaturehood remains a question
of historical interpretation.
