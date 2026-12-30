# Why read the next chapter of Vincent?

Vincent of Lérins asks how the Word could unite himself to a human
being without changing into something else. Gregory of Nazianzus
insists that Mary is *Theotokos*, the Mother of God. Suppose we put
those two passages side by side. Could we argue that there was only
one Christ to whom both the divine and the human acts belong?

A search for missing inferences picked out precisely these two
passages from 231 possible pairs. Reading a little further in Vincent
reveals an argument running in the opposite direction. He starts from
the unity of the person to explain why Mary deserves the title.

## Why this pair?

There are [22 short records](../../sources/README.md) in the comparison.
Each records what an editor takes a passage to grant. The rules then
tell us what else a reader can establish from those premises. We asked
whether a new rule could change the answer for a pair of witnesses
while leaving every individual record’s conclusions intact.

Consider the following proposal, which we have left out of the rules.

> If the Word is united to humanity and Mary is Mother of God,
> there is one personal subject in Christ.

Five records already yield both premises. All five yield the
conclusion as well. They are Cyril’s second letter, Chalcedon,
Constantinople II, Constantinople III and the Catholic–Assyrian
declaration of 1994. This agreement gives us no evidence that the
writers themselves *drew* the inference. It tells us why testing
the proposed rule on those five records would reveal nothing.

To make a difference, the premises must come together where the
conclusion is missing. Among records that leave the count open,
only [Vincent XIV](../../sources/05-chalcedon/case.json) supplies union
and only [Gregory’s Letter 101](../../sources/12-gregory/case.json)
supplies the title. Combining these excerpts puts the proposal to
its first real test.

## What the excerpts leave out

In [Gregory’s Greek](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
the words *ἕνα καὶ τὸν αὐτόν*, “one and the same”, occur in the
very sentence from which the catalog takes the contrast between
passibility in flesh and impassibility in divinity. Gregory follows
the subject from before the incarnation into human life. Soon
afterwards he rejects two Sons. A reader has grounds here for
counting one subject even before reaching the passage about Mary.

There is a reservation worth preserving. To identify the one who
acts before and after the incarnation is to answer a question about
continuity. To exclude a second personal subject is to answer a
question about number. Gregory’s rejection of two Sons helps us
cross that gap. The step still depends on what we count as a subject.

[Vincent, *Commonitorium* XIV–XV](https://thelatinlibrary.com/vicentius.html),
makes the importance of time especially clear. The question in XV
is whether Christ was one person **already in the womb**. Vincent
insists on that unity from conception. He can therefore attribute
the birth to God the Word himself. The title follows. A woman who
gives birth to a future bishop can later be called the bishop’s
mother, although her child held no such office at birth. Vincent
rules out just that explanation of Mary’s title.

Counting one subject now would leave the bishop analogy unanswered.
The registered count carries no date. The search has found a place
where *when* the unity holds matters to the argument.

## How selective was the search?

The [calculation](../../casaubon/reading_probes.py) tries unordered
pairs of distinct premises and a conclusion among the 65 reachable
affirmations and denials. It excludes circular dependencies. Each
proposal must have at least one witness to both premises, preserve
every individual conclusion and change a pooled answer.

For each claim we need only the set of witnesses that establish it.
The [supplier criterion](../research/theory.md) shows that the existing
rules produce no new answer by pooling these particular documents.
Consequently a new rule changes a pool exactly when the witnesses
between them supply both premises and none supplies the conclusion.
Any pool that benefits contains a pair that already benefits.

The 3,327 proposals reduce to 824 patterns of three supplier sets.
We preferred more witnesses to both premises, then fewer changed
pairs. One pattern wins. It admits three formulations because the
same records affirm one subject, deny two and deny three. Only the
first formulation directly asserts the count.

The [tests](../../tests/test_reading_probes.py) check all 231 pairs
and the stronger claim about arbitrary pools. Give either Gregory
or Vincent the premise of one subject and the proposed inference
adds nothing to any pool. The reason to revisit these sentences
survives the disappearance of the result that led us to them.

```sh
python3.12 -m casaubon.reading_probes
python3.12 -m unittest tests.test_reading_probes
```
