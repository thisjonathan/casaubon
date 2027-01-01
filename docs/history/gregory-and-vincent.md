# Why read the next chapter of Vincent?

A woman can become a bishop’s mother years after she gives birth.
Could Mary be called *Theotokos*, Mother of God, in the same way?
On that reading we could give her the title today and still leave
open whether it was God the Word whom she bore.

We came to Vincent of Lérins by asking how much we could infer
from the title Gregory of Nazianzus requires for Mary. If we add
Vincent’s account of the union of the Word with humanity, can we
attribute the divine and human acts to one personal subject?
Vincent’s example suggests a difficulty even if we can. To explain
the title we need to know **when** Christ was one person.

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
In the excerpt credited to The Latin Library, *uniendo se homini*
means “uniting himself to humanity” in the catalog’s gloss. The
*se* refers back to the Word. A separate phrase, *absque ulla sui
conversione*, excludes any change in the Word himself.

Only [Gregory’s Letter 101](../../sources/12-gregory/case.json)
supplies the title among those same records. The local gloss of the
Apôtre excerpt begins “If anyone does not regard holy Mary as Mother
of God …” The refusal belongs to a hypothetical dissenter. We credit
Gregory with requiring the title because the context note reports
that he excludes the dissenter from divine fellowship. Withhold
that judgment and the pair lacks one of the two premises.

## What the excerpts leave out

Under the existing rules even the combined records leave the count
open. Only this pair out of 231 gains it under the trial rule.
How much of that silence can we attribute to the writers?

The catalog quotes [Gregory’s Greek in Early Church Texts](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
on Christ’s capacity to suffer in flesh and his impassibility in
divinity. The local account of the wider letter places *ἕνα καὶ τὸν αὐτόν*,
“one and the same”, in that very sentence. We can follow one subject
from before the incarnation into human life and still ask whether
there was a second subject in Christ. If a second personal subject
would have to be a second Son, Gregory’s subsequent rejection of two
Sons would settle the count even before he comes to Mary’s title.

The local Latin excerpt from [Vincent, *Commonitorium* XIV–XV](https://thelatinlibrary.com/vicentius.html)
stops in XIV. For XV we have only the account summarized here.
On that account Vincent starts from the unity of Christ’s person
**already in the womb**, from conception. The birth itself therefore
belongs to God the Word, and Mary deserves the title because it was
he whom she bore.

The bishop’s mother shows why the timing matters. She gave birth
to the very man who now holds office, yet he was no bishop then.
In her case we can agree about the identity of the child and still
use the title retrospectively. Our trial rule starts with Mary’s
title and ends with a count. Since “one” carries no date, it leaves
open the very possibility Vincent means to exclude.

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

In the parallel edition a second pattern ties for first. Its rules
pair Vincent’s denial of fusion with what Cyril’s Second Letter
establishes about the number of subjects. The ranking now gives us
as much reason to turn to Cyril as to Gregory. Keep the inference
from union and Mary’s title to one subject fixed, however, and the
answer stays the same in both editions. Of 231 pairs, only Gregory
and Vincent gain the count.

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
