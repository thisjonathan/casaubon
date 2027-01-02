# When do two counts disagree?

At Alexandria in 362 the bishops heard some Christians speak of
*one hypostasis* and others of *three hypostases*. What did each
group count? The bishops put a question to those who said *three*.
Did they mean that the Father, the Son, and the Holy Spirit differ
in nature as gold, silver, and bronze do?

The reply helps explain how the two groups could agree. We can use
the exchange to distinguish two questions that arise whenever
we try to reconcile rival accounts. Can we find a reading on
which both claims could be true? What evidence do we have that
the speakers themselves accepted that reading?

The distinction will matter when we turn to a later dispute over
the number of wills in Christ. There we can propose a reconciliation
that the historical exchange gives us reason to doubt. Finally,
we will look at the converse difficulty. At Nicaea we can miss a
disagreement precisely because both parties use the same words.

## What were the bishops afraid of?

In their [letter to Antioch, §§5–6](https://www.newadvent.org/fathers/2818.htm),
Athanasius and his fellow bishops describe what each party at
Alexandria feared the other meant by one *hypostasis* or three.
The English translation renders the Greek word as *subsistence*.

For those who spoke of *three*, the point was that the Father,
the Son, and the Holy Spirit each really exist. If they also
differed in nature, as different metals do, what would
keep us from counting three gods? The speakers rejected the analogy
and affirmed one Godhead.

Those who spoke of *one* faced a different objection. Did their
insistence on unity leave any room for the distinct existence
of the Son and the Spirit? In reply they explained that they
used *hypostasis* to mean *essence*. What they counted as one
was the divine nature common to all three.

We can now give each profession a more precise form. In Casaubon
an expression for a count has two places, as in
`count(essences,one)`. Each place has a **type** that specifies
what can go there. The first takes the kind of thing we count,
which Casaubon calls the *axis*. The second takes a number.
This lets us record both the number we heard and what we learned
from the speaker’s explanation.

| Words reported | What we take the speaker to count | What we write |
| --- | --- | --- |
| One hypostasis | The common divine essence | `count(essences,one)` |
| Three hypostases | The distinct persons | `count(hypostases,three)` |

The notation makes a choice that a translator also faces. We use
`hypostases` for persons throughout the model, even though only
one party uses the Greek word in that sense. What would happen
if we translated both professions that way?

An exact count of one person rules out three persons. On that
translation the speakers would contradict each other. But those
who spoke of one hypostasis explained that they were counting
essences. Their claim leaves the number of persons open. Someone
who affirms one essence could consistently affirm three persons
or deny that there are three.

To find out whether the speakers went so far as to agree, we
need the rest of §6. The letter reports that **each side accepted
the other’s explanation**. Both parties then expressed a preference
for the language of Nicaea over either disputed formula. The
speakers could endorse one another’s teaching and still prefer
a third way of expressing it.

## Would the same solution work for Christ’s will?

At Alexandria those who spoke of one hypostasis counted the divine
nature. Those who spoke of three counted the persons who share it.
Three centuries later Christians disputed whether Christ had one
will or two. Could the distinction between nature and person
reconcile these counts too?

In [session VIII of the Third Council of Constantinople](https://ccel.org/ccel/schaff/npnf214/npnf214.xiii.vii.html)
(680–681), the bishops under the see of Constantinople profess
“two natural wills and two natural operations” in Christ. They
condemn the teaching of one will and one operation in his two
natures. When the emperor calls on Macarius of Antioch to reply,
he declines to speak of two wills or two operations and professes
“one will and one theandric operation” (*Extracts from the Acts*, NPNF, second series,
vol. XIV, p. 342, cols. 735 and 739 of the cited acts).

The word *natural* suggests a way to reconcile the two counts
of wills. If Christ has the capacity to will by virtue of his
humanity and also by virtue of his divinity, we can distinguish
two natural faculties. Yet a single person exercises both. Could
Macarius have meant to count a will belonging to that person?

The [Cairo statement of 2014](../../sources/07-wills/README.md)
speaks of one personal will alongside two natural wills. To see
what this distinction would explain in the earlier exchange,
we keep the bishops’ count of two natural faculties fixed and try
both senses of *will* in Macarius’s reply.

In the table the first term in `count` tells us what we count
and the second gives the exact number. If both speakers count
natural faculties, an exact count of one rules out two.

| Proposed reading of “one will” | Does the reply exclude two natural wills? | What follows when we combine the two counts? |
| --- | --- | --- |
| One natural faculty, `count(naturalwills,one)` | Yes, by the rule for exact counts | We have grounds both for and against two natural wills. |
| One personal will, `count(personalwills,one)` | The personal count leaves that question open. | We still have the bishops’ grounds for two natural wills. |

On the personal reading, the two counts are compatible. Yet that
reading leaves the most pointed part of the exchange unexplained.
If Macarius allowed two natural faculties, why did he expressly
decline to affirm two wills in reply to bishops who had just
specified that they meant *natural* wills?

At Alexandria both parties accepted the distinction that resolved
the dispute. Here the authors of the Cairo statement show how
someone could accept both counts, but we still lack evidence
that Macarius did.

There are two limits to what we have tested. First, we have
compared only the claims the speakers affirmed. We would need
a further argument to treat Macarius’s refusal to use a formula
as a denial of every possible reading of it. Second, the dispute
also concerned Christ’s activity. We have yet to explain what
Macarius meant by *theandric*, literally divine and human.
In the healing discussed in the [study of command and touch](../history/command-and-touch.md),
Christ takes a girl by the hand and commands her to rise. Should
we count the power that restored her to life or the actions
through which Christ exercised it?

## Can the same words express a disagreement?

When Macarius of Antioch refused to speak of two wills in Christ,
we had to ask how much he meant to deny. At the Council of Nicaea
in 325 the risk runs the other way. We can mistake a quotation
for an endorsement.

At the [close of his letter](../../sources/01-nicaea/README.md)
to Eusebius, Arius says that before the Son was begotten he did
not exist. The same proposition occurs in the closing anathemas
of Nicaea, where the council quotes it to condemn it. A search
for the words alone would put both texts on the same side.

To record the difference we write `priorabsence(word)` for the
claim Arius affirms. Here *Word* names the Son. We take the
council’s condemnation as grounds for denying that claim and
prefix it with an exclamation mark, `!priorabsence(word)`. The
choice of sign records our judgment about who endorses the
proposition.

The qualification *before he was begotten* matters. Arius also says
that the Son existed before the ages. We would need a further
argument to show that these two uses of *before* conflict. The
[study of attribution](attribution.md) keeps them separate.

## How much disagreement do the records capture?

How often do we find a claim that one document affirms and
another denies? Casaubon’s reference edition contains
[22 selected records](../../sources/README.md), so we have
231 pairs to compare. We first ask what each record establishes
on its own. We include both the claims the editor attributes to
the passage and the consequences we can draw under the same rules
for all 22 records. Two records answer a question in common if
each gives us grounds to affirm or deny the claim in question.

Of the 231 pairs, 152 answer no question in common. A further
78 answer at least one question in common without giving opposite
answers to any. **Only Arius and Nicaea give opposite answers
to the same question.** Arius affirms that the Son did not exist
before he was begotten, and the council condemns that claim.

Why doesn’t the dispute over Christ’s will supply a second example?
We tried two readings of Macarius’s reply to the bishops at
Constantinople, but the reply is outside the selection. The
[registered dialogue about wills](../studies/07-wills.md) pairs
the council’s definition with the Cairo statement instead.
Similarly, a [constructed objection](../studies/11-counterpositions.md)
can show what would contradict a council. To count it as historical
evidence of disagreement we would need an opponent who made it.

The result also depends on what we take each passage to say.
The [alternative edition](editorial-invariance.md) offers a second
reading of four records, any of which we can adopt independently.
Arius and Nicaea remain the only pair in conflict in all 16
combinations. What changes is how often two records address a
common question. The reference edition takes Gregory of Nazianzus
to affirm that Christ suffered in the flesh. When we read Gregory
as describing a capacity to suffer without affirming the event,
the number of pairs with no common answer rises from 152 to 155.
The number with compatible answers falls from 78 to 75. The
[calculation](../../tests/test_v1_invariance.py) checks every
pair under each combination of readings.

## Trying another reading

At Alexandria some Christians spoke of one hypostasis and others
of three. Under what reading would they contradict each
other? We can keep both professions fixed and vary the meaning
we give to *hypostasis*. Each example below runs in a fresh session of
`python3 dialogue.py` from the repository root with Python 3.10
or later.

The name at the start of a line identifies the reader. For that
reader, `read` assigns a meaning to a phrase, `uses` selects a
document, `+` adds a premise, and `?` asks a question. Joining
two names with `&` pools their evidence for that question.

The interpreter also gives an answer on a line with `+`.
That answer tells us whether the reader could
already establish the claim **before** adding it. To see the effect
of the addition, we need the next question.

**Alexandria.** The [registered exchange](../../sources/02-hypostasis/dialogue.txt)
begins with both parties accepting that the Father, the Son, and
the Holy Spirit are three persons who share one divine essence.
Here we give each reader only one profession. We ask whether
there are three persons, `count(hypostases,three)`.
Since `One` counts essences, that reader’s premise gives us grounds
neither to affirm nor to deny the claim under the rules we use.
The answer is OPEN. When we include the count of persons supplied
by `Three`, we have grounds only to affirm it. The answer is SUPPORTED.

<!-- dialogue: alexandria -->
```text
One read hypostasis essence
One + one hypostasis
Three read hypostasis person
Three + three hypostases
One ? count(hypostases,three)
One&Three ? count(hypostases,three)
```

If we change `essence` to `person` on the first line and start
again, the final answer becomes BOTH. Counting exactly one person
rules out three, so we now have grounds both for and against the claim.

**Constantinople.** When the bishops professed two natural wills
in Christ, Macarius of Antioch replied that Christ had one will.
Did he count the same thing they did? For `Bishops` the key `681`
supplies the council’s later [definition](../../sources/07-wills/case.json)
as evidence for two natural wills. We give
`Reply` a single premise drawn from Macarius’s answer. If we take
him to affirm one natural will, the combined answer to the question
about two natural wills is BOTH.

<!-- dialogue: will -->
```text
Bishops uses 681
Reply read will natural
Reply + one will
Bishops&Reply ? count(naturalwills,two)
```

If we start again with `personal` in place of `natural` on the
second line, the answer becomes SUPPORTED. A single will attributed
to the person of Christ leaves room for a will proper to each of
his two natures. Does the council itself endorse the personal
count? The question `Bishops ? count(personalwills,one)` remains
OPEN. Only the reply on our proposed reading supplies that premise.

**Nicaea.** Who affirms that the Son did not exist before he was
begotten, and who denies it? We write `priorabsence(word)` for
this claim about the Son, also called the Word. With Arius’s letter
to Eusebius we get SUPPORTED. With the creed of Nicaea we
get OPPOSED because the council quotes the claim to condemn it.
Pooling the documents gives BOTH. To see which side each document
takes, we need the separate answers.

<!-- dialogue: nicaea -->
```text
Letter uses Arius
Creed uses 325
Letter ? priorabsence(word)
Creed ? priorabsence(word)
Letter&Creed ? priorabsence(word)
```

## Taking the method to another dispute

The useful question to carry to a new passage is **what would
have to be true for these two sentences to contradict each other?**
In the dispute over [“one nature”](../studies/06-one-nature.md),
we would first have to show that the speaker meant to give a
number. With [“God suffered”](../studies/04-ephesus.md), we need
to know whether the claim and its denial concern the same subject
in the same respect. In the [study of restoration](../studies/14-restoration.md),
a claim about human nature might leave the fate of individual
wills unsettled.

Once we can name the missing step, we can try the argument with
and without it in the [dialogue language](../dialogues/README.md).
If it changes the answer, we know which step to look for when
we return to the text.

[Studies by question](../studies/README.md) · [Glossary](../glossary/theology.md) · [Guide to Casaubon](../README.md)
