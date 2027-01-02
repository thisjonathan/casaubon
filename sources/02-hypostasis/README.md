# Can one hypostasis and three hypostases agree?

In [Athanasius and the Alexandrian synod, *Tomus ad Antiochenos* §§5–6](https://www.newadvent.org/fathers/2818.htm), the bishops ask each party what it counts. In §5 the speakers distinguish three real subsistences while rejecting three separate gods. In §6 the other party uses *hypostasis* to mean essence. Each accepts the other’s explanation.

The [transcript](dialogue.txt) begins with that agreement already in place under the key `362`. To see why the agreement was possible, we give two invented speakers a choice of meanings for *hypostasis*. They offer the explanations in reverse order. Their choices tell us how they use the word in this exchange and leave its meaning in other fourth-century texts open.

## Map the readings

| Speaker’s declaration | Phrase | Claim checked |
| --- | --- | --- |
| `Lucian read hypostasis essence` | one hypostasis | `count(essences,one)` |
| `Eusebius read hypostasis person` | three hypostases | `count(hypostases,three)` |
| `Lucian read hypostasis person` | one hypostasis | `count(hypostases,one)` |

The first two rows reconstruct the speakers’ explanations. In the third we ask what would happen if Lucian, too, were counting persons. Only then would the two numbers give rival answers to the same question.

## Compare Tertullian on substance

Can we also tell what an author is counting when the text says that three are one? The [local
catalog](../catalog.json) gives a Latin example under `tertullian-unity`, from [Tertullian, *Adversus Praxean* 25.1, gloss
on John 10:30](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml). This comparison uses only the
supplied excerpt. The catalog credits The Latin Library for the text, and its English gloss supplies “person” for *unus*.

For `Tert25` we propose reading *ad substantiae unitatem* as one essence.
The sole grant is `count(essences,one)`. The count rules then exclude two
and three essences. Although the passage says *qui tres unum sunt, non unus*,
it gives us no technical label for what the three count as. We leave all
hypostasis counts open. A more cautious reading takes unity as describing
what the three share, especially given *non ad numeri singularitatem*.
That reading would leave even the exact essence count open.

Run these queries separately from the repository root.

```sh
python3 -m casaubon source Tert25 'count(essences,one)'
python3 -m casaubon source 362 'count(essences,one)'
python3 -m casaubon source Tert25 'count(hypostases,three)'
python3 -m casaubon source 362 'count(hypostases,three)'
```

Both fragments support one essence directly. When we ask about three hypostases,
however, `Tert25` returns **OPEN** and `362` returns **SUPPORTED**. Pooling the two
sources would hide the difference because `362` alone supplies the premise.

## Run the exchange

From this directory run

```sh
python3 ../../dialogue.py dialogue.txt
```

Or from the repository root run

```sh
python3 -m casaubon run 02
```

Lucian’s first question returns **AMBIGUOUS**. Inside the temporary scope, the person reading returns **OPPOSED**. After `pop` restores the essence reading, the same question returns **SUPPORTED**.

**Try a variation.** In a copy of the transcript, replace the question inside the temporary scope with `Lucian + one hypostasis`. The assertion introduces a local commitment. It now clashes with the three-person count, giving **BOTH**. Discharging the supposition removes the clash.

[Source index](../README.md) · [Source mapping](case.json)
