# Which proposition does the council oppose?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt)

Each speaker called an objector in this exercise represents a minimal set of claims. Only the prior absence example draws directly on the rival author’s letter. For the other tests, the name identifies the controversy. It does not attribute every claim to a historical person or community. The transcript imports the documents defined in the linked cases.

| Dispute | Trial proposition | Where to inspect the opposing evidence |
| --- | --- | --- |
| Arius and the Son’s origin | `priorabsence(word)` | [325, anathemas](../01-nicaea/README.md) |
| Sabellian collapse | `sameperson(word,father)` | [382, three hypostases](../03-constantinople/README.md) |
| Pneumatomachian controversy | `created(spirit)` | [382, uncreated Trinity](../03-constantinople/README.md) |
| Apollinarian controversy | `!mind(word)` | [382, human mind](../03-constantinople/README.md) and [451, rational soul](../05-chalcedon/README.md) |
| Separate subjects | `count(subjects,two)` | [Cyril II](../04-ephesus/README.md) and [553, anathemas 3–5](../06-one-nature/README.md) |
| Eutychian confusion | `fusion` | [451, Definition](../05-chalcedon/README.md) and [553, anathema 8](../06-one-nature/README.md) |
| Monothelitism | `count(naturalwills,one)` | [681, natural wills](../07-wills/README.md) |
| Monoenergism | `count(operations,one)` | [681, principles of activity](../07-wills/README.md) |
| Iconoclasm | `!depictable(word,human)` | [787, first anathema on images](../08-images/README.md) |
| Adoration of a material icon | `permitted(latria,icon)` | [787, kinds of honor](../08-images/README.md) |

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run `python3 -m casaubon run 11`.

The first speaker explicitly grants a trial claim. Pool that speaker with someone who adopts an opposing text. A **BOTH** verdict keeps the proof from the text and the rival claim available for inspection. Ask just the reader of the text about the same trial proposition to see **OPPOSED**.

## Try separating the two counts

In a fresh session run

```text
Third uses 681
Objector + count(naturalwills,one)
Third&Objector ? count(naturalwills,two)
Third&Objector ? count(operations,two)
```

The first query yields **BOTH**, the second **SUPPORTED**. Change the premise to `count(operations,one)` and the results reverse. The corresponding independence result lives in [Independence.agda](../../agda/Independence.agda).
