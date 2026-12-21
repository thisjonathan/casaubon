# Constantinople · Does shared worship settle whether the Spirit is created?

The creed names the Spirit as worshipped with Father and Son. Whose
creation does it deny? In the local mapping the denial concerns the Son. In the dialogue, the answer to `created(spirit)` changes
from `OPEN` to `OPPOSED` only when the reader adds the letter of 382.
The reading of the letter supplies the denial directly.

<a id="381--follow-the-two-clauses"></a>

## 381 · From whom? With whom?

The [catalog record constantinople-spirit](../../sources/catalog.json#L79-L94)
attributes the creed to Constantinople I. Its locator is **381 column, Spirit clause**
in [Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/).
The [case notes](../../sources/03-constantinople/README.md#L3-L5) describe the
creed as printed from the acts of Chalcedon. The transcription and editorial
gloss below come from the local catalog. The links record provenance.
No external edition was consulted.

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**English gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

The comma divides two answers. In the first clause, ἐκ τοῦ πατρὸς
names the Father as source. In the second, σὺν πατρὶ καὶ υἱῷ names
Father and Son together in worship. The mapping for
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
gives each clause a direct grant.

* In `proceeds(spirit,father)` the recipient comes first. Reading “from
  the Father” as “from the Father alone” would add `soleorigin(spirit,father)`
  and [exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
  Moving the Son across the comma into the list of sources would instead
  grant `proceeds(spirit,word)`. Both questions remain open.
* In `coworship(spirit)` the [single person argument](../../casaubon/corpus.py#L24-L32)
  names the Spirit. Worship with Father and Son is what the predicate means.

A reader might take the very company in which the Spirit receives worship
to exclude a creature. That reading needs a premise that anyone worshipped
with Father and Son must be uncreated. The [rules](../../casaubon/corpus.py#L65-L105)
supply no such inference. There is a denial in the creed mapping, under
[Exposition of the 150, Son](../../sources/03-constantinople/case.json#L8-L14).
Its subject matters. It says `!created(word)`.

<a id="382--locate-the-denial"></a>

## 382 · The subject of the denial

The [case notes and reading table](../../sources/03-constantinople/README.md#L3-L13)
distinguish the next synod’s letter to Damasus and the other western bishops
from the creed on the [same source page](https://www.papalencyclicals.net/councils/ecum02.htm).
Canon 1 supplies context. Naming a party there supplies no rule.

For `382` the local locator is [Letter to the western bishops, confession of the Trinity](../../sources/03-constantinople/case.json#L21-L31).
The case reads the Spirit as belonging to the uncreated Trinity. That is an
editorial paraphrase. The catalog supplies no original-language excerpt for
the letter. **The denial is explicit in the mapping** as `!created(spirit)`,
a direct signed grant independent of the counts of essences and hypostases.
The local evidence cannot establish the letter’s exact wording.

**Counterfactual.** Assigning `!created(spirit)` to the earlier Spirit
clause would make the first answer already `OPPOSED`. The letter would
add no new verdict on creation. That change would put the conclusion
into the reading of this particular passage. A general rule about worship
would go further and change even the trial with worship as its sole premise.

The [Quicumque passage in study 13](13-procession.md#three-latin-excerpts) tests how
much of a denial we can locate in the quoted words. In
[quicumque-spirit](../../sources/catalog.json#L221-L237) (`Quicumque`,
Spirit clause following Filius a Patre solo), *nec creatus* applies to
*Spiritus Sanctus*. Here the reader can point to a denial in the Latin.
The same signed grant in `382` rests on the local paraphrase. Identical
verdicts conceal that difference in evidence.

## Where does Gregory’s inference begin?

In [Oration 31 §8, *De Spiritu Sancto*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744),
Gregory of Nazianzus challenges an interlocutor who allows nothing
between unbegotten and begotten. Where, then, would he put the Spirit
who proceeds? Gregory appeals to the Saviour’s words.

> ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται· ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα·

My tentative local gloss is “who proceeds from the Father. Insofar as
he proceeds from there, he is no creature.” The [edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L786-L792)
identifies John 15:26. In the [local Greek verse](../../sources/_texts/john-wh.txt#L681)
the procession clause leads into testimony. Gregory endorses that clause.
With the second ὃ he begins his own argument. “From there” points back
to the Father and makes the source of procession a reason to exclude
creaturehood. The next “insofar as” answers a different objection.
Since the Spirit is not begotten, Gregory can exclude a second son too.

The creed uses ἐκ with a participle where the Gospel quotation uses
παρὰ with a finite verb. The shared commitment in this comparison is
the relation of origin. A reader might take procession from such a
source to exclude creation by its very meaning. Gregory’s emphasis on
“from there” gives that reading force. It would take an additional rule
from `proceeds(spirit,father)` to `!created(spirit)` to carry his inference
into every fragment with that premise. As mapped, `381` gives Gregory’s
starting point and `382` gives his conclusion directly. The letter’s
mapping leaves the starting point open. Shared language cannot establish
that the bishops borrowed Gregory’s argument.

The [reader guide](../../sources/_texts/first1k/README.md) gives the key
`oration-31`. It selects a comparison text and adds no grant.
The [TEI header](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L54-L81)
dates Arthur James Mason’s printed volume to 1899 and the digital
publication to 2014. Neither date belongs to the oration. The excerpt
follows the main text of Open Greek and Latin’s [First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)),
with one line break replaced by a space. The apparatus records that
witness *f* omits the repeated verb.

## Does shared worship establish unity of essence?

The [theorem on pooling](../research/theory.md#one-theorem-about-all-selections)
gives a starting point. In this collection every registered rule has a
premise whose individual suppliers already prove its conclusion.
Consequently every sign in a pool comes from some member’s closure.
The guide’s [two-premise trial](../research/theory.md#a-rule-invisible-on-every-individual-document)
breaks that property. It takes shared worship and a denial of creation
to establish `sameessence(spirit,father)`. **With an explicit premise
of unity, 381 and 382 still suffice. The pair of 381 and Quicumque
now needs a third witness.**
What warrants even this stricter inference?

### From receiving worship to deserving it

Both readings grant that the Spirit receives worship with Father and
Son. The participle in `381` gives no count of essences. The Son clause
relates the Word to the Father. Substituting the Spirit for the Word
would change the subject. The [Latin Spirit clause](https://sourcebooks.fordham.edu/source/quicumque.asp)
in the [Quicumque mapping](../../sources/13-procession/case.json#L13-L22)
excludes creation. On either a distributive or a collective reading of
the two sources of procession, that denial leaves the essence count
unsettled. The two fragments share procession from the Father on the
registered reading. Comparing `382` with `Quicumque` yields only
`!created(spirit)`. No sign is common to all three.

Gregory gives the stronger reading a serious argument. In
[Oration 31 §28](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2562-L2574)
he names Father, Son and Spirit as God and professes *θεότητα μίαν*
(tentatively, “one Godhead”), undivided even in essence. His question
*εἰ δὲ προσκυνητόν, πῶς οὐ σεπτόν;* (my tentative gloss, “If worthy
of worship, how is it not worthy of reverence?”) follows an appeal to
baptism. He goes on to ask how what deserves reverence could fail to be
God. In [§10](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L875-L878)
the answer to the question about consubstantiality is *εἴπερ θεός*
(tentatively, “if indeed God”). These are excerpts from the main text
of the same [local edition](../../sources/_texts/first1k/README.md),
`oration-31`, Open Greek and Latin [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
One line break in the question became a space.

A reader might hear the creed itself as affirming the Spirit’s worthiness
to receive worship. On Gregory’s reasoning that would give grounds to go further
even without borrowing the denial from another document. The objection
is that reporting joint worship and excluding creaturehood still leave
unstated **what puts the Spirit inside the unity being counted**.
Gregory has already named the Spirit as God in §28. Reading his argument
back into the participle would settle the very point in dispute.

For the stricter trial I read `count(essences,one)` across the documents
as counting Father, Word and Spirit by sameness of divine essence. On that hypothesis the
three belong to one class, so Father and Spirit belong together.
A count on just Father and Word could equally be one and say nothing
about the Spirit. The [count predicate](../../casaubon/corpus.py#L24-L33)
records neither domain nor criterion. The [coverage condition](../../agda/Counting.agda#L13-L31)
applies only to eligible bearers. Thus the trial still depends on an
editorial judgment about eligibility. With that domain stipulated in
advance, worship and denial are evidential requirements for applying
the rule, logically redundant for membership in the single class.
Neither trial transcribes Gregory or attributes a joint argument to
these witnesses.

### Which witness supplies the missing premise?

The stricter rule adds the last premise to the guide’s trial.

~~~text
coworship(spirit), !created(spirit), count(essences,one)
    → sameessence(spirit,father)
~~~

The conclusion occurs in no grant or registered rule, and its denial
never follows. Thus the registered answer stays `OPEN` for every
selection of these fragments. In either trial the answer becomes
`SUPPORTED` exactly when the pool meets every premise’s supplier set.
This is an instance of the guide’s result for a new, unused conclusion.
The old premises still
obey [additivity](../../agda/Closure.agda#L38-L54), and the new rule
is the only way to finish the proof.

Only `381` supplies worship. Either `382` or `Quicumque` supplies the
denial. This proves the two minimal pairs in the first trial. For unity
the [confession in 382](../../sources/03-constantinople/case.json#L25-L30)
already supplies the count. The remaining suppliers are
[`362`, *Tomus* §§5–6, and `Tert25`, *Adversus Praxean* 25.1](02-hypostasis.md#read-the-two-witnesses),
and [`553`, Anathema 1](../../sources/06-one-nature/case.json#L4-L11)
in the [Constantinople II mapping](https://www.papalencyclicals.net/councils/ecum05.htm).
For `362` and `553` I rely on local mappings. The exact count in
`Tert25` is the reading of [*ad substantiae unitatem*](../../sources/catalog.json#L271-L283).
The minimal pools with unity are therefore

* `381 + 382`
* `381 + Quicumque + 362`
* `381 + Quicumque + Tert25`
* `381 + Quicumque + 553`

Every success containing `382` contains the first pair. Without `382`
both `381` and `Quicumque` are necessary and exactly one further
supplier suffices. This proves minimality and exhausts larger pools.
The [audit](../../casaubon/theory.py#L31-L52) returns `381 + 382 + 362`
by choosing a supplier separately for each premise. Deleting `362`
preserves the proof. The audit witnesses failure of additivity.
It need not find a minimal witness.

**What can a reader recover from the answers alone?** More generally,
suppose a monotone condition for success is strengthened by requiring
one extra sign with additive supply. If some pool passes the old test
and fails the new one, that pool identifies *every* supplier of the
extra sign. It contains none, and adding any one document preserves
the old success. Hence the new answer after that addition is positive
exactly when the added document supplies the sign. If there is no such
pool, every old minimal success already meets the supplier set, and
the extra requirement changes no answer.

Here `381 + Quicumque` is precisely such a test. Adding `382` reveals
its count even though the resulting triple is redundant. Adding
`Tert25` tests the rival reading in [study 02](02-hypostasis.md).
If unity describes what the three share without specifying an exact
number, withholding that grant alone returns this triple to `OPEN`
and removes just its entry from the list. The Greek clause and the
Latin denial stay fixed. Requiring the same document to supply both
denial and unity would instead leave only the first pair.

The [offline test](../../tests/test_structure_bridge.py) starts with
whole documents, no personal commitments or reading choices. It compares
both trials with registered closure for all 1,794 selections of size
zero through three, including all 22 unchanged singletons. Three
documents suffice because one supplier per premise always witnesses
success. These are pooled grants in Python, outside the dialogue rules
and emitted certificates.

~~~sh
python3.12 -B -m casaubon.patristics oration-31 28
python3.12 -B -m casaubon.patristics oration-31 10
python3.12 -B -m unittest tests.test_structure_bridge
~~~

## Reproduction

From the repository root the search finds `constantinople-spirit`.
The case replays the [original nine judgments](../../sources/03-constantinople/dialogue.txt).
The final command returns `OPPOSED` from the Quicumque grant.

```sh
python3.12 -B -m casaubon catalog --case 03 'συμπροσκυνούμενον'
python3.12 -B -m casaubon run 03
python3.12 -B -m casaubon source Quicumque 'created(spirit)'
```

### Does procession alone suffice?

The [case 13 mapping](../../sources/13-procession/case.json#L4-L11)
isolates the relation. The sole grant of `John1526` comes from the Latin
Nova Vulgata relative clause. The [Greek catalog parallel](../../sources/catalog.json#L355-L365)
has no grants. Each query uses one document independently.

```sh
python3.12 -B -m casaubon.patristics oration-31 8
python3.12 -B -m casaubon source John1526 'proceeds(spirit,father)'
python3.12 -B -m casaubon source John1526 'created(spirit)'
python3.12 -B -m casaubon source 382 'proceeds(spirit,father)'
```

For `John1526`, procession is `SUPPORTED` and creation stays `OPEN`.
Adding Gregory’s inference as a hypothetical rule would make the
second answer `OPPOSED`. For `382`, procession stays `OPEN` even though
the mapping directly denies creation.

### Dialogue setup

For each block below, start a [fresh session](../dialogues/README.md)
with `python3.12 -B dialogue.py` at the root. The hypothetical speakers
begin without documents, commitments or selected readings. Comments give
expected judgments. On `+` and `-` the verdict precedes the commitment.

### Check the canonical change

Lines 2, 4, 9 and 10 suffice. The creed is shared. A alone adds the letter.

```plaintext
use 381
A ? created(spirit)  # OPEN
A uses 382
A ? created(spirit)  # OPPOSED
```

**Hypothetical early denial.** A personal commitment simulates the extra
premise for A without changing either document. Both questions now receive
the same answer.

```plaintext
use 381
A - created(spirit)  # OPEN
A ? created(spirit)  # OPPOSED
A uses 382
A ? created(spirit)  # OPPOSED
```

### Test each witness alone

Each `uses` line selects just that speaker’s document.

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
the denial follows and the affirmation does not. The letter’s own worship
question stays open. Each `OPEN` concerns only the selected fragment,
commitments and rules. It tells us nothing about whether the council
tolerated belief in a created Spirit.

The pooled question borrows both sets of grants for one turn. Creed
retains only `381`. The comparison `python3.12 -B dialogue.py --common 381 382`
intersects the separate closures. Only `sameessence(word,father)` is common
to both. Trial begins empty. With worship alone the final answer stays
`OPEN` where the proposed general rule would give `OPPOSED`.

### Certificate scope

Forward closure and backward certificate search share grants and rules.
In the emitted certificates, [answer 16](../../agda/Sessions.agda#L248-L258)
rules out derivations of both signs. [Answer 20](../../agda/Sessions.agda#L321-L332)
derives the denial from `382` and separately maps any derivation of the
affirmation to the empty type. That second obligation is constructive
negation of derivability. The signed denial alone cannot discharge it.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The additional trials run in Python. The historical reading remains
an editorial choice.
