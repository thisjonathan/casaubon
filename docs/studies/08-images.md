# Nicaea II · Where does the honour go?

In the local account of Nicaea II the icon is the object of
veneration, yet the honour goes to the person depicted. How far
can we follow the honour before we have to say whom the icon depicts?

With the editor’s permissions held fixed, we can leave the sitter
unnamed and still distinguish veneration of the image from adoration.
To reach the Word, Casaubon needs a further premise about the
prototype, the person this particular icon represents. Even the
**name** we give the sitter matters. When we name the Word as the
subject of the icon, the rule carries the honour to him. If in his
place we name the child Mary bore, even identifying that child with
the Word leaves us without the premise the rule requires.

<a id="read-the-two-passages-separately"></a>

## Two grounds for opposition

The [local account](../../sources/08-images/README.md#L5-L15) draws on
two passages for **Nicaea II, document `787`**, the
[Definition and the first of the Anathemas concerning holy images](https://www.papalencyclicals.net/councils/ecum07.htm).
The external edition was not consulted. The [catalog](../../sources/catalog.json)
contains no Greek or Latin transcription or accompanying gloss for
this key, so we cannot tell how the council worded the transfer of
honour or whether its wording requires a particular prototype. What
we can follow is the editor’s passage from the local summary to four
premises, or grants. Each carries a sign, with `!` marking a denial.

| Local locator | Reading | Direct signed grants |
| --- | --- | --- |
| [Images, anathema 1](../../sources/08-images/case.json#L13-L15) | Christ can be depicted in his humanity. | `depictable(word,human)` |
| [Definition, honour of a Christ icon](../../sources/08-images/case.json#L8-L12) | The summary follows the list of figures through the discussion of honour and reserves adoration for the divine nature. The editor selects one representative image of Christ. | `represents(icon,word)`, `permitted(veneration,icon)`, `!permitted(latria,icon)` |

Twice the dialogue answers **OPPOSED**, meaning that only the
opposite of the claim in question follows. Whose denial is it?
In `!depictable(word,human)` the questioner puts forward a denial
where the anathema mapping affirms that the Word can be depicted in
a specified respect, his humanity. In `permitted(latria,icon)` the
questioner asks whether adoration of the image is permitted. Here
the Definition mapping supplies the denial.

The subject has changed along with the sign. Christ’s depictability
alone settles neither which act the image may receive nor where the
honour goes.

<a id="follow-the-argument-places"></a>

## The icon changes places

Where, then, does the person enter the argument? In
`permitted(veneration,icon)` the second place belongs to the image.
Since veneration and adoration both belong to the sort `Cult`, we
can exchange one for the other in first place. The verdict changes
from **SUPPORTED** to **OPPOSED**. If instead we put `word` in
the place of the icon, we get no verdict at all. The
[signature](../../casaubon/corpus.py#L12-L50) requires an `Image`
there, so `permitted(veneration,word)` fails before either sign can
be considered.

The [rule `honour`](../../casaubon/corpus.py#L90-L92) brings the Word
into the argument by asking whom that very image depicts. In
`represents(icon,word)` the icon now comes **first**, leaving the
second place for a `Person`, the prototype. Given permission to
venerate the same icon, we can follow the honour from image to
prototype simply by keeping both in their places in the conclusion,
`honourreaches(icon,word)`. Neither depictability nor the exclusion
of *latria* enters the inference. Permission supplies no evidence
that anyone performed the act.

There is another way of reaching the Word in the
[Ephesus study](04-ephesus.md). In the reading of Cyril’s second letter
(`431`), the rule `passion` takes `sameperson(child,word)` together with
`suffered(child,human)` and yields `suffered(word,human)`. Two names
pick out one sufferer, so we can name the subject anew while keeping
the human respect fixed.

Could we tell the same story about the icon and its prototype?
We would have to treat the image as a person twice over. Neither
`sameperson(icon,word)` nor `suffered(icon,human)` admits an image
in first place, even with `human` correctly placed as a `Nature` in
the latter. We can trace honour to the sufferer without making the
icon a sufferer.

## If the Son is the Father’s image, does the honour go further?

The distinction looks less secure when the sitter himself is called
an image. In [*On the Incarnation* §14.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L269-L271)
dirt has obscured a likeness painted on wood. For the image to be
renewed on the same material, the person depicted must come again.
Who comes to sit for the portrait? The relative clause
*οὗ καὶ ἔστιν ἡ μορφή* (“whose likeness it is,”
my tentative local gloss) picks him out by his relation to the
painting. It supplies neither a proper name nor a permission to
venerate the wood. The local §14.1 breaks off at `ἀνατυ`.

In [§14.2](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L272-L273)
Athanasius of Alexandria gives the sitter’s part to the Son.

> Υἱός, εἰκὼν ὦν τοῦ Πατρός, παρεγένετο

My tentative local gloss is “the Son, being the image of the Father,
came.” The clause belongs to Athanasius’s argument, before the two
sayings he attributes to Christ and the XML marks as quotations.
The striking turn is that the one called **image** must himself
come to renew the human being made after him. The portrait analogy
explains why his presence matters.

A reader following the honour might see a second passage from image
to prototype here. If honour passes from the painting to the Son,
why stop at the Son when he in turn images the Father? In this
**hypothetical** reading I take the Son as `word`. The first two
questions below try to express both links with the same predicate.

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

The first link, `represents(icon,word)`, is **SUPPORTED**. The
second, `represents(word,father)`, is **ILL-TYPED** because
`represents(Image,Person)` requires an image where `word` is a person.
Putting `icon` back in first place gives us a valid question at the
cost of changing its sense. We are now asking whether the painting
depicts the Father.

That question is **OPEN**, meaning that neither sign follows in this
fragment. Honour reaching the Word is **SUPPORTED**, while honour
reaching the Father remains **OPEN**. To go further by way of the Son
would require an argument that honour follows the relation by which
he images the Father. The type error settles nothing about the truth
of Athanasius’s description or its influence on the council.

The [reader guide](../../sources/_texts/first1k/README.md) lists
`incarnation` as a reader key. It adds no document or grant.
The [XML header](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L6-L51)
attributes *De Incarnatione Verbi* to Athanasius. It dates Archibald
Robertson’s second edition to 1893 and the digital publication to
2021-07-01. Neither date is a date of composition. Both excerpts reproduce
the text unchanged, including `ὦν` in §14.2, from Open Greek and Latin’s
[First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

<a id="replay-and-test-a-broader-reading"></a>

## Would the honour reach any prototype?

The question about the painting has a bearing on the Definition
even if we set aside the analogy with the Son. In speaking of the
depicted person, the local account might mean **any** prototype,
with the Word as one example. Whoever fills the second place in the
description of the image would then fill it in the conclusion about
honour, provided veneration is permitted. The original **OPEN**
answer about the Father gives us little reason to prefer one reading
over the other. So far nothing says that the icon depicts him.

In a **counterfactual** [supposition](../dialogues/README.md#commands),
A therefore adds `represents(icon,father)` while retaining permission
to venerate the icon. The broader reading would now support
`honourreaches(icon,father)`. Yet the answer remains **OPEN**.
The implemented rule names the Word in both premise and conclusion,
and nothing denies that the honour reaches the Father. Neither sign
follows in this fragment. The counterexample shows the limit of the
rule, leaving the historical reach of the Definition undecided.

### Could two names for the same sitter give different answers?

The Father trial gives the icon a second sitter while keeping the
original attribution. A closer rival leaves us with a Christ icon
throughout. If we call the sitter the child Mary bore and identify
him with the Word, can we change his name as we could in the
argument about suffering?

To see what difference the name makes, we need to keep the rival
accounts of the icon separate. Following the
[guide to alternative assignments](../research/observations.md),
we use [`assess`](../../casaubon/observations.py) to derive the
consequences of each assignment on its own. Its grants supply the
entire input for that row. The five columns of answers show what
we can learn from those consequences by asking the same questions
each time.

**Registered** takes all four grants of `787`. **Unnamed** omits only
`represents(icon,word)` on the assumption that we can still recognise
the icon as belonging to the class of images we may venerate. This
abstracts from the [usual meaning of `icon`](../dialogues/README.md#what-the-results-mean).
**Child** gives the sitter a name by adding `represents(icon,child)`
to Unnamed. **Identified** adds `sameperson(child,word)` to Child.
I borrow just that premise from the mapping of
[`431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The [catalog excerpt `cyril-birth`](../../sources/catalog.json#L95-L109)
concerns the origin of divinity and supplies no such identification.

**Permission withheld** reverses the emphasis. We retain the editor’s
choice of sitter and drop only permission to venerate from Registered.
Like the Father supposition, this is a stress test. All five assignments
retain depictability and the denial of *latria*.

| Assignment | Veneration | Latria | Depicts Word | Honour to Word | Honour to child |
| --- | --- | --- | --- | --- | --- |
| Registered | supported | opposed | supported | supported | open |
| Unnamed | supported | opposed | open | open | open |
| Child | supported | opposed | open | open | open |
| Identified | supported | opposed | open | open | open |
| Permission withheld | open | opposed | supported | open | open |

The first four rows agree about both acts, yet only Registered
supports honour reaching the Word. None of the five opposes it.
Most telling are the identical answers for Unnamed, Child and
Identified. By the third of these we know both whom the picture
shows and who that child is. What we still lack is a rule allowing
us to say of the picture that it shows the Word. Pooling these
grants with Registered would supply the very premise at issue and
hide the difficulty.

### Which rule could the evidence distinguish?

The contrast between Registered and the two omissions already has
an explanation in
[`VerdictJoin.SplitHonour`](../../agda/KnowledgeOrder.agda#L900-L931).
This Agda proof shows that permission to venerate the icon and its
representation of the Word each leave the question of honour reaching
him open, whereas together they support it. Unnamed and Permission
withheld repeat that argument with irrelevant grants retained.

Identified raises a difficulty the proof leaves untouched. Perhaps
we should be free to change the name of the sitter in the description
of the portrait. Or perhaps the honour can reach the child under the
name we have already given him. These readings of the Definition
summary suggest two **hypothetical** extensions, each tested separately
outside the registry.

* **Identity** allows depiction of the child together with the personal
  identification to yield `represents(icon,word)`. The existing rule then
  carries honour to the Word if veneration is permitted.
* **Any sitter** pairs permission with `represents(icon,p)` to yield
  `honourreaches(icon,p)` for each of the five `Person` names. This
  preserves the name used for the sitter. It adds no substitution.

To tell the readings apart we would need a portrait described under
another name. The closure of **all 22 documents**, the set of signed
claims derivable from them together, contains just one affirmative
representation, of the Word. By monotonicity, removing documents can
never supply the missing depiction of the child or any other alternative
representation. Identity therefore has no occasion to act, and the
only instance of Any sitter that could apply is the one we already
have.

Could the new rules make a difference several inferences later?
By the [least closure argument](../laws/KnowledgeOrder.md#which-valuations-count-as-models),
adding rules preserves a given closure exactly when, for each added
rule whose premises it contains, it already contains the conclusion.
The condition is necessary because the enlarged set of rules allows
that inference. Conversely, if the condition holds, the old closure
is closed under all the rules, so the new least closure lies inside
it. Keeping the old rules gives the reverse inclusion.

Thus even a reader who could observe **every signed consequence** of
every selection of whole documents, including the empty one, could
distinguish neither extension from the registered rules. The
[whole-document pooling theorem](../research/theory.md#one-theorem-about-all-selections)
alone concerns a fixed rule set. Here the rules vary, and the scarcity
of depictions in the local inventory lets us apply the least closure
argument to every selection.

Identified supplies just the depiction the documents lack. Alongside
it we need only permission to venerate the icon and the identification
of the child with the Word. Depictability and the denial of *latria*
enter none of the three arguments. In this reduced exchange A asks
where the honour goes under each name.

~~~text
A + permitted(veneration,icon)
A + represents(icon,child)
A + sameperson(child,word)
A ? honourreaches(icon,word)
A ? honourreaches(icon,child)
~~~

| Rules | Honour to Word | Honour to child |
| --- | --- | --- |
| Registered alone | open | open |
| With Identity | supported | open |
| With Any sitter | open | supported |

Only the first row reports dialogue answers. Identity lets us
describe the portrait afresh as an image of the Word, so the existing
rule can carry the honour to him. Any sitter carries the honour to
the child under the very name used in the description. Neither
extension supports both conclusions.

Deleting permission or the child depiction leaves both answers open
throughout. Without the personal identification the first two rows
coincide. The two questions also do distinct work. If we ask only
about the Word, Any sitter agrees with the registered rule. If we ask
only about the child, Identity agrees with it. The trial is therefore
minimal under deletion for separating the three accounts by these
answers.

The choice lies in how we read “the depicted person” in the
[local account](../../sources/08-images/README.md#L15). Does the
attribution follow the sitter across names, or preserve the name
attached to the image? Agreement about venerating the icon leaves
that choice unresolved. Athanasius’s account of renewal supplies no
rule for transferring cultic honour, and neither alternative changes
§14.2 or establishes what the council intended.

## Reproduction

The portrait example above displays §14.2 and starts a fresh session
with only the four grants of `787` and no private readings or
commitments. For the reduced Identified exchange, start a separate
`python3.12 -B dialogue.py` session without documents, grants or
readings. A’s three commitments leave both questions open under the
registered rules.

From the repository root, the commands below show the empty catalog
result for case 08, the four grants and one inference of `787`, and
the five judgments of the [original exchange](../../sources/08-images/dialogue.txt).
The last source command checks the separate Ephesus inference. The
[offline test](../../tests/test_foundations_honour.py) checks the assignments
and the two hypothetical extensions. These trials have no Agda answers.

```sh
python3.12 -B -m casaubon catalog --case 08
python3.12 -B -m casaubon source 787
python3.12 -B -m casaubon run 08
python3.12 -B -m casaubon source 431 'suffered(word,human)'
python3.12 -B -m unittest tests.test_foundations_honour
```

In a fresh `python3.12 -B dialogue.py` session without documents,
commitments or private readings, the first eight moves reproduce lines
2–9 of the original exchange. The remaining moves are hypothetical.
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

To isolate the effect of adding the Father as a sitter, keep only
`use 787`, the first Father question and the block from `push` through
`pop`. The `+` move reports the premise’s status before adding it.
The final `pop` removes the trial commitment.

### Does depictability identify this icon’s prototype?

The Father trial retains all four grants of `787`, including the
editor’s choice of a Christ icon. To see whether we can recover
that choice from permission and depictability alone, start a **fresh**
`python3.12 -B dialogue.py` session without documents, commitments or
private readings. In this hypothetical control each `+` records A’s
own commitment.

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

If permission to venerate this icon and Christ’s depictability
identified the sitter, the first attempt would succeed. It reports
`BLOCKED  honour needs represents(icon,word)`. A blocked rule by
itself tells us only what that rule lacks. The separate question
returns **OPEN**, establishing that neither sign follows in this
fragment. Once A supplies the missing depiction, `honour` **APPLIES**
and `honourreaches(icon,word)` is **SUPPORTED**. After `pop` the
answer returns to **OPEN** although permission and depictability
remain.

## What the certificate covers

[Answers 71–75](../../agda/Sessions.agda#L936-L991) cover the five typed
judgments in the original exchange. The two grounds for opposition
with which we began appear in answers 71 and 73. In 71 the proof
affirms Christ’s depictability against the questioner’s denial. In
73 `proof-6` derives the signed denial of permission for `latria`.
A different proof, `absent-5`, maps any derivation of the affirmation
to the empty type. This is constructive negation of derivability.

The last two answers show how far we can follow the honour. In
answer 74, `proof-8` applies
[`rule-honour`](../../agda/Councils.agda#L370-L373) to the two
Definition grants that tell us whom this icon depicts and that we
may venerate it. Together they carry the honour to the Word. Answer
75 excludes derivations of both signs for the Father in this context.

The [forward search](../../casaubon/dialogue.py#L109-L138) and the
[certificate generator](../../casaubon/certify.py#L1-L14) work from
the same grants and rules, though the generator searches backwards.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The type diagnostics and the extra trial moves have no separate
answers in that certificate. We know where the honour goes in the
editor’s example. How far the Definition licenses us to generalise
from it remains a question for the reader of the council.
