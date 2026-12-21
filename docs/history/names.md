# Whom does the Son bring back?

In *Oration 30* Gregory of Nazianzus uses the same word for bringing
back when he explains why the Son is called Resurrection and why he
is called Shepherd. Yet he divides his list of names between the two.
What difference can the choice of name make if the verb stays the same?

At the end of [§20](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2434-L2438)
the noun *ἀνάστασις* (Resurrection) might lead us to expect an account
of our rising. Gregory gives the Son the active part. In *ἡμᾶς ἀπανιστάς*
(raising us up), we are the object. The next phrase, ending in
*ζωὴν ἐπανάγων* (bringing back to life), gives the destination, and
*νενεκρωμένους ὑπὸ τῆς ἁμαρτίας* (put to death by sin) tells us why
we need bringing back. The [edition’s note](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2477-L2483)
takes this second clause to favour a moral and spiritual reading of
the first. Sin gives that reading real force, though Gregory supplies
no express exclusion of bodily resurrection here.

With [*ποιμὴν* (Shepherd) in §21](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2519-L2521)
we might expect an agent from the outset. Yet the [sequence of his acts](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2566-L2571)
makes distinctions the title alone could hardly convey. Gregory pairs
*τὸ ἀπολωλὸς* (what was lost) with *ἐπανάγων* (bringing back), then
continues with *τὸ συντετριμμένον καταδεσμῶν* (binding up what was broken).
Each injury calls for its own care. Where Resurrection directs attention
to the life to which we return, Shepherd invites us to recognise our
plight among the several needs of a flock.

The repeated participle makes it tempting to read the lost sheep as
another picture of those dead in sin. Even if the two pictures describe
a single rescue, they occupy different places in Gregory’s argument.
At the [turn into §21](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2441-L2444)
he looks back on names *ἔτι κοινὰ* (still common) to what is
*ὑπὲρ ἡμᾶς* (above us) and what is [*δι’ ἡμᾶς* (for our sake)](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2503-L2506).
He then turns to names *ἰδίως ἡμέτερα* (peculiarly ours), associated
with what the Son took on from us. Resurrection closes the first list.
Shepherd belongs to the second, which opens with the name Man and
[the account of what the Son assumed](../studies/12-gregory.md#does-oration-30-give-the-same-argument).

My tentative glosses follow the neuter reading entertained in
[the editorial apparatus](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L2484-L2501).
The note also allows a masculine reading, turning attention to him who
is above us and him who became what he is for our sake. On that reading
the contrast concerns how we speak of the bearer of the names. It would
be especially hazardous to assign each act to a nature on the strength
of its place in the list. Neither construction settles whether Gregory
means the two acts of bringing back to coincide.

## What would a single type conceal?

An index that records only “the Son brings back” answers one question
well. Both passages belong in the results. But did Gregory introduce
the name among those peculiarly ours? An editor who kept only that
description of the action would have to give the same answer twice.
Keeping the name and its place in the argument lets us answer no for
Resurrection and yes for Shepherd.

This is an instance of the [condition for an exact representation](../../agda/Manifestation.agda#L36-L46).
Two entries can share a type without loss if they remain distinguishable
where the question requires it. The loss comes from giving them the same
value and discarding the context. Casaubon’s [registered vocabulary](../../casaubon/corpus.py#L12-L50)
can ask whether there is one operation, `count(operations,one)`, but has
no way to ask where Gregory places a title. Counting the repeated verb
once would supply no warrant for that theological count. The proof
concerns what a representation preserves, leaving the division of the
names to the reader of Gregory.

## Text and access

The short Greek excerpts are unchanged from Arthur James Mason’s edition
(1899) of *De Filio (Orat. 30)*, §§20–21, in Open Greek and Latin’s
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [local edition and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)
explains why the reader omits the notes visible in the XML. The English
renderings here are my provisional glosses. The reader key `oration-30`
opens the text offline and supplies no registered grant.

```sh
python3.12 -B -m casaubon.patristics oration-30 20
python3.12 -B -m casaubon.patristics oration-30 21
```
