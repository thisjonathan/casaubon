# Nicaea II · Where does the honour go?

What is the object of honour when someone venerates an image of Christ?
In the local reading of Nicaea II, the icon is the object of the permitted
act. The honour reaches the Word, whom the icon depicts. The image still
has a place in the conclusion, for it identifies the person honoured.

<a id="read-the-two-passages-separately"></a>

## Two grounds for opposition

For **Nicaea II, document `787`**, the [local account](../../sources/08-images/README.md#L5-L15)
identifies the [Definition and the first of the Anathemas concerning holy images](https://www.papalencyclicals.net/councils/ecum07.htm).
The external edition was not consulted. The [catalog](../../sources/catalog.json)
has no Greek or Latin transcription or accompanying gloss for this key.
The distinctions below come from the local summary and its editorial mapping.

| Local locator | Reading | Direct signed grants |
| --- | --- | --- |
| [Images, anathema 1](../../sources/08-images/case.json#L13-L15) | Christ can be depicted in his humanity. | `depictable(word,human)` |
| [Definition, honour of a Christ icon](../../sources/08-images/case.json#L8-L12) | The summary follows the list of figures through the discussion of honour and reserves adoration for the divine nature. The editor selects one representative image of Christ. | `represents(icon,word)`, `permitted(veneration,icon)`, `!permitted(latria,icon)` |

Twice the dialogue answers **OPPOSED**. Where does the denial occur?
In `!depictable(word,human)` it belongs to the question. The anathema
mapping supplies an affirmation about a person, the Word, in a specified
respect, his humanity. In `permitted(latria,icon)` the questioner asks
for an affirmation. Here the Definition mapping supplies the denial,
and the proposed act concerns the image. Christ’s depictability alone
settles neither which act the image may receive nor where the honour goes.

<a id="follow-the-argument-places"></a>

## The icon changes places

In `permitted(veneration,icon)` the second argument names the image.
Changing only the first argument from veneration to adoration reverses
the verdict. Both acts belong to the sort `Cult`. Changing the second
argument to `word` has a different effect. The [signature](../../casaubon/corpus.py#L12-L50)
requires an `Image` there, so `permitted(veneration,word)` fails before
either sign can be considered.

The [rule `honour`](../../casaubon/corpus.py#L90-L92) takes that same
icon in **first** place in `represents(icon,word)`. The second place
now names a `Person`, the prototype. With permission to venerate this
very image, the rule preserves both places in `honourreaches(icon,word)`.
Neither depictability nor the exclusion of *latria* enters the inference.
Permission supplies no evidence that anyone performed the act.

Could representation license a change of subject? In the
[Ephesus study](04-ephesus.md), the reading of Cyril’s second letter
(`431`) joins `sameperson(child,word)` to `suffered(child,human)`.
The rule `passion` yields `suffered(word,human)`. Two names pick out
one sufferer and the human respect stays fixed. The corresponding
attempt here fails twice. Neither `sameperson(icon,word)` nor
`suffered(icon,human)` admits an image as its first argument, even
with `human` correctly placed as a `Nature` in the latter. The model
can trace honour to the sufferer without making the icon a sufferer.

## If the Son is the Father’s image, does the honour go further?

Who comes to sit for the portrait? In [*On the Incarnation* §14.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L269-L271)
dirt has obscured a likeness painted on wood. The person depicted must
come again so that the image can be renewed on the same material.
In [§14.2](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L272-L273)
Athanasius of Alexandria gives the corresponding role to the Son.

> Υἱός, εἰκὼν ὦν τοῦ Πατρός, παρεγένετο

My tentative local gloss is “the Son, being the image of the Father,
came.” The clause belongs to Athanasius’s argument, before the two
sayings he attributes to Christ and the XML marks as quotations.
The striking turn is that the one called **image** takes the sitter’s
part. He comes to renew the human being made after him. The portrait
analogy explains why his presence matters.

A reader might follow both relations in succession. If honour passes
from a painting to the one it images, why stop at the Son when he in
turn images the Father? As a **hypothetical** test, I take the Son as
`word` and try to express both links with the same predicate. This
fresh session uses only the four grants of `787`, with no private
readings or commitments.

```sh
python3.12 -B -m casaubon.patristics incarnation 14.2
python3.12 -B dialogue.py <<'IMAGE'
use 787
A ? represents(icon,word)
A ? represents(word,father)
A ? represents(icon,father)
A ? honourreaches(icon,word)
A ? honourreaches(icon,father)
IMAGE
```

The first link is **SUPPORTED**. The second is **ILL-TYPED** because
`represents(Image,Person)` requires an image where `word` is a person.
Keeping the Father in second place and restoring `icon` in first place
gives a valid question, **OPEN** in this fragment. It now asks whom
the painting depicts. Honour reaching the Word is **SUPPORTED** and
honour reaching the Father remains **OPEN**. Extending the analogy
would require a further argument that honour follows the relation by
which the Son images the Father. The type error settles nothing about
the truth of Athanasius’s description or its influence on the council.

The [reader guide](../../sources/_texts/first1k/README.md) lists
`incarnation` as a reader key. It adds no document or grant.
The [XML header](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L6-L51)
attributes *De Incarnatione Verbi* to Athanasius. It dates Archibald
Robertson’s second edition to 1893 and the digital publication to
2021-07-01. Neither date is a date of composition. The excerpt retains
`ὦν` and all other characters unchanged from Open Greek and Latin’s
[First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

<a id="replay-and-test-a-broader-reading"></a>

## Would the honour reach any prototype?

The local account speaks of the depicted person. A broader reading
would take the Word as an example and allow **any** represented person
to fill both occurrences of the prototype in the rule. The original
**OPEN** answer about the Father hardly tests this reading. Nothing
yet says that the icon depicts the Father.

In a **counterfactual** [supposition](../dialogues/README.md#commands),
A adds `represents(icon,father)` while retaining permission to venerate
the icon. The broader rule would now support `honourreaches(icon,father)`.
The actual answer remains **OPEN**. Neither sign follows in this fragment.
The rule names the Word in both premise and conclusion. This counterexample
limits what the implemented rule can establish. It leaves the historical
reach of the Definition undecided.

## Reproduction

From the repository root, these commands show the empty catalog result,
the four grants and one inference, and the five judgments of the
[original exchange](../../sources/08-images/dialogue.txt). The last
command checks the separate Ephesus inference.

```sh
python3.12 -B -m casaubon catalog --case 08
python3.12 -B -m casaubon source 787
python3.12 -B -m casaubon run 08
python3.12 -B -m casaubon source 431 'suffered(word,human)'
```

A fresh `python3.12 -B dialogue.py` session starts without documents,
commitments or private readings. The first eight moves reproduce lines
2–9. The rest are hypothetical. Comments give expected replies. Each
`APPLIES` ends with `SUPPORTED  honourreaches(icon,word)`.

```text
use 787
A ? !depictable(word,human)      # OPPOSED
A ? permitted(veneration,icon)   # SUPPORTED
A ? permitted(latria,icon)       # OPPOSED
A by honour                      # APPLIES
A ? sameperson(icon,word)        # ILL-TYPED
A ? suffered(icon,human)         # ILL-TYPED
A ? honourreaches(icon,father)   # OPEN

A ? permitted(veneration,word)   # ILL-TYPED
push
A + represents(icon,father)      # BEFORE COMMITMENT  OPEN
A ? honourreaches(icon,father)   # OPEN
A by honour                      # APPLIES
pop
```

For a reduced comparison, only `use 787`, the first Father question
and the block from `push` through `pop` are needed. The `+` move reports
the premise’s status before adding it. `pop` removes the trial commitment.

### Does depictability identify this icon’s prototype?

The Father trial keeps all four grants of `787`, including the editor’s
choice of a Christ icon. Start a **fresh** `python3.12 -B dialogue.py`
session with no documents or private readings for this hypothetical
control. Each `+` is A’s own commitment. A grants that Christ can be
depicted and that this icon may be venerated. Does that tell us whom
it depicts?

```dialogue
A + permitted(veneration,icon)
A + depictable(word,human)
A by honour
A ? honourreaches(icon,word)
push
A + represents(icon,word)
A by honour
pop
A ? honourreaches(icon,word)
```

If those two commitments identified the Word as the prototype, the first
attempt would succeed. Instead it reports `BLOCKED  honour needs represents(icon,word)`.
The separate question returns **OPEN**. Neither sign follows in this
fragment. Once A supplies that identification, `honour` **APPLIES** and
`honourreaches(icon,word)` is **SUPPORTED**. After `pop`, permission and
depictability remain, and the answer returns to **OPEN**.

## What the certificate covers

[Answers 71–75](../../agda/Sessions.agda#L936-L991) cover the five typed
judgments in the original exchange. For answer 73, `proof-6` derives the
signed denial of permission for `latria`. Separately, `absent-5` maps any
derivation of the affirmation to the empty type. That is constructive
negation of derivability. For answer 74, `proof-8` applies
[`rule-honour`](../../agda/Councils.agda#L370-L373) to the two Definition grants.
Answer 75 excludes derivations of both signs in this context.

The [forward search](../../casaubon/dialogue.py#L109-L138) and
[certificate generator](../../casaubon/certify.py#L1-L14) share inputs.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The type diagnostics and the extra trial moves above have no separate
answers in that certificate.
