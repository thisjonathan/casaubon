# What can a proof tell us about a reading?

“For what is unassumed is unhealed.” In this
[local translation of a clause from Gregory of Nazianzus’s Letter 101](../../sources/catalog.json#L191-L205),
to *assume* something is to take it on in becoming human. Gregory
is asking how Christ could restore our humanity if he left part of
it out. Does the word *what* let us argue about the human mind
in particular?

The [account of the surrounding argument](../studies/12-gregory.md#read-the-maxim)
gives us a reason to try. Gregory distinguishes the intellect, our
power of thought, from the soul. The editor therefore treats the
intellect as something whose own healing requires Christ to have
taken it on. Casaubon records that choice as `requires(intellect)`.
The [mapping of the wider letter](../../sources/12-gregory/case.json#L8-L11)
also affirms that Christ took a human mind. Can we reach that
conclusion without borrowing it from the rest of the letter?

In the [trial dialogue](../../sources/12-gregory/dialogue.txt#L2-L13),
a fictional speaker called Reader accepts the editor’s premise and
adds a second one, the hope that the intellect is healed. The question
about Christ’s mind remains **OPEN** because these rules give Reader
grounds for neither answer. The force of the
clause appears when Reader temporarily accepts the objection
`Reader - mind(word)`. Here `word` names Christ, the Word of God,
and the minus sign records an explicit denial that he took a human
mind. The [healing rule](../../agda/Councils.agda#L316-L319) combines
that denial with the editor’s premise to conclude that the intellect
is unhealed. Reader still has the original hope.

Agda is a program that checks proofs. You can read the proof of
[Reports.conflict](../../agda/Healing.agda#L9-L39) by following the
comma in its last line. On the left, `given (keep hope)` says that
the trial retains Reader’s affirmation of healing. On the right,
`rule-healing` uses the retained premise (`keep premise`) and the
objection (`denyMind`) to establish the denial. Together they explain
**BOTH**, the answer to the question about healing. A denial here
can stand alongside an affirmation. It does not prove that an
affirmation is impossible.

Agda checks that these two arguments work from the stated premises.
Whether Gregory meant the clause to apply to each part of humanity
remains a question for the reader. If it concerns humanity only as
a whole, we can withhold `requires(intellect)`. Even with the objection
in place, only Reader’s affirmation of healing survives. Yet Reader
could also keep that affirmation and [deny healing directly](Healing.md)
for the sake of argument. We would see **BOTH** again. Only by
tracing the denial can we tell whether the clause did any work.

## Which assumptions matter?

| Question | What the proof keeps track of |
| --- | --- |
| [Can new evidence undo an earlier proof?](KnowledgeOrder.md) | Keeping every earlier premise preserves the derivation. The answer can still change if we also learn grounds for the opposite claim. |
| [What survives a conversation?](Conversation.md) | A premise belongs to a speaker. What the speakers can establish together may exceed what each can establish alone. |
| [Does employing help imply needing it?](Patterns.md#does-a-maker-need-the-powers-he-employs) | Philo’s account of creation tests which relations a comparison between passages has to preserve. |

## How much survives a simpler model?

The [fourth witness](../patterns/README.md) begins with a puzzle.
Two diagrams each use three names. Why might we need a fourth point
to represent what they have in common?

* [Patterns](Patterns.md) asks what we can recover after shrinking
  a diagram and mapping it back.
* [The fourfold comparison](Fourfold.md) asks when two arrows can
  meet at the same point and why their direction matters.
* [Origins](Origins.md) asks when two descriptions of a source can
  come from a single expression that preserves the participants.

These guides explain individual arguments. The [Agda index](../../agda/README.md)
links them to machine-checked statements and describes
[what the checker establishes](../../agda/README.md#what-the-check-establishes).
The [worked example from Augustine](../README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
goes all the way from Latin wording to one such certificate.
