# Constantinople · Does shared worship settle whether the Spirit is created?

Could a creature be worshipped together with Father and Son? If such
worship belongs only to the uncreated, the creed of 381 has answered
the question of the Spirit’s creaturehood simply by naming the company
in which the Spirit is worshipped. Much depends on that *if*. The
denial of creation we can point to in the local reading of the creed
concerns the Son.

In Casaubon’s dialogue the claim that the Spirit is created,
`created(spirit)`, is initially `OPEN`. The selected clauses and rules
neither establish it nor yield its denial. When the reader adds the
next synod’s letter of 382, the answer becomes `OPPOSED`. If the
letter supplied only a reason to exclude creatures from such worship,
we would still need the creed to tell us that the Spirit receives it.
In fact the reading of the letter suffices on its own. It gives us
the denial itself.

<a id="381--follow-the-two-clauses"></a>

## 381 · From whom? With whom?

The Son’s place in the sentence matters here. The
[catalog record constantinople-spirit](../../sources/catalog.json#L79-L94) attributes the creed to Constantinople I
and locates the passage in the **381 column, Spirit clause** of
[Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/).
According to the [case notes](../../sources/03-constantinople/README.md#L3-L5), the edition prints the creed
from the acts of Chalcedon. The transcription and editorial gloss
below come from the local catalog. The links record provenance.
No external edition was consulted.

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**English gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

The comma divides two answers. Where the creed speaks of procession,
ἐκ τοῦ πατρὸς names the Father as source. Only on the far side of the
comma, in σὺν πατρὶ καὶ υἱῷ, do Father and Son appear together as
those with whom the Spirit is worshipped. The reading of
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
takes each answer as a premise in its own right. Casaubon calls a
premise accepted directly on the strength of a passage a grant.

In the first grant, `proceeds(spirit,father)`, the recipient comes first.
Reading “from the Father” as “from the Father alone” would add
`soleorigin(spirit,father)` and [exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Moving the Son across the comma into the list of sources would instead
give us `proceeds(spirit,word)`. The passage as mapped leaves both
exclusivity and procession from the Son open.

The second grant, `coworship(spirit)`, has a [single person argument](../../casaubon/corpus.py#L24-L32)
because worship with Father and Son is already part of what the
predicate means. Whether a creature could ever stand in that company
is a further question.

None of the [rules](../../casaubon/corpus.py#L65-L105) takes us from shared
worship to a denial of creaturehood. There is a denial close at hand,
under [Exposition of the 150, Son](../../sources/03-constantinople/case.json#L8-L14),
but the subject of `!created(word)` is the Word. The exclamation mark
denies creation of the person named inside the parentheses. Our
question calls for a denial whose subject is the Spirit.

<a id="382--locate-the-denial"></a>

## 382 · The subject of the denial

The [case notes and reading table](../../sources/03-constantinople/README.md#L3-L13) distinguish the
exposition of 381 from the next synod’s letter to Damasus and the
other western bishops, although both appear on the
[same source page](https://www.papalencyclicals.net/councils/ecum02.htm).
Canon 1 gives the dispute a setting. Naming a party there supplies
no rule for deciding what follows from the confession.

The decisive entry for `382` is
[Letter to the western bishops, confession of the Trinity](../../sources/03-constantinople/case.json#L21-L31).
The case reads the Spirit as belonging to the uncreated Trinity.
**The denial is explicit in the mapping** as a direct grant,
`!created(spirit)`. It depends on neither the count of essences nor the count of
hypostases. With the letter alone, the claim that the Spirit is
created is already opposed even though the question of shared worship
remains open. We can thus account for the change in the dialogue
without drawing any inference from the creed.

How close can we come to the words of the denial? The
[Quicumque passage in study 13](13-procession.md#three-latin-excerpts) gives us a useful comparison.
In [quicumque-spirit](../../sources/catalog.json#L221-L237) (`Quicumque`,
Spirit clause following Filius a Patre solo), *nec creatus* applies
to *Spiritus Sanctus*. Here we can point to the denial in the Latin.
For `382` the catalog supplies no original-language excerpt. The same
signed grant rests on an editorial paraphrase, and the local evidence
cannot establish the letter’s exact wording.

**Counterfactual.** If we assigned `!created(spirit)` to the Spirit
clause of 381, the first answer would already be `OPPOSED`. Adding the
letter would then make no difference to that verdict. A general rule
excluding creaturehood on grounds of shared worship would give the
same result here, but it would reach even a speaker who accepted
worship as the sole premise. The difference between a reading of one
passage and an inference we might carry from text to text comes into
focus when Gregory argues from procession.

## Where does Gregory’s inference begin?

In [Oration 31 §8, *De Spiritu Sancto*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744),
Gregory of Nazianzus challenges an interlocutor who allows nothing
between unbegotten and begotten. Where, then, would he put the Spirit
who proceeds? In his appeal to the Saviour’s words Gregory gives us
both the premise and the step he takes from it.

> ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται· ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα·

My tentative local gloss is “who proceeds from the Father. Insofar as
he proceeds from there, he is no creature.” The [edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L786-L792)
identifies John 15:26. In the [local Greek verse](../../sources/_texts/john-wh.txt#L681)
the clause about procession leads into testimony. Gregory endorses
the clause and, with the second ὃ, begins his own argument. “From there”
points back to the Father. It is the source of procession that gives
Gregory his reason to exclude creaturehood. The next “insofar as”
answers a different objection. Since the Spirit is not begotten,
Gregory can exclude a second son too.

The creed uses ἐκ with a participle where the Gospel quotation uses
παρὰ with a finite verb. What they share for this comparison is the
relation of origin. Gregory’s emphasis on “from there” lends force to
the reading that procession from such a source excludes creation by
its very meaning. To carry that inference into every fragment granting
`proceeds(spirit,father)` would require an additional rule deriving
`!created(spirit)` from it.

The two synodal readings thus divide what Gregory holds together.
`381` gives his starting point and leaves his conclusion open, while
`382` gives his conclusion directly and leaves his starting point open.
The comparison helps locate an inference. Shared language cannot
establish that the bishops borrowed Gregory’s argument.

The [reader guide](../../sources/_texts/first1k/README.md) identifies the comparison text by the key
`oration-31`, which adds no grant. The dates in the [TEI header](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L54-L81)
belong to Arthur James Mason’s printed volume (1899) and the digital
publication (2014). Neither date belongs to the oration. The excerpt
follows the main text of Open Greek and Latin’s [First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)), with one line break
replaced by a space. The apparatus records that witness *f* omits
the repeated verb.

## Does shared worship establish unity of essence?

Suppose we accept the letter’s denial and return to the worship
clause. We now have an uncreated Spirit who receives worship with
the Father. Does that put the Spirit and the Father within one divine
essence? The question gives the letter a second role, for its
confession also counts one essence. We can see what that count
contributes by asking whether the Latin denial would serve as well.

Under the registered rules, every affirmation or denial we can
establish by pooling whole documents in this collection already
follows from one of them. The [theorem on pooling](../research/theory.md#one-theorem-about-all-selections)
explains why. For every rule there is a premise such that each
document proving it already proves the conclusion. The guide’s
hypothetical [two-premise trial](../research/theory.md#a-rule-invisible-on-every-individual-document)
breaks this pattern by allowing shared worship and a denial of
creation together to establish `sameessence(spirit,father)`.
Either denial will do. **With an explicit premise of unity, 381 and 382
still suffice. The pair of 381 and Quicumque now needs a third witness.**
The force of that further requirement depends on whom we think the
count includes.

### From receiving worship to deserving it

Both trials begin with the Spirit receiving worship with Father and
Son. The participle in `381` gives no count of essences, and the Son
clause relates the Word to the Father. Substituting the Spirit for
the Word would change the subject. Nor does the [Latin Spirit clause](https://sourcebooks.fordham.edu/source/quicumque.asp)
in the [Quicumque mapping](../../sources/13-procession/case.json#L13-L22) settle the count.
Whether we read the two sources of procession distributively or
collectively, the denial of creation leaves that question unanswered.

Comparing what each witness can establish on its own brings out
the difficulty. On the registered reading, `381` and `Quicumque`
share procession from the Father. What `382` and `Quicumque` share
is solely `!created(spirit)`. No sign is common to all three. To make
the case for unity from these premises we would have to explain why
the worship the Spirit receives bears on what the Spirit is.

Gregory gives that proposal a serious argument. In
[Oration 31 §28](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2562-L2574)
he names Father, Son and Spirit as God and professes *θεότητα μίαν*
(tentatively, “one Godhead”), undivided even in essence. After an
appeal to baptism he asks *εἰ δὲ προσκυνητόν, πῶς οὐ σεπτόν;* (my
tentative gloss, “If worthy of worship, how is it not worthy of reverence?”).
He goes on to ask how what deserves reverence could fail to be God.
The bearing of that last question on unity becomes clear in [§10](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L875-L878),
where his answer to the question about consubstantiality is *εἴπερ θεός*
(tentatively, “if indeed God”).

These excerpts follow the main text of the same [local edition](../../sources/_texts/first1k/README.md),
`oration-31`, Open Greek and Latin [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
One line break in the question became a space.

A reader who hears in the creed an affirmation that the Spirit deserves
the worship he receives has grounds, on Gregory’s reasoning, to go
further even without borrowing a denial from another document. Yet
Gregory has already named the Spirit as God in §28. Reading his argument
back into the participle would settle the very point in dispute.
Even once we have both the report of joint worship and the denial of
creaturehood, we still have to say **what puts the Spirit inside the
unity being counted**.

A count confined to Father and Word could be one and tell us nothing
about the Spirit. For the stricter trial I read `count(essences,one)`
across the documents as counting Father, Word and Spirit by sameness
of divine essence. On that hypothesis the three belong to one class,
so Father and Spirit belong together. The [count predicate](../../casaubon/corpus.py#L24-L33)
records neither the domain nor the criterion, and the [coverage condition](../../agda/Counting.agda#L13-L31)
extends only to eligible bearers. Deciding who qualifies remains an
editorial judgment.

That judgment has a cost for the argument. Once we include all three
in the domain and count one class, worship and denial are logically
redundant for membership in it. The stricter trial retains them as
evidence required before applying the rule. Neither trial transcribes
Gregory or attributes a joint argument to these witnesses.

### Which witness supplies the missing premise?

The last premise marks the difference between the stricter rule below
and the guide’s trial.

~~~text
coworship(spirit), !created(spirit), count(essences,one)
    → sameessence(spirit,father)
~~~

The registered answer to `sameessence(spirit,father)` is `OPEN` for
every selection of these fragments. No grant or registered rule gives
the conclusion, and its denial never follows. In either trial the new
rule is the only way to finish a proof of the conclusion, which no
other rule uses. Its premises therefore still obey [additivity](../../agda/Closure.agda#L38-L54).
Each must be available from some individual document in the pool.
The answer becomes `SUPPORTED` exactly when the pool contains at least
one supplier of each premise. This is the guide’s result for a new,
unused conclusion applied to the two trials.

Only `381` supplies worship, so every successful pool must include it.
In the first trial either `382` or `Quicumque` completes the proof by
supplying the denial. Those are the two minimal pairs. Requiring
unity separates them because the [confession in 382](../../sources/03-constantinople/case.json#L25-L30)
already supplies the count. With `Quicumque` in place of the letter
we must look elsewhere for it.

Two other witnesses supply the count,
[`362`, *Tomus* §§5–6, and `Tert25`, *Adversus Praxean* 25.1](02-hypostasis.md#read-the-two-witnesses),
as does [`553`, Anathema 1](../../sources/06-one-nature/case.json#L4-L11)
in the [Constantinople II mapping](https://www.papalencyclicals.net/councils/ecum05.htm).
For `362` and `553` I rely on local mappings. In `Tert25` the exact count
depends on how we read [*ad substantiae unitatem*](../../sources/catalog.json#L271-L283).
The minimal pools with unity are therefore

* `381 + 382`
* `381 + Quicumque + 362`
* `381 + Quicumque + Tert25`
* `381 + Quicumque + 553`

The pair at the head of the list explains why the letter appears
only once. Every successful pool containing `382` already contains that
pair. Without `382`, both `381` and `Quicumque` are necessary and exactly
one further supplier suffices. This proves minimality and accounts
for every larger success. The [audit](../../casaubon/theory.py#L31-L52), for instance,
returns `381 + 382 + 362` because it chooses a supplier separately for
each premise. Deleting `362` preserves the proof. The audit exhibits
a failure of additivity without necessarily finding a minimal witness.

**What can a reader recover from the answers alone?** The most
informative pair is the one that drops out of the list. With
`381 + Quicumque` we have everything the first trial asks for and
lack just the count required by the second. Adding any one document
and asking again tells us whether that document supplies the count.
Even `382` reveals its contribution this way, although the resulting
triple is redundant.

The argument works whenever we strengthen a monotone condition for
success by requiring one extra sign with additive supply. A pool that
passes the old test and fails the new one contains no supplier of that
sign. Adding a document preserves the old success by monotonicity.
By additivity the new answer is then positive exactly when the added
document supplies the sign. Thus one such pool lets us identify *every*
supplier. If there is no such pool, every old minimal success already
meets the supplier set and the extra requirement changes no answer.

Adding `Tert25` to the pair brings the rival reading in [study 02](02-hypostasis.md)
into view. If unity describes what the three share without specifying
an exact number, withholding the count alone returns this triple to
`OPEN` and removes just its entry from the list. The Greek clause and
the Latin denial stay fixed. Requiring the same document to supply
both denial and unity would have a much wider effect. Only the first
pair would remain.

The [offline test](../../tests/test_structure_bridge.py) compares both trials with registered closure
on all 1,794 selections of zero through three whole documents, without
personal commitments or reading choices. All 22 singletons remain
unchanged. Three documents suffice because one supplier per premise
always witnesses success. The trials pool grants in Python, outside
the dialogue rules and emitted certificates.

The letter thus makes a difference twice over. On creaturehood its
reading suffices by itself, so the change in the dialogue gives us
no reason to infer a denial from shared worship. On unity it supplies
both the denial and the count that allow the creed and letter to stand
together even in the stricter trial. What the count can establish
about the Spirit still turns on our grounds for including the Spirit
among those counted.

~~~sh
python3.12 -B -m casaubon.patristics oration-31 28
python3.12 -B -m casaubon.patristics oration-31 10
python3.12 -B -m unittest tests.test_structure_bridge
~~~

## Reproduction

The commands just above display Gregory’s argument about worship
and his answer about consubstantiality, then check the two hypothetical
rules against the registered answers and the minimal pools.

From the repository root, the catalog search below finds
`constantinople-spirit`. The case replays the [original nine judgments](../../sources/03-constantinople/dialogue.txt).
The final query isolates the Latin denial and returns `OPPOSED` on
the strength of the Quicumque grant alone.

```sh
python3.12 -B -m casaubon catalog --case 03 'συμπροσκυνούμενον'
python3.12 -B -m casaubon run 03
python3.12 -B -m casaubon source Quicumque 'created(spirit)'
```

### Does procession alone suffice?

To isolate Gregory’s starting point, the [case 13 mapping](../../sources/13-procession/case.json#L4-L11)
gives `John1526` just one grant, drawn from the Latin Nova Vulgata
relative clause. The [Greek catalog parallel](../../sources/catalog.json#L355-L365) has no grants.
The first command displays Gregory’s §8 for comparison. Each query
that follows uses a single document independently.

```sh
python3.12 -B -m casaubon.patristics oration-31 8
python3.12 -B -m casaubon source John1526 'proceeds(spirit,father)'
python3.12 -B -m casaubon source John1526 'created(spirit)'
python3.12 -B -m casaubon source 382 'proceeds(spirit,father)'
```

For `John1526`, procession is `SUPPORTED` while creation stays `OPEN`.
If Gregory’s inference were added as a hypothetical rule, the second
answer would become `OPPOSED`. The last query shows why the letter
cannot be used to reconstruct that inference. For `382` procession
stays `OPEN` even though the mapping directly denies creation.

### Dialogue setup

Start a [fresh session](../dialogues/README.md) for each block below with
`python3.12 -B dialogue.py` at the root. The hypothetical speakers
begin without documents, commitments or selected readings. Comments
give the expected judgments. On `+` and `-` the verdict describes the
position before the speaker makes the commitment.

### Check the canonical change

Lines 2, 4, 9 and 10 of the original dialogue preserve the change
with the intervening questions removed. The creed is shared throughout.
A alone adds the letter.

```plaintext
use 381
A ? created(spirit)  # OPEN
A uses 382
A ? created(spirit)  # OPPOSED
```

**Hypothetical early denial.** To simulate the stronger reading for
A without changing either document, the next exchange gives A a
personal commitment. The denial itself is still open when A makes
it. Once A has made it, both questions receive the same answer.

```plaintext
use 381
A - created(spirit)  # OPEN
A ? created(spirit)  # OPPOSED
A uses 382
A ? created(spirit)  # OPPOSED
```

### Test each witness alone

Here each `uses` line selects a document for one speaker only. The
letter’s answer on its own can then be compared with the joint
answer. The final speaker isolates worship itself.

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

With `381` neither sign of `created(spirit)` follows. With `382` alone
the denial follows and the affirmation does not, even though the
letter’s own worship question stays open. Each `OPEN` concerns only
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
the certificate rules out derivations of both signs. [Answer 20](../../agda/Sessions.agda#L321-L332)
shows exactly what changes when A adds the letter. One part of the
certificate derives the denial from `382`. The other maps any derivation
of the affirmation to the empty type. This constructive negation of
derivability is a separate obligation that the signed denial alone
cannot discharge.

[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes). The additional trials run in Python.
Whether the words about worship warrant the further step to a denial
of creaturehood remains a question of historical interpretation.
