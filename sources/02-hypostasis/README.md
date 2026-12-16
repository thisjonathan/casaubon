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
