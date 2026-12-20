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
