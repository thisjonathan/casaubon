# Why read the next chapter of Vincent?

When Gregory of Nazianzus insists that Mary is *Theotokos*, Mother
of God, how much does the title tell us about the child she bore?
Vincent of Lérins describes how the Word could unite himself to a
human being without changing into something else. If we take
Gregory’s title together with Vincent’s account of union, can we
infer that the divine and human acts belong to one personal subject?

Of 231 pairs of records, only Gregory and Vincent gain that conclusion
when we try the inference. Yet in Vincent’s next chapter the very
title we took as a premise needs explaining. His explanation turns
on how early we can speak of one person.

## Why this pair?

Casaubon’s reference edition gives us [22 short records](../../sources/README.md)
of what editors take the passages to grant. From these premises a
fixed set of rules tells us what else follows. Could we add a step
that makes a difference only when we combine records? Consider this
hypothetical rule.

> If the Word is united to humanity and Mary is Mother of God,
> there is one personal subject in Christ.

The five records that establish both premises already yield the
conclusion. They are Cyril’s Second Letter, Chalcedon, Constantinople
II, Constantinople III and the Catholic–Assyrian declaration of 1994.
Their agreement explains why the rule changes no individual answer
but gives us no evidence that the writers *drew* the inference.

Among the records that leave the count open, only
[Vincent XIV](../../sources/05-chalcedon/case.json) supplies union.
The Latin Library excerpt has *uniendo se homini*, “uniting himself
to humanity”. Only [Gregory’s Letter 101](../../sources/12-gregory/case.json)
supplies the title among those same records. The Apôtre excerpt
begins with someone who refuses Mary the title. We credit Gregory
with requiring it because the context note reports that he excludes
the dissenter from divine fellowship.

## What the excerpts leave out

Even together these records leave the count open under the existing
rules. How much of that silence can we attribute to the writers?

The catalog quotes [Gregory’s Greek in Early Church Texts](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
on Christ’s capacity to suffer in flesh and his impassibility in
divinity. The local account of the wider letter places *ἕνα καὶ τὸν αὐτόν*,
“one and the same”, in that very sentence. Gregory follows one
subject from before the incarnation into human life. But identifying
the same subject on either side of the incarnation still leaves room
to ask whether there was a second subject in Christ.

Gregory’s subsequent rejection of two Sons gives us a reason to
exclude a second subject even before we reach the passage about
Mary. Whether that settles the count depends on what we take a
personal subject to be. In Vincent the difficulty runs the other
way. Even if we agree on the count, can we explain the title?

The local excerpt from [Vincent, *Commonitorium* XIV–XV](https://thelatinlibrary.com/vicentius.html)
stops in XIV. Our account of XV turns on the example of a bishop’s
mother. We can call her that although her son held no such office
when she gave birth. By the same reasoning we could call Mary Mother
of God today and leave open whether she bore God the Word.

Vincent rules out that retrospective use of the title by insisting
that Christ was one person **already in the womb**, from conception.
The birth itself therefore belongs to God the Word, and Mary deserves
the title because it was he whom she bore. Our trial rule starts
with the title and ends with a count. Since “one” carries no date,
it leaves the bishop analogy unanswered.

## How selective was the search?

What singled out these passages was the way the two premises
were divided between them. By the [supplier criterion](../research/theory.md),
every conclusion we can draw by pooling whole records under the
existing rules already follows from some member of the pool.
A trial rule changes a pool exactly when its members supply both
premises between them and none supplies the conclusion. Choose one
witness for each premise and we have a pair that gains the answer.

The [calculation](../../casaubon/reading_probes.py) draws an unordered
pair of distinct premises and a conclusion from the 65 reachable
affirmations and denials. It excludes circular dependencies and
requires at least one record establishing both premises. Of the
proposals that preserve every individual answer but change a pooled
one, we preferred those with the most such examples, breaking ties
in favour of the fewest affected pairs.

In the reference edition the 3,327 proposals fall into 824 patterns
according to which records supply each premise and which supply the
conclusion. Only one pattern comes first, with five examples and
one affected pair. Three rules tie because the same records affirm
one subject, deny two and deny three. Only the first conclusion
gives the positive count.

In the parallel edition a second pattern ties for first, affecting
Vincent and Cyril’s Second Letter. What remains unique in both
editions is the pair that gains one subject from union and Mary’s
title. Of 231 pairs, only Gregory and Vincent do.

The [tests](../../tests/test_reading_probes.py) check all 231 pairs
in the reference edition and establish a stronger result for the
wider readings. Credit either writer with one subject and the trial
rule adds nothing to any pool. Even a reader who finds the count
settled in Gregory still has reason to read Vincent’s next chapter.
It explains why the title applies at the birth itself.

```sh
python3.12 -m casaubon.reading_probes
python3.12 -m unittest tests.test_reading_probes
```
