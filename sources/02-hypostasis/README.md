# Can one hypostasis and three hypostases agree?

In [Athanasius and the Alexandrian synod, *Tomus ad Antiochenos* §§5–6](https://www.newadvent.org/fathers/2818.htm), the bishops ask each party what it counts. In §5 the speakers distinguish three real subsistences while rejecting three separate gods. In §6 the other party uses *hypostasis* to mean essence. Each accepts the other’s explanation.

The key `362` records the agreement reached in this exchange. The [transcript](dialogue.txt) uses invented speakers and reverses the order of the two explanations. Its vocabulary choices belong to these speakers. They do not fix the sense of *hypostasis* in every fourth-century text.

## Map the readings

| Speaker’s declaration | Phrase | Claim checked |
| --- | --- | --- |
| `Lucian read hypostasis essence` | one hypostasis | `count(essences,one)` |
| `Eusebius read hypostasis person` | three hypostases | `count(hypostases,three)` |
| `Lucian read hypostasis person` | one hypostasis | `count(hypostases,one)` |

The first two claims come from the source. The third is a counterfactual reading. Exact counts exclude rival numbers only when they count the same thing.

## Compare Tertullian on substance

The [local catalog](../catalog.json) entry `tertullian-unity` gives
[Tertullian, *Adversus Praxean* 25.1, gloss on John 10:30](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml).
Only the supplied excerpt was used here. The Latin Library is the catalog’s
edition credit. The English gloss supplies “person” for *unus*.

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

Both fragments support one essence directly. The last pair returns
**OPEN** and **SUPPORTED**. Pooling the two sources would supply the
three-hypostasis premise from `362` and hide this difference.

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
