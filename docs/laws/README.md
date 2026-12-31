# What can a proof tell us about a reading?

“For what is unassumed is unhealed.” In this
[local translation of a clause from Gregory of Nazianzus’s Letter 101](../../sources/catalog.json#L191-L205),
to *assume* something is to take it on in becoming human. If Christ
left out the human mind, could he have healed it?

The word *what* matters here. In the
[account of the surrounding argument](../studies/12-gregory.md#read-the-maxim),
Gregory distinguishes the intellect, our power of thought, from the
soul. The editor therefore applies the clause to the intellect in
its own right. Casaubon records this reading as `requires(intellect)`.
The [mapping of the wider letter](../../sources/12-gregory/case.json#L8-L11)
also credits Gregory with saying that Christ took a human mind.
Can we reach that conclusion without borrowing it from the rest
of the letter?

In the [trial dialogue](../../sources/12-gregory/dialogue.txt#L2-L13),
a fictional speaker called Reader accepts the editor’s reading
and adds a second premise, the hope that the intellect is
healed. The question about Christ’s mind remains **OPEN** because
these premises and rules give Reader grounds for neither answer.
The [healing rule](../../agda/Councils.agda#L316-L319) gives us
no way to infer from healing that Christ took a human mind.

To see which way the rule works, Reader temporarily admits the
objection `Reader - mind(word)`. Here `word` names Christ, the Word
of God, and the minus sign explicitly denies that he took a human
mind. On the editor’s reading it follows that the intellect is
unhealed. Reader still affirms healing, so the answer is **BOTH**.
A denial here does not prove that an affirmation is impossible.

Reader could also keep that hope and [deny healing directly](Healing.md).
We would see **BOTH** again. To tell whether Gregory’s clause did
any work, we need the proof.

Agda is a program that checks each step of a proof against its
premises and rules. In [Reports.conflict](../../agda/Healing.agda#L9-L39),
the comma in the last line separates the two sides of the clash.
On the left, `given (keep hope)` preserves Reader’s affirmation.
On the right, `rule-healing` derives the denial from the editor’s
reading (`keep premise`) and the objection (`denyMind`).

The proof shows where the editor’s reading matters. It leaves
open whether Gregory meant *what* to cover each part of humanity.
If he meant humanity only as a whole, we can withhold
`requires(intellect)`. Even with the objection in place, the trial
now supports only Reader’s affirmation of healing.

## Which assumptions matter?

Suppose Reader keeps the first two premises and a second speaker
supplies only the objection. Pooling their evidence lets us deny
that the intellect is healed. Neither speaker can make that
argument alone.

| Question | What the proof keeps track of |
| --- | --- |
| [Can new evidence undo an earlier proof?](KnowledgeOrder.md) | Keeping every earlier premise preserves the derivation. The answer can still change if we also learn grounds for the opposite claim. |
| [What survives a conversation?](Conversation.md) | A premise belongs to a speaker. What the speakers can establish together may exceed what each can establish alone. |
| [Does employing help imply needing it?](Patterns.md#does-a-maker-need-the-powers-he-employs) | Philo’s account of creation tests which relations a comparison between passages has to preserve. |

## How much survives a simpler model?

When we compare two arguments, we may want to keep only what
both establish. In the [fourth witness](../patterns/README.md),
two diagrams use the same three names. Both show someone pointing
to *c*, but in one diagram it is *a* and in the other it is *b*.
Choosing either name would credit one diagram with an arrow it
lacks. A fourth point records the pair of answers.

* [Patterns](Patterns.md) shows how shrinking a diagram can preserve
  the answer to “Is there a recipient?” yet lose a particular choice
  of recipient when we map it back.
* [The fourfold comparison](Fourfold.md) asks where two arrows meet.
  In a chain, the middle point both receives and sends an arrow.
  Which neighbours must we count to see both roles?
* [Origins](Origins.md) asks whether one expression can preserve
  two accounts of a source. Can we pair the participants if one
  account describes a single source and the other a joint one?

The [worked example from Augustine](../README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
follows a Latin phrase about one source to a proof that the Spirit
proceeds from the Son. The crucial step is identifying whom Augustine
counts together. The [Agda index](../../agda/README.md) links the
guides to the formal statements and explains
[what the checker establishes](../../agda/README.md#what-the-check-establishes).
