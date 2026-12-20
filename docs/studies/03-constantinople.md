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
