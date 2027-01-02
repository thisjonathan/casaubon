# When do two counts disagree?

When a writer speaks of three hypostases, how much can we learn
from the number alone? The bishops who met at Alexandria in 362
thought of a way to find out. They asked whether the Father, the
Son, and the Holy Spirit differ in nature as gold, silver, and
bronze do.

The reply helps explain how Christians who spoke of *three*
hypostases could agree with those who spoke of *one*. We can use
their exchange to distinguish two questions that arise whenever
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
Athanasius and his fellow bishops describe what each party feared
the other meant by *hypostasis*. The English translation uses
*subsistence*. We can get a better sense of what the Greek word
meant to the speakers by looking at the objections they answered.

For those who spoke of *three*, the point was that the Father,
the Son, and the Holy Spirit each really exist. If they also
differed in nature, as the three metals do, what would keep us
from counting three gods? The speakers rejected the analogy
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

At Alexandria the distinction between nature and person allowed
two different counts. Three centuries later Christians again
disagreed over a number. This time they were asking whether Christ
had one will or two.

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

We have an example of readers who make precisely this distinction.
The [Cairo statement of 2014](../../sources/07-wills/README.md)
speaks of one personal will alongside two natural wills. To see
what that distinction would explain in the earlier exchange,
we can hold the bishops’ reading fixed and try both senses of
*will* in Macarius’s reply.

| Proposed reading of “one will” | Does the reply exclude two natural wills? | What follows when we combine the two counts? |
| --- | --- | --- |
| One natural faculty, `count(naturalwills,one)` | Yes, by the rule for exact counts | We have grounds both for and against two natural wills. |
| One personal will, `count(personalwills,one)` | The personal count leaves that question open. | We still have the bishops’ grounds for two natural wills. |

On the personal reading, the two counts are compatible. Yet that
reading leaves the most pointed part of the exchange unexplained.
If Macarius allowed two natural faculties, why did he expressly
decline to affirm two wills in reply to bishops who had just
specified that they meant *natural* wills?

At Alexandria we could cite both parties accepting the distinction
that resolved the dispute. Here the evidence for that distinction
comes from the authors of the Cairo statement. Their example shows
how someone could accept both counts, but we still lack evidence
that Macarius did.

There are two limits to what we have tested. First, we have
compared only the claims the speakers affirmed. We would need
a further argument to treat Macarius’s refusal to use a formula
as a denial of every possible reading of it. Second, the dispute
also concerned Christ’s activity. We have yet to explain what
Macarius meant by *theandric*, literally divine and human.
The [study of command and touch](../history/command-and-touch.md)
illustrates the difficulty with a healing. Should we count the
power that restored a girl to life or the actions through which
Christ exercised it?

## Can the same words express a disagreement?

The case of Macarius leaves us wondering how much to infer from
a speaker’s refusal to use certain words. A dispute at Nicaea
in 325 illustrates the opposite risk. We can mistake a quotation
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
231 pairs to compare. For each record we count both the claims
the editor attributes to the passage and the consequences we can
draw under the same rules for all 22 records.

Of the 231 pairs, 152 answer no question in common. A further
78 answer at least one question in common without giving opposite
answers to any. **Only Arius and Nicaea give opposite answers
to the same question.**

It might seem surprising that Macarius and the bishops do not
supply a second example. The reason lies in the choice of documents.
We brought Macarius’s reply into this essay to test a possible
reconciliation. The [registered dialogue about wills](../studies/07-wills.md)
pairs the council’s definition with the Cairo statement instead.
Similarly, a [constructed objection](../studies/11-counterpositions.md)
can show what would contradict a council. To count it as historical
evidence of disagreement we would need an opponent who made it.

The result also depends on what we take each passage to say.
The [alternative edition](editorial-invariance.md) offers a second
reading of four records, any of which we can adopt independently.
Arius and Nicaea remain the only pair in conflict in all 16
combinations. What changes is how often two records address a
common question. For example, when we read Gregory of Nazianzus
as describing a capacity to suffer without affirming the event,
the number of pairs with no common answer rises from 152 to 155.
The number with compatible answers falls from 78 to 75. The
[calculation](../../tests/test_v1_invariance.py) checks every
pair under each combination of readings.

## Trying another reading

We can try a different interpretation of each exchange without
changing the historical records. Each example below runs in a
fresh session of `python3 dialogue.py` from the repository root
with Python 3.10 or later.

The name at the start of a line identifies the reader. For that
reader, `read` assigns a meaning to a phrase, `+` adds a premise,
and `?` asks a question. The interpreter also gives an answer on
a line with `+`. That answer tells us whether the reader could
already establish the claim **before** adding it. To see the effect
of the addition, we need the next question.

**Alexandria.** The [registered exchange](../../sources/02-hypostasis/dialogue.txt)
begins with the reported settlement in force. Here we start a step
earlier, with only the two professions. The reader called `One`
counts essences, so the question about three persons remains OPEN.
The ampersand lets us use the premises of both readers. Once we
include the personal count that `Three` supplies, the answer is
SUPPORTED.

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
again, the final answer becomes BOTH. One count excludes the other,
and we have kept the evidence on both sides.

**Constantinople.** The key `681` supplies the council’s later
[definition](../../sources/07-wills/case.json) as our evidence for
the two natural wills. For this trial we give the reader called
`Reply` a single premise drawn from Macarius’s answer. If we take
him to affirm one natural will, the combined answer is BOTH.

<!-- dialogue: will -->
```text
Bishops uses 681
Reply read will natural
Reply + one will
Bishops&Reply ? count(naturalwills,two)
```

Changing `natural` to `personal` on the second line gives SUPPORTED
because a personal count no longer excludes two natural wills.
Does the council itself endorse the personal count? The question
`Bishops ? count(personalwills,one)` remains OPEN. Only the reply
on our proposed reading supplies that premise.

**Nicaea.** This time each reader has a document. The first
answers SUPPORTED, the second OPPOSED, and together they answer
BOTH. Asking each reader separately preserves the information we
need to say who objected.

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
