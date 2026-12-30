# Nicaea II · Where does the honour go?

In the local account of Nicaea II, the icon is the object of
veneration, yet the honour goes to the person depicted. How far
can we follow the argument if we leave the sitter unnamed?

So long as we keep the editor’s permissions, we may still venerate
the image but may not adore it. To follow the honour we need a
further premise about the prototype, the person this particular
icon represents. In Casaubon even the **name** we give the sitter
matters. The rule carries the honour to the Word if we say the
icon depicts him. If we say instead that it depicts the child
Mary bore, the rule cannot take that step, even when we identify
the child with the Word.

<a id="read-the-two-passages-separately"></a>

## Two grounds for opposition

The [local account](../../sources/08-images/README.md#L5-L15) of
**Nicaea II, document `787`**, draws on two passages, the
[Definition and the first of the Anathemas concerning holy images](https://www.papalencyclicals.net/councils/ecum07.htm).
The external edition was not consulted, and the [catalog](../../sources/catalog.json)
contains no Greek or Latin transcription or accompanying gloss for
this key. We cannot tell from the summary how the council worded
the transfer of honour or whether its wording requires a particular
prototype. The editor’s choice is visible in the four premises,
or grants, drawn from the two passages. Each carries a sign, with
`!` marking a denial.

| Local locator | Reading | Direct signed grants |
| --- | --- | --- |
| [Images, anathema 1](../../sources/08-images/case.json#L13-L15) | Christ can be depicted in his humanity. | `depictable(word,human)` |
| [Definition, honour of a Christ icon](../../sources/08-images/case.json#L8-L12) | The summary follows the list of figures through the discussion of honour and reserves adoration for the divine nature. The editor selects one representative image of Christ. | `represents(icon,word)`, `permitted(veneration,icon)`, `!permitted(latria,icon)` |

Twice the dialogue answers **OPPOSED**, meaning that only the
opposite of the claim in question follows. Where does the denial
enter each exchange? With `!depictable(word,human)` the speaker A
asks whether the Word’s depictability in his humanity is denied.
Asking commits A to nothing. The mapping of the anathema affirms
that the Word can be depicted in that respect. When A asks whether
adoration of the image is permitted, `permitted(latria,icon)`,
the denial comes from the mapping of the Definition.

Of these two questions, the first concerns Christ and the second
an act directed towards the image. That Christ can be depicted
settles neither which act the image may receive nor where the
honour goes.

<a id="follow-the-argument-places"></a>

## The icon changes places

In `permitted(veneration,icon)` the icon occupies the second
place as the object of veneration. Since veneration and adoration
both belong to the sort `Cult`, we can substitute one for the other
in first place. The verdict changes from **SUPPORTED** to **OPPOSED**.
Putting `word` in place of the icon yields no verdict at all. The
[signature](../../casaubon/corpus.py#L12-L50) requires an `Image`
there, so `permitted(veneration,word)` fails before either sign can
be considered.

How, then, does the Word enter the argument? The
[rule `honour`](../../casaubon/corpus.py#L90-L92) combines permission
to venerate the icon with a statement about whom that same icon
depicts. In `represents(icon,word)` the icon comes **first** and
the second place belongs to a `Person`, the prototype. The conclusion
`honourreaches(icon,word)` keeps the image from which the honour
passes and the person it reaches in that order. Neither depictability
nor the exclusion of *latria* enters the inference, and permission
supplies no evidence that anyone performed the act.

### Can we cite one passage for both answers?

Read the [exchange](../../sources/08-images/dialogue.txt) with
the intervening questions about worship left out. A asks whether
Christ’s depictability is denied and then calls for the argument
about honour.

~~~text
use 787
A ? !depictable(word,human)
A by honour
~~~

The council record opposes the denial and supports the inference.
It would be easy to read the first answer as grounds for the second.
Yet if we cite only the Definition as mapped here, the denial remains
open and the argument about honour still succeeds. With the anathema
alone we can oppose the denial, but the rule lacks both premises
and the destination of honour remains open. Either answer by itself
has a citation. Neither passage can serve as
[one fixed citation](../research/theory.md#a-criterion-for-a-fixed-selection)
for both.

Joining the passages gives us **four new pairs** of arguments and
**no new inference**. The [supplier theorem](../research/theory.md#one-theorem-about-all-selections)
explains why the inference survives separation. The only passage
that names the sitter already supplies the other premise for honour.

To see where the four pairs come from, count each signed conclusion
with its minimal grounds, the grants sufficient to establish it
once we have removed everything dispensable. Here each conclusion
has just one such proof. The Definition supplies three direct answers
and a fourth by inference. The anathema’s single answer about
depictability can now stand beside each of the four in one record.
This is what a pair in the [full dual](../research/agreement-topology.md#which-loops-survive-a-merger)
records. None of the other 21 documents supplies even one of these
five answers, so the merger changes no agreement with another
document, whether we require common grounds or allow different
grounds for the same conclusion.

The result turns on where we put the **editor’s choice of a Christ icon**.
The [source note](../../sources/08-images/README.md#L7-L15) calls
the identification of this sitter a chosen instance. A reader who
takes the Definition to give a general direction about images might
reasonably cite that identification separately. Keep permission in
the Definition and give the example its own record. Now only pooling
brings the two premises together, and honour reaching the Word is
the sole new conclusion. The anathema still contributes nothing to
that inference. To decide how much of the example belongs to the
Definition itself we would need to see whether its wording identifies
the image under discussion or leaves the reader to supply one.

### Can we change the name of the person?

In the [Ephesus study](04-ephesus.md) we reach the Word by a
different route. On the reading of Cyril’s second letter (`431`),
the rule `passion` takes `sameperson(child,word)` together with
`suffered(child,human)` and yields `suffered(word,human)`. Since
the two names pick out one sufferer, we can change the name of
the subject while keeping the human respect fixed.

To make the same argument about the icon and its prototype we
would have to treat the image as a person twice over. Neither
`sameperson(icon,word)` nor `suffered(icon,human)` admits an image
in first place, even though `human` has the required sort `Nature`
in the latter. We can trace honour to the sufferer without making
the icon a sufferer.

## If the Son is the Father’s image, does the honour go further?

The distinction looks less secure when the sitter himself is called
an image. In [*On the Incarnation* §14.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L269-L271)
dirt has obscured a likeness painted on wood. For the image to be
renewed on the same material, the sitter must come again. The relative
clause *οὗ καὶ ἔστιν ἡ μορφή* (“whose likeness it is,”
my tentative local gloss) identifies him by his relation to the
painting. It supplies neither a proper name nor permission to
venerate the wood. The local §14.1 breaks off at `ἀνατυ`.

In [§14.2](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L272-L273)
Athanasius of Alexandria gives the sitter’s part to the Son.

> Υἱός, εἰκὼν ὦν τοῦ Πατρός, παρεγένετο

My tentative local gloss is “the Son, being the image of the Father,
came.” The Greek clause belongs to Athanasius’s argument and
precedes the two sayings he attributes to Christ, both marked as
quotations in the XML. The analogy explains why the Son must come
in person. As the sitter returns for the renewal of his portrait,
so the one called **image** comes to renew the human being made
after him.

A reader intent on following the honour might find a second
relation of image to prototype in the same clause. If honour
passes from the painting to the Son, why stop at the Son when
he in turn images the Father? In this **hypothetical** reading
I take the Son as `word`. The first two questions below try to
express both relations with the same predicate.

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
second, `represents(word,father)`, is **ILL-TYPED**. Where the
predicate `represents(Image,Person)` calls for an image, `word`
names a person. Putting `icon` back in first place gives us a
valid question, but we have changed the subject. We are asking
whether the painting depicts the Father.

That question is **OPEN**, meaning that neither sign follows in
this fragment. The claim that honour reaches the Word is **SUPPORTED**,
while the corresponding claim about the Father remains **OPEN**.
To reach the Father by way of the Son we would need grounds for
thinking that honour follows the relation by which the Son images
the Father. The type error settles nothing about the truth of
Athanasius’s description or its influence on the council.

The [reader guide](../../sources/_texts/first1k/README.md) lists
`incarnation` as a reader key, which adds no document or grant.
The [XML header](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L6-L51)
attributes *De Incarnatione Verbi* to Athanasius. It dates Archibald
Robertson’s second edition to 1893 and the digital publication to
2021-07-01. Neither date tells us when Athanasius composed the
work. Both excerpts reproduce the text unchanged, including `ὦν`
in §14.2, from Open Greek and Latin’s
[First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

<a id="replay-and-test-a-broader-reading"></a>

## Would the honour reach any prototype?

Even if we set Athanasius’s analogy aside, the question about
the painting brings out an ambiguity in the local account of the
Definition. The depicted person might be **any** prototype, with
the Word as one example. On that reading, wherever veneration is
permitted, the person named in the description of the image would
also be named as the recipient of honour. The original **OPEN**
answer about the Father does little to distinguish the readings,
since so far nothing says that the painting depicts him.

What if we knew that it did? In a **counterfactual**
[supposition](../dialogues/README.md#commands), A adds
`represents(icon,father)` while retaining permission to venerate
the icon. The broader reading would now support
`honourreaches(icon,father)`. Yet the answer remains **OPEN**.
The implemented rule names the Word in both premise and conclusion,
so the new premise gives us no way to reach the Father. Nor does
anything in the fragment deny that the honour reaches him. The
counterexample locates a limit of the rule, leaving the historical
reach of the Definition undecided.

### Could two names for the same sitter give different answers?

The Father trial gives the icon a second sitter while retaining
the original attribution. A closer rival leaves us with a Christ
icon throughout. If we call the sitter the child Mary bore and
identify him with the Word, can we change his name as we could
in the argument about suffering?

Following the [guide to alternative assignments](../research/observations.md),
we give each account its own set of grants. For each row,
[`assess`](../../casaubon/observations.py) derives the consequences
of those grants alone under the registered rules. The five columns
of answers record what we can observe by asking the same questions
each time.

**Registered** takes all four grants of `787`. In **Unnamed** I
omit only `represents(icon,word)`, assuming that we can still
recognise the icon as belonging to the class of images we may
venerate. This abstracts from the [usual meaning of `icon`](../dialogues/README.md#what-the-results-mean).

**Child** gives the sitter a name by adding `represents(icon,child)`
to Unnamed. **Identified** goes one step further by adding
`sameperson(child,word)` to Child. I borrow just that premise
from the mapping of
[`431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The [catalog excerpt `cyril-birth`](../../sources/catalog.json#L95-L109)
concerns the origin of divinity and supplies no such identification.

In **Permission withheld** we keep the editor’s choice of sitter
and drop only the permission to venerate from Registered. Like
the Father supposition, this is a stress test. All five assignments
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
Why do Unnamed, Child and Identified give exactly the same answers?
By the time we reach Identified we know both whom the picture
shows and who that child is. What we lack is a rule allowing us
to substitute the name of the Word for that of the child in the
description of the picture. Pooling these grants with Registered
would hide the difficulty by supplying the very premise at issue.

### Which rule could the evidence distinguish?

The contrast between Registered and the two omissions is an
instance of the argument in
[`VerdictJoin.SplitHonour`](../../agda/KnowledgeOrder.agda#L900-L931).
The Agda proof separates permission to venerate the icon from the
statement that it depicts the Word. Either premise alone leaves
open whether honour reaches the Word, whereas together they support
that conclusion. Unnamed and Permission withheld retain other
grants, but none that bears on this inference.

The proof leaves the difficulty of Identified untouched. Must we
first redescribe the portrait as an image of the Word, or can the
honour reach the child under the name we have already given him?
These readings of the Definition summary suggest two **hypothetical**
extensions, each tested separately outside the registry.

* **Identity** takes the depiction of the child and the identification
  of the child with the Word to yield `represents(icon,word)`. The
  existing rule then carries honour to the Word if veneration
  is permitted.
* **Any sitter** pairs permission with `represents(icon,p)` to yield
  `honourreaches(icon,p)` for each of the five `Person` names. The
  rule keeps the sitter’s name throughout and adds no substitution.

The difficulty in choosing between these readings is that the
documents give us no portrait under another name. The closure of
**all 22 documents**, the set of signed claims derivable from them
together, contains just one affirmative representation, of the
Word. By monotonicity, removing documents cannot supply a depiction
of the child or any other alternative representation. Identity
therefore lacks a premise, and the only instance of Any sitter
that could apply is the rule we already have.

Could either extension make a difference several inferences later?
By the [least closure argument](../laws/KnowledgeOrder.md#which-valuations-count-as-models),
adding rules preserves a given closure exactly when it already
contains the conclusion of every added rule whose premises it
contains. Necessity follows because the enlarged set of rules
allows each such inference. Conversely, if the condition holds,
the old closure is closed under all the rules, so the new least
closure lies inside it. Keeping the old rules gives the reverse
inclusion.

Even a reader who could observe **every signed consequence** of
every selection of whole documents, including the empty one, could
therefore distinguish neither extension from the registered rules.
The [whole-document pooling theorem](../research/theory.md#one-theorem-about-all-selections)
assumes a fixed set of rules. Here the rules vary, and the scarcity
of depictions in the local inventory lets us apply the least closure
argument to every selection.

Identified supplies just the depiction the documents lack. With
it we need only permission to venerate the icon and the identification
of the child with the Word, since neither depictability nor the
denial of *latria* enters any of the three arguments. In the
reduced exchange A asks where the honour goes under each name.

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

Only the first row reports dialogue answers. The other two each
support one conclusion and leave the other open. The difference
lies in where the sitter’s name enters the inference. Identity
lets us redescribe the portrait as an image of the Word, bringing
it under the existing rule. Any sitter carries the honour to the
child under the very name used in the description.

The trial is minimal under deletion for separating the three
accounts by these answers. Removing either permission or the
depiction of the child leaves both questions open throughout,
while removing the personal identification makes the first two
rows coincide. We need both questions because Any sitter agrees
with the registered rule about the Word and Identity agrees
with it about the child.

The choice turns on how we read “the depicted person” in the
[local account](../../sources/08-images/README.md#L15). Does the
attribution of honour follow the sitter across names, or does it
preserve the name attached to the image? Agreement about venerating
the icon leaves that choice unresolved. Athanasius’s account of
renewal supplies no rule for transferring cultic honour, and neither
alternative changes §14.2 or establishes what the council intended.

## Reproduction

The portrait example above displays §14.2 and starts a fresh session
with only the four grants of `787` and no private readings or
commitments. To reproduce the reduced Identified exchange, start
a separate `python3.12 -B dialogue.py` session without documents,
grants or readings. Under the registered rules both questions
remain open after A’s three commitments.

Run the following commands from the repository root. The first
three show the empty catalog result for case 08, the four grants
and one inference of `787`, and the five judgments of the
[original exchange](../../sources/08-images/dialogue.txt).
The last source command checks the separate Ephesus inference,
while the [offline test](../../tests/test_foundations_honour.py)
checks the assignments and the two hypothetical extensions. The
[passage comparison](../../tests/test_warrant_scope_787.py) checks
the two citations, their union and the separate choice of sitter.
These trials have no Agda answers.

```sh
python3.12 -B -m casaubon catalog --case 08
python3.12 -B -m casaubon source 787
python3.12 -B -m casaubon run 08
python3.12 -B -m casaubon source 431 'suffered(word,human)'
python3.12 -B -m unittest tests.test_foundations_honour
python3.12 -B -m unittest tests.test_warrant_scope_787
```

Start a fresh `python3.12 -B dialogue.py` session without documents,
commitments or private readings. The first eight moves reproduce
lines 2–9 of the original exchange. The rest are hypothetical.
The comments give the expected replies, with each `APPLIES` ending
in `SUPPORTED  honourreaches(icon,word)`.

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

For the shorter comparison that isolates the effect of adding
the Father as a sitter, keep only `use 787`, the first Father
question and the block from `push` through `pop`. The `+` move
reports the premise’s status before adding it, and the final
`pop` removes the trial commitment.

### Does depictability identify this icon’s prototype?

The Father trial retains all four grants of `787`, including the
editor’s choice of a Christ icon. Can we recover that choice from
permission and depictability alone? For this hypothetical control,
start a **fresh** `python3.12 -B dialogue.py` session without
documents, commitments or private readings. Each `+` records A’s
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
identified the sitter, the first attempt would succeed. Instead
it reports `BLOCKED  honour needs represents(icon,word)`. Since
a blocked rule tells us only what that rule lacks, we also need
the answer to the separate question. It returns **OPEN**, establishing
that neither sign follows in this fragment. Once A supplies the
missing depiction, `honour` **APPLIES** and `honourreaches(icon,word)`
is **SUPPORTED**. After `pop` the answer returns to **OPEN** even
though permission and depictability remain.

## What the certificate covers

[Answers 71–75](../../agda/Sessions.agda#L936-L991) cover the five typed
judgments in the original exchange. The two grounds for opposition
reappear in answers 71 and 73. In answer 71 the denial belongs
to the question A asks, while the proof affirms Christ’s
depictability. In answer 73 `proof-6` derives the signed denial
of permission for `latria`. The other half of that answer,
`absent-5`, maps any derivation of the affirmation to the empty
type. This is constructive negation of derivability.

In answer 74, `proof-8` applies
[`rule-honour`](../../agda/Councils.agda#L370-L373) to two grants
from the mapping of the Definition. The grant that permits
veneration names the icon as its object, while the grant that
identifies the prototype names the Word as the sitter. Together
they carry the honour to the Word. For the Father, answer 75 excludes
derivations of both signs in this context.

The [forward search](../../casaubon/dialogue.py#L109-L138) and the
[certificate generator](../../casaubon/certify.py#L1-L14) work from
the same grants and rules, though the generator searches backwards.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The type diagnostics and the extra trial moves have no separate
answers in that certificate.

Without a name for the sitter we can still distinguish veneration
of the icon from adoration. To follow the honour to the Word we
depend on the editor’s choice of prototype. How far the Definition
licenses us to generalise from that choice remains a question for
the reader of the council.
