# Whom does the Son bring back?

In *Oration 30* Gregory of Nazianzus gives Christ two names that
seem to tell much the same story. As Resurrection the Son brings
us back to life. As Shepherd he brings back a lost sheep.
We might recognise ourselves in that sheep. If Gregory has the same
rescue in mind, why does he put the two names in different groups?

At the end of [§20](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2434-L2438)
Gregory explains *ἀνάστασις* (Resurrection) with the words
*ἡμᾶς ἀπανιστάς* (raising us up). The same “us” carries over
into the next clause, *ζωὴν ἐπανάγων* (bringing back to life).
There Gregory describes us as
*νενεκρωμένους ὑπὸ τῆς ἁμαρτίας* (put to death by sin).
In [his note on Resurrection](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2477-L2483)
the editor, Arthur James Mason, reads back from this description
to the first clause. He takes the rising itself to be moral and
spiritual, though Gregory does not expressly rule out bodily
resurrection.

When Gregory calls the Son [*ποιμὴν* (Shepherd) in §21](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2519-L2521),
he uses *ἐπανάγων* (bringing back) again. This time, in
[the sequence of the Shepherd’s acts](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2566-L2571),
*τὸ ἀπολωλὸς* (what was lost) takes the place of “us”.
The repetition invites us to recognise ourselves in the lost
sheep, though Gregory leaves that identification to the reader.

Gregory pairs each sheep’s plight with the care the Shepherd
gives it. He continues with
*τὸ συντετριμμένον καταδεσμῶν* (binding up what was broken).
The lost sheep, like the broken one, receives the Son’s care.
Only in the next entry does Sheep become a title for the Son
himself.

At the [turn into §21](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2441-L2444)
Gregory calls the names up to and including Resurrection
*ἔτι κοινὰ* (still common) to what is *ὑπὲρ ἡμᾶς* (above us)
and what is [*δι’ ἡμᾶς* (for our sake)](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2503-L2506).
The names that follow, including Shepherd and Sheep, are
*ἰδίως ἡμέτερα* (peculiarly ours). Yet at the close of the list
Gregory calls them all names of the Son. In what sense can they
be ours?

Our need for rescue alone could hardly distinguish the two groups,
since Gregory makes it explicit in his account of Resurrection.
He links “peculiarly ours” to what the Son took from us.
The first name in this group is Man. In
[his account of what the Son assumed](../studies/12-gregory.md#does-oration-30-give-the-same-argument)
Gregory lists body, soul, and mind. What makes the name Man ours
is the very humanity that entitles the Son to it.

In [his notes on §21](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2484-L2501)
Mason takes all the names from Man onwards, including Shepherd,
to name the Son specifically as God become man. The earlier
names, including Resurrection, belong to the Son both as God
and as man. On this reading, even if the Son brings back the
same people in both passages, the titles differ in what they
tell us about him.

My choice of “what” in both phrases after “still common” follows
Mason’s tentative suggestion that the repeated Greek
article *τοῦ* is neuter. He also finds the masculine quite in
keeping with Gregory’s usage. On that reading the earlier names
are common to him who is above us and him who became what he is
for our sake.

Both descriptions point to the same Son. With the emphasis
on two ways of speaking about him, it would be especially risky
to infer from a title’s place in the list whether the Son acts
by his divine or his human nature. Either way, the division falls
after Resurrection and before Shepherd. Neither reading settles
whether bringing back the lost sheep and raising us from sin are
the same act.

## What would a single type conceal?

An index entry for “the Son brings back” would lead us to both
passages. Suppose we also want to know, for each title, whether
Gregory puts it among the names peculiarly ours. We need *no*
for Resurrection and *yes* for Shepherd.

If we record only that the Son brings someone back, the two
entries are identical. Any rule that uses the entry alone must
give the same answer twice.
This is an instance of the [condition for an exact representation](../../agda/Manifestation.agda#L36-L46).
We can give Resurrection and Shepherd the same type, a title
of the Son, provided we can still tell the entries apart.
Here it suffices to keep each title with its place in Gregory’s
list. The proof takes the reader’s judgment about that division
as given.

Casaubon’s [registered vocabulary](../../casaubon/corpus.py#L12-L50)
has no way to ask where Gregory places a title. It can ask whether
Christ has one operation, `count(operations,one)`. An operation is
the exercise of a power to act. Gregory’s use of one verb for both
Resurrection and Shepherd gives us no warrant for counting one
operation.

## Text and access

The short Greek excerpts are unchanged from Arthur James Mason’s edition
(1899) of *De Filio (Orat. 30)*, §§20–21, in Open Greek and Latin’s
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [local edition and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)
explains why the reader omits the notes visible in the XML. I consulted
only the local files. The English renderings here are my provisional
glosses. The reader key `oration-30` opens the text offline and
supplies no registered grant.

```sh
python3.12 -B -m casaubon.patristics oration-30 20
python3.12 -B -m casaubon.patristics oration-30 21
```
