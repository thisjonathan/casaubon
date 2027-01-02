# Why read the next chapter of Vincent?

A woman can become a bishop’s mother years after she gives birth.
Could Mary be called *Theotokos*, Mother of God, in the same way?
On that reading we could give her the title today and still leave
open whether it was God the Word whom she bore.

On our reading, Gregory of Nazianzus requires the title for Mary.
Could we infer from the title, with the help of another passage,
that Christ was one person? We paired Gregory’s letter
with an excerpt from chapter XIV of Vincent of Lérins’s
*Commonitorium*. The excerpt describes the Word’s union with
humanity but says nothing about Mary’s title.

In chapter XV, available here only in summary, Vincent argues
in the other direction. He starts from the unity of Christ’s
person to explain why Mary deserves the title. His case turns
on **when** Christ was one person.

## Why this pair?

Casaubon’s [22 records](../../sources/README.md) give the premises
editors draw from the passages. Fixed rules tell us what follows.
We looked for an inference that would leave every record’s answers
intact when read alone but change an answer when we combined the
premises of two records. Among the inferences we tried in the
reference edition, this hypothetical rule tied for first.

> If the Word is united to humanity and Mary is Mother of God,
> there is one personal subject in Christ.

The five records that establish both premises already yield the
conclusion. They are Cyril of Alexandria’s Second Letter to
Nestorius, the councils of Chalcedon, Constantinople II, and
Constantinople III, and the Catholic–Assyrian declaration of 1994.
Their agreement explains why the rule changes no individual answer
but gives us no evidence that the writers *drew* the inference.

Could we get the two premises from different records that leave
the number of personal subjects open? In that group only
[Vincent XIV](../../sources/05-chalcedon/case.json) supplies union.
In the excerpt credited to The Latin Library, *uniendo se homini*
means “uniting himself to humanity” in the catalog’s gloss. The
*se* refers back to the Word. A separate phrase, *absque ulla sui
conversione*, excludes any change in the Word himself.

Only [Gregory’s Letter 101](../../sources/12-gregory/case.json)
supplies the title in that group. Yet the local gloss of the
excerpt credited to Apôtre begins “If anyone does not regard
holy Mary as Mother of God …” The refusal belongs to a hypothetical
dissenter. We credit Gregory with requiring the title because the
context note reports that he excludes the dissenter from divine
fellowship. Without that judgment we have only Vincent’s half of
the proposed argument.

## What the excerpts leave out

How many personal subjects are there in Christ? Under Casaubon’s
existing rules, the excerpts from Gregory of Nazianzus’s letter to
Cledonius and Vincent of Lérins’s *Commonitorium* XIV leave it open
even when we read them together. Our trial rule lets us infer one
person from Mary’s title, Mother of God, and the Word’s union with
humanity. Of the 231 pairs of records, only this pair gains an
answer. Could either writer settle the question on his own if we
read beyond the excerpts?

The catalog quotes [Gregory’s Greek in Early Church Texts](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
on Christ’s capacity to suffer in flesh and his impassibility in
divinity. The local account of the wider letter places *ἕνα καὶ τὸν αὐτόν*,
“one and the same”, in that very sentence. On this reading the
Word who existed before the incarnation is the very one who can
suffer in the flesh. We can follow one subject into human life
and still ask whether there was a second subject in Christ.
If a second personal subject would have to be a second Son,
Gregory’s subsequent rejection of two Sons would settle the count
even before he comes to Mary’s title.

The local Latin excerpt from [Vincent, *Commonitorium* XIV–XV](https://thelatinlibrary.com/vicentius.html)
stops in XIV. For XV we have only the account summarized here.
Our trial rule takes Mary’s title as a premise. Vincent asks
what entitles us to call her Mother of God. He starts from
the claim that Christ was one person **already in the womb**,
from conception. The birth itself therefore belongs to God
the Word, and Mary deserves the title because it was he whom she bore.

A bishop’s mother shows why the timing matters. She gave birth
to the very man who now holds office, yet he was no bishop then.
In her case we can agree about the identity of the child and still
use the title retrospectively. Even on that reading of Mary’s
title, our trial rule would give us the same count of one person.
Since “one” carries no date, it leaves open whether Christ was
one person at birth. Vincent rules out that retrospective use
of the title by placing the unity of Christ’s person at conception.

## How selective was the search?

Why look at pairs when a reader could bring any number of texts
to bear on Mary’s title? Suppose a collection of records establishes
both that Mary is Mother of God and that the Word is united to
humanity. Our trial rule then lets us infer that Christ is one
person. The rule changes the answer precisely when the collection
does not already give us that conclusion.

By the [supplier criterion for pooling](../research/theory.md),
every conclusion we can draw by pooling whole records under the
existing rules already follows from some member of the pool.
So one record must supply the title and one the union. If a single
record supplied both, it would already give us the count. Whenever
the rule adds the count, then, we can pick out two distinct records
that supply the premises. Since the whole pool lacked the count,
the pair lacked it too.

The [search for hypothetical rules](../../casaubon/reading_probes.py)
draws an unordered pair of distinct premises and a conclusion from
the 65 affirmations and denials we can derive from the records.
It excludes circular dependencies and requires at least one record
establishing both premises. We favoured proposals with the most
such examples, breaking ties in favour of the fewest affected pairs.

With the readings in Casaubon’s reference edition, the 3,327
proposals fall into 824 patterns according to which records
supply each premise and which supply the conclusion. One pattern
wins with five examples and one affected pair. The three leading
rules all start from the title and union.
They tie because the same records affirm one personal subject in
Christ, deny two, and deny three. Only the first conclusion gives
the positive count.

When we repeat the search with the alternative readings of the
parallel edition, a second pattern ties for first. Its rules
pair Vincent’s denial that divinity and humanity fuse with what
Cyril’s Second Letter establishes about the number of subjects.
The ranking now gives us as much reason to turn to Cyril as to
Gregory. In both editions, however, only the pairing of Gregory
and Vincent gains the count when we infer one subject from union
and Mary’s title.

The [tests of all 231 pairs](../../tests/test_reading_probes.py) in
the reference edition also consider the wider readings of Gregory
and Vincent. If we credit either writer with one subject, every pool
that supplies both premises already has the count, so the trial
rule adds nothing.

Even a reader who finds the count settled in Gregory still has
reason to read Vincent’s next chapter. It explains why the title
applies at the birth itself.

```sh
python3.12 -m casaubon.reading_probes
python3.12 -m unittest tests.test_reading_probes
```
