# What can a proof tell us about a reading?

“For what is unassumed is unhealed.” In this
[local translation of a clause from Gregory of Nazianzus’s Letter 101](../../sources/catalog.json#L191-L205),
to *assume* something is to take it on in becoming human. If Christ
left out the human mind, could he have healed it?

The clause never mentions the mind. Why take *what* to include
the intellect, our power of thought? According to the local
[account of the surrounding argument](../studies/12-gregory.md#read-the-maxim),
Gregory distinguishes the intellect from the soul. On the strength
of that distinction the editor applies the clause to the intellect
in its own right. Casaubon records this reading as `requires(intellect)`.

The [mapping of the wider letter](../../sources/12-gregory/case.json#L8-L11)
also credits Gregory with affirming that Christ took a human mind. Suppose we set that affirmation aside. Could a reader who accepted
the maxim recover Gregory’s conclusion from the healing of the intellect?

In the [trial dialogue](../../sources/12-gregory/dialogue.txt#L2-L13),
a fictional speaker called Reader accepts the editor’s application
of the maxim and adds the hope that the intellect is healed.
Whether Christ took a human mind remains **OPEN**. Under the rules
of the dialogue neither answer follows from these two premises.

Reader then tries a temporary objection, `Reader - mind(word)`.
Here `word` names Christ, the Word of God, and the minus sign
explicitly denies that he took a human mind. On the editor’s
reading, the [healing rule](../../agda/Councils.agda#L316-L319)
now yields a denial that the intellect is healed. Reader still
affirms healing, so the verdict is **BOTH**. A denial here does
not prove that an affirmation is impossible.

Suppose Reader withdraws the objection about the mind and
[denies healing directly](Healing.md), keeping both starting premises.
We would see **BOTH** again for healing, though the mind question
would return to **OPEN**. How can we tell which argument used
Gregory’s maxim?

Agda is a program that checks each step of a proof against its
premises and rules. In [Reports.conflict](../../agda/Healing.agda#L9-L39),
the proof of the first clash, the comma in the last line separates
the two sides. On the left, `given (keep hope)` preserves Reader’s
affirmation.
On the right, `rule-healing` derives the denial from the editor’s
reading (`keep premise`) and the objection (`denyMind`).

When Casaubon generates a proof for the dialogue, Agda takes
the premises Casaubon supplies as given. We still have to compare
those premises with Reader’s words, then ask whether the editor’s
reading does justice to Gregory. The Greek clause quoted in the
catalog leaves open whether *what* covers each part of humanity
separately.

The distinction between soul and intellect could explain why a
body with a soul but no mind would fall short of a whole human
being. On that reading we could agree that Christ took a human
mind while reserving judgment about whether Gregory speaks of
the intellect’s healing separately. If we withhold `requires(intellect)`
in the first trial, the objection about the mind no longer yields
a denial of healing. Reader’s affirmation still stands.

## Which assumptions matter?

If Reader keeps both starting premises and a second speaker
supplies only the objection about the mind, we can derive the
denial of healing only by pooling their premises.

| Question | What the proof keeps track of |
| --- | --- |
| [Can new evidence undo an earlier proof?](KnowledgeOrder.md) | Keeping every earlier premise preserves the derivation. The answer can still change if we also learn grounds for the opposite claim. |
| [What survives a conversation?](Conversation.md) | A premise belongs to a speaker. What the speakers can establish together may exceed what each can establish alone. |
| [Does employing help imply needing it?](Patterns.md#does-a-maker-need-the-powers-he-employs) | Philo’s account of creation tests which relations a comparison between passages has to preserve. |

## How much survives a simpler model?

What can we keep when we compare two accounts of origins?
In the [fork and chain diagrams](../patterns/README.md), both
accounts give *c* a source. The fork names *a* and the chain
names *b*. Choosing either would credit one diagram with an
arrow it lacks. A fourth point alongside the three names records
the pair of answers.

* [Which choices survive a round trip?](Patterns.md) A smaller
  diagram can preserve the answer to “Is there a recipient?” yet
  lose a reader’s choice of recipient when we map it back.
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
