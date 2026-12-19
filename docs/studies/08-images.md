# Nicaea II · Where does the honour go?

Suppose veneration of a Christ icon is permitted. What reaches the Word?
Try changing just one argument in `permitted(veneration,icon)`. Replacing
`icon` with `word` makes the question ill-typed. To ask where the honour
goes, we need a different predicate that keeps **both** the image and its
prototype in view.

## Read the two passages separately

For **Nicaea II, document `787`**, the [local account](../../sources/08-images/README.md#L5-L15)
points to the [Definition and the first of the Anathemas concerning holy images](https://www.papalencyclicals.net/councils/ecum07.htm).
The external text was not consulted. The [catalog](../../sources/catalog.json) supplies no Greek or
Latin transcription or accompanying gloss for this document. You can check
with `python3.12 -B -m casaubon catalog --case 08`. The terms below are
the editor’s vocabulary.

| Local locator | Reading | Direct signed grants |
| --- | --- | --- |
| [Images, anathema 1](../../sources/08-images/case.json#L13-L15) | The local summary concerns Christ’s depictability in his humanity. The mapping records the positive claim. | `depictable(word,human)` |
| [Definition, honour of a Christ icon](../../sources/08-images/case.json#L8-L12) | Read from the list of figures through the discussion of honour. The summary reserves adoration for the divine nature. The editor chooses one representative image of Christ. | `represents(icon,word)`, `permitted(veneration,icon)`, `!permitted(latria,icon)` |

Run `python3.12 -B -m casaubon source 787` from the repository root.
Look below the four grants for the one additional consequence.
The [rule `honour`](../../casaubon/corpus.py#L90-L92) combines
`represents(icon,word)` with `permitted(veneration,icon)` to derive
`honourreaches(icon,word)`. Neither depictability nor the denial of
adoration is a premise of this inference.

## Follow the argument places

The [signature](../../casaubon/corpus.py#L12-L50) distinguishes three roles.

* `icon` has sort `Image`. It occupies the second place in `permitted(Cult,Image)`.
* `veneration` and `latria` have sort `Cult`. They name kinds of act.
  Permission alone supplies no evidence that anyone performed an act.
* `word` has sort `Person` and plays the role of prototype. Both
  `represents(Image,Person)` and `honourreaches(Image,Person)` keep the
  image first and the person second. The conclusion gives the direction
  of the honour.

An identity reading would let the image stand in for the person depicted.
But `sameperson(Person,Person)` needs two people, and
`suffered(Person,Nature)` needs a person as its subject. Even with
`human` correctly placed as a `Nature`, the icon cannot fill that slot.
In the other direction, moving permission itself to the Word puts a
`Person` where `permitted` requires an `Image`. All three attempts fail
before the checker can ask for evidence on either side.

## Replay and test a broader reading

Run `python3.12 -B -m casaubon run 08` for the [original exchange](../../sources/08-images/dialogue.txt).
For the exercise, start `python3.12 -B dialogue.py` at the repository root
with no documents, commitments or private readings. Paste these lines.
The first eight moves reproduce lines 2–9. The rest are hypothetical.
Comments give the expected replies. Each `APPLIES` ends with
`SUPPORTED  honourreaches(icon,word)`.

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

The first question denies what the anathema mapping affirms. The third
asks for a permission the Definition mapping expressly denies. Both
receive **OPPOSED**, for opposite reasons.

Why ask about the Father twice? A broader reading might direct honour to
**any** person the icon represents. The first **OPEN** could be explained
by the absence of `represents(icon,father)`. Inside the
[supposition](../dialogues/README.md#commands), A adds exactly that premise
alongside the original grants. The broader rule would now give support.
The second **OPEN** shows that neither sign follows even here. The actual
rule names the Word throughout. This tests the limits of the fragment
without attributing the added premise or rejecting the broader historical
reading on the council’s behalf. `pop` removes A’s trial commitment.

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
