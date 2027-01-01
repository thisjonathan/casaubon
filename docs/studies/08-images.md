# Nicaea II · Where does the honour go?

When the faithful venerate an icon of Christ, who receives the
honour? The local account of the Second Council of Nicaea gives
the painting and the person different roles. The icon is the
**object of veneration**. The honour passes to its **prototype**,
the person it depicts.

Suppose two readers agree that the portrait shows Christ. One
calls him the Word, the Son of God. The other calls him the
child Mary bore. Even if both agree that the child is the Word,
only the first description lets Casaubon trace the honour to him.
To see why the name matters, consider what we can say about the
picture before we name the sitter.

<a id="read-the-two-passages-separately"></a>

## Two grounds for opposition

The [local account](../../sources/08-images/README.md#L5-L15) of
**Nicaea II, document `787`**, draws on two passages, the
[Definition and the first of the Anathemas concerning holy images](https://www.papalencyclicals.net/councils/ecum07.htm).
The anathema concerns whether Christ can be depicted in his
humanity. The Definition concerns what one may do before an
image and where the honour goes.

The external edition was not consulted. The [catalog](../../sources/catalog.json)
has no Greek or Latin transcription or gloss for this key, so
we cannot tell how the council worded the transfer or whether
it specified a prototype. We can see where the editor chose one.
The table gives the four premises Casaubon accepts from this
reading, called *grants*. The sign `!` marks a denial.

| Local locator | Reading | Direct signed grants |
| --- | --- | --- |
| [Images, anathema 1](../../sources/08-images/case.json#L13-L15) | Christ can be depicted in his humanity. | `depictable(word,human)` |
| [Definition, honour of a Christ icon](../../sources/08-images/case.json#L8-L12) | The summary follows the list of figures through the discussion of honour and reserves adoration for the divine nature. The editor selects one representative image of Christ. | `represents(icon,word)`, `permitted(veneration,icon)`, `!permitted(latria,icon)` |

Twice the speaker A gets the answer **OPPOSED**, meaning that
only the opposite of the claim in question follows. The two
answers differ in who supplies the denial.

When A asks `!depictable(word,human)`, the denial is in the
question. Asking commits A to nothing, and the anathema as read
here affirms that Christ can be depicted in his humanity. When
A asks whether adoration of the icon is permitted,
`permitted(latria,icon)`, the denial comes from the editor’s
reading of the Definition. That Christ can be depicted tells us
neither how to treat a particular portrait nor whom it depicts.

<a id="follow-the-argument-places"></a>

## The icon changes places

In `permitted(veneration,icon)` the first place tells us which
act is permitted and the second tells us its object. Veneration
and adoration (*latria*) both belong to the category `Cult`.
Change the act and the answer changes from **SUPPORTED** to
**OPPOSED**. Try changing the object to the Word and we get no
verdict. The [signature](../../casaubon/corpus.py#L12-L50), which
specifies what belongs in each place, requires an `Image` there.
In `permitted(veneration,word)` we have given it a person.

How, then, can the Word receive the honour? Keep the icon as
the object of veneration and ask whose portrait it is. In
`represents(icon,word)` the icon comes **first**, leaving the
second place for the `Person` it depicts. The
[rule `honour`](../../casaubon/corpus.py#L90-L92) joins this
description to the permission to venerate that very icon. Its
conclusion, `honourreaches(icon,word)`, tells us who would
receive the honour if someone venerated the icon. The permission
still concerns the painting. Neither premise tells us whether
anyone actually venerated it.

### Can we cite one passage for both answers?

In this shortened [exchange](../../sources/08-images/dialogue.txt),
A asks whether Christ’s depictability is denied and then calls
for the argument about honour. Omitting the intervening questions
about worship makes the two moves look like steps in a single
argument.

~~~text
use 787
A ? !depictable(word,human)
A by honour
~~~

The council record opposes the denial and supports the inference.
Yet the argument about honour still succeeds if we keep only
the Definition as mapped here. It supplies both permission and
the sitter, even though it leaves the first question open.
Conversely, the anathema alone opposes the denial but supplies
neither premise for honour, leaving its destination open. Each
answer has a citation, yet neither passage can serve as
[one fixed citation](../research/theory.md#a-criterion-for-a-fixed-selection)
for both.

What do we gain by citing the council as a whole? We can now
cite the anathema’s answer alongside any of the Definition’s
four answers, three given directly and one inferred. That makes
**four new pairs** of arguments and **no new inference**. Here
the [supplier theorem](../research/theory.md#one-theorem-about-all-selections)
has a simple application. The only passage that supplies the
sitter already supplies permission, so it can complete the
argument on its own.

This count treats an argument as a signed conclusion together
with its minimal grounds, the grants left once we remove
everything dispensable. Each of the five answers has just one
such proof. A pair in the [full dual](../research/agreement-topology.md#which-loops-survive-a-merger)
records two arguments available from a single record. None of
the other 21 documents supplies any of these answers, so joining
the passages changes no agreement with another document, whether
we require shared grounds or allow different proofs.

The result depends on where we put the **editor’s choice of a Christ icon**.
The [source note](../../sources/08-images/README.md#L7-L15) calls
it a chosen instance. A reader who finds a general direction
about images in the Definition might keep permission there and
cite the identification of this sitter separately. Now only
pooling brings the two premises together, and honour reaching
the Word is the sole new conclusion. The anathema still plays
no part in that inference. To decide between the readings we
would need to see whether the Definition identifies the image
under discussion or leaves the example to the reader.

### Can we change the name of the person?

Why might we expect a change of name to preserve an argument?
In the [Ephesus study](04-ephesus.md), the editor reads Cyril’s
second letter (`431`) as identifying Mary’s child with the Word.
Given `sameperson(child,word)` and `suffered(child,human)`, the
rule `passion` yields `suffered(word,human)`. The two names pick
out one sufferer, and under either description he suffers in
his humanity.

Putting the icon in the child’s place would give us
`sameperson(icon,word)` and `suffered(icon,human)`. Both require
a person in first place, even though `human` has the right sort,
`Nature`, in the second formula. An icon can depict the sufferer
without suffering itself. The closer parallel with Cyril would
keep the painting fixed and change the name of its sitter.

## If the Son is the Father’s image, does the honour go further?

In [*On the Incarnation* §14.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L269-L271)
dirt has obscured a portrait on wood. To renew it on the same
material, the sitter must return. The clause *οὗ καὶ ἔστιν ἡ μορφή*
(“whose likeness it is,” my tentative local gloss) tells us who
must come without giving a proper name or granting permission to
venerate the wood. The local §14.1 breaks off at `ἀνατυ`.

In [§14.2](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L272-L273)
Athanasius of Alexandria calls the very person who comes an image.

> Υἱός, εἰκὼν ὦν τοῦ Πατρός, παρεγένετο

My tentative local gloss is “the Son, being the image of the Father,
came.” Athanasius speaks here in his own voice. The two sayings
he attributes to Christ come later, both marked as quotations
in the XML.

If we follow the word “image” from the portrait to the Son,
we might give him the part of the damaged painting. Yet “being
the image of the Father” describes the subject of “came”. To
find the counterpart of the damaged portrait we need the purpose
clause that follows. The Son came to renew the human being made
after him. The Son bears the Father’s likeness, but the human
being bears the Son’s. That is why the Son takes the sitter’s
part.

Could the Father then be a second prototype? A reader might
reason that if honour passes from the painting to the Son, it
should pass on to the Father whose image the Son is. The Son
would first receive the honour paid to the icon and then, as
an image himself, convey it to the Father. Athanasius’s account
of renewal gives us the likeness on which this argument depends.
It leaves us to explain why honour should travel that way.

In this **hypothetical** argument I take the Son as `word`. The
first two questions try to express both relations in the same terms.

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

The painting depicts the Word, so `represents(icon,word)` is
**SUPPORTED**. But `represents(word,father)` is **ILL-TYPED**.
In `represents(Image,Person)` the Word can occupy only the
sitter’s place. Restoring `icon` to the first place gives us a
valid question at the cost of changing its subject. Does the
painting itself depict the Father?

That question is **OPEN**. Neither affirmation nor denial follows
in this fragment. Honour reaching the Word is **SUPPORTED**, while
honour reaching the Father remains **OPEN**. To go further by way
of the Son we would need a reason why honour should also pass
along the relation Athanasius describes. The type error settles
nothing about the truth of his description or its influence on
the council.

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

If the painting itself depicted the Father, we could ask whether
honour reaches him without going by way of the Son. On a broader
reading of the Definition, the Word is only an example and honour
goes to **any** person the icon depicts whenever veneration is
permitted.
The open verdict about the Father fits this reading too, since
we have no grounds so far for saying that the icon depicts him.

In a **counterfactual** [supposition](../dialogues/README.md#commands),
A adds `represents(icon,father)` while keeping permission to
venerate the icon. The broader reading would now support
`honourreaches(icon,father)`. The answer remains **OPEN** because
the registered rule names the Word in both premise and conclusion
and nothing denies that honour reaches the Father. This tells us
how narrowly the rule is drawn. The historical reach of the
Definition remains undecided.

### Could two names for the same sitter give different answers?

The Father trial gives the icon a second sitter while keeping
the first. We can now try the closer parallel with Cyril. Let
the picture remain a portrait of Christ throughout, but describe
him as the child Mary bore.

To see whether the name makes a difference, we need to keep
the descriptions separate. Following the
[guide to alternative assignments](../research/observations.md),
we give each row its own set of grants. For each of the five
questions, [`assess`](../../casaubon/observations.py) reports what
follows from that row alone under the registered rules.

Starting with all four grants of `787` (**Registered**), I remove
only `represents(icon,word)` to get **Unnamed**. I assume we can
recognise an image we may venerate without identifying its sitter,
departing here from the [usual meaning of `icon`](../dialogues/README.md#what-the-results-mean).

**Child** adds `represents(icon,child)` to Unnamed. **Identified**
adds `sameperson(child,word)` to Child. I borrow just that premise
from the mapping of
[`431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The [catalog excerpt `cyril-birth`](../../sources/catalog.json#L95-L109)
concerns the origin of divinity and supplies no such identification.

For the converse trial, **Permission withheld**, I go back to
Registered and remove only permission to venerate, leaving the
sitter in place. All five rows retain Christ’s depictability
and the denial of *latria*.

| Assignment | Veneration | Latria | Depicts Word | Honour to Word | Honour to child |
| --- | --- | --- | --- | --- | --- |
| Registered | supported | opposed | supported | supported | open |
| Unnamed | supported | opposed | open | open | open |
| Child | supported | opposed | open | open | open |
| Identified | supported | opposed | open | open | open |
| Permission withheld | open | opposed | supported | open | open |

The middle three rows look identical even though by **Identified**
we know both whom the portrait shows and who that child is.
The column to watch is **Depicts Word**. No rule lets us use the
child’s identity to redescribe the painting. Pooling these grants
with Registered would conceal the gap by supplying the very
description at issue.

Although the first four rows agree that we may venerate the icon
and may not adore it, only Registered carries the honour to the
Word. The last row shows why naming him alone also falls short.
None of the five gives grounds for denying that honour reaches him.

### Which rule could the evidence distinguish?

The two omissions illustrate the Agda proof
[`VerdictJoin.SplitHonour`](../../agda/KnowledgeOrder.agda#L900-L931).
Permission to venerate the icon and the statement that it depicts
the Word together support honour reaching the Word. Either premise
alone leaves the question open. The other grants in Unnamed and
Permission withheld play no part in that inference.

Identified poses a different difficulty. Must we redescribe
the portrait before the honour can reach the Word, or can it
reach the child under the name we have already given him?
I test two **hypothetical** extensions separately, outside the
registry.

* **Identity** takes the depiction of the child and the identification
  of the child with the Word to yield `represents(icon,word)`. The
  existing rule then carries honour to the Word if veneration
  is permitted.
* **Any sitter** pairs permission with `represents(icon,p)` to yield
  `honourreaches(icon,p)` for each of the five `Person` names. The
  rule keeps the sitter’s name throughout and adds no substitution.

The documents themselves cannot decide between these rules.
Even the **closure of all 22 documents**, everything we can
derive from their combined grants, contains only one affirmative
statement about whom an image depicts. It names the Word.
Removing documents can only remove grounds for an inference.
So Identity always lacks the depiction of the child, and the
only instance of Any sitter that can apply already belongs to
the registered rules.

Could a difference emerge several steps later? The
[least closure argument](../laws/KnowledgeOrder.md#which-valuations-count-as-models)
gives a test for adding rules. Whenever the old closure contains
all the premises of a new rule, it must already contain the
conclusion. Otherwise the rule immediately adds something.
If the test succeeds, every step we can take from the old
closure stays inside it, however many times we apply the rules.
And since we keep the old rules, we lose nothing either.

A reader who could observe **every signed consequence** of
every selection of whole documents, including the empty one,
could therefore distinguish neither extension from the registered
rules. The [whole-document pooling theorem](../research/theory.md#one-theorem-about-all-selections)
holds the rules fixed. Here the rules vary, and the single
depiction in the collection lets us check the closure condition
for every selection.

Identified supplies the missing depiction. We can drop Christ’s
depictability and the denial of *latria* since neither enters any
of the three arguments. In the reduced exchange A accepts three
premises (`+`) and asks where the honour goes under each name (`?`).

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

Only the first row reports dialogue answers. The two proposed
rules each support one answer, but for different reasons.
Identity changes the description of the portrait, so the
existing rule can carry honour to the Word. Any sitter keeps
the description and carries honour to the child.

No move can be dropped if these answers are to distinguish all
three accounts. Without permission or without the depiction of
the child, both questions stay open throughout. Without the
identification, Identity gives the same answers as the registered
rules. Asking only about the Word would hide the effect of Any
sitter, while asking only about the child would hide the effect
of Identity.

Return to “the depicted person” in the
[local account](../../sources/08-images/README.md#L15). Our two
readers agree about which icon they may venerate. Does the honour
follow the sitter across names, or does it reach him under the
name attached to the portrait? Athanasius’s account of renewal
supplies no rule for transferring cultic honour. Neither proposal
changes the reading of §14.2 or establishes what the council intended.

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

If those two commitments identified the sitter, the first attempt
would succeed. Instead we get `BLOCKED  honour needs represents(icon,word)`.
That tells us what this rule lacks. To exclude another route to
the conclusion we need the separate question, which returns
**OPEN**. Neither sign follows here. Once A supplies the depiction,
`honour` **APPLIES** and `honourreaches(icon,word)` is **SUPPORTED**.
After `pop` the answer returns to **OPEN** even though permission
and depictability remain.

## What the certificate covers

[Answers 71–75](../../agda/Sessions.agda#L936-L991) cover the five
typed judgments in the original exchange. The two **OPPOSED**
answers show why the certificate checks both sides of a question.
In answer 71 A asks about a denial and the proof affirms Christ’s
depictability. In answer 73 A asks whether adoration is permitted.

The two parts of `answer-73 = absent-5 , proof-6` do different
work. First, `absent-5` shows that any derivation of permission
for `latria` in this context would lead to an impossibility,
the empty type. This is constructive negation of derivability.
It takes a separate proof, `proof-6`, to derive the signed denial
of permission from the editor’s reading of the Definition.

In answer 74, `proof-8` applies
[`rule-honour`](../../agda/Councils.agda#L370-L373) to two grants
from the mapping of the Definition. We already know from
`proof-3` in answer 72 that we may venerate the icon. Here
`proof-7` identifies the person that same icon depicts. The
two proofs together tell us why the honour reaches the Word.
For the Father, answer 75 excludes derivations of both signs
in this context.

The [forward search](../../casaubon/dialogue.py#L109-L138) and the
[certificate generator](../../casaubon/certify.py#L1-L14) work
from the same grants and rules, though the generator searches
backwards. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The type diagnostics and extra trials have no separate answers
in that certificate. The proof about honour begins with the
editor’s choice of a Christ icon. Whether the Definition warrants
extending that example to any prototype remains a question for
readers of the council.
