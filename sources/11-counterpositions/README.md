# Which proposition does the council oppose?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt)

A council can reject a proposition without telling us who held it. To see exactly what the council opposes, we give each objector only the claims needed to put that objection to the test. The transcript imports the documents defined in the linked cases. Only the example of the Son’s prior absence draws directly on a rival author’s letter. In the other rows the name in the first column identifies the controversy. Attributing the trial proposition to a particular person or community would require further evidence.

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

Constantinople III counts two natural wills and two natural operations in Christ. What happens if an objector disputes only the number of wills? In a fresh session we can ask about both counts.

```text
Third uses 681
Objector + count(naturalwills,one)
Third&Objector ? count(naturalwills,two)
Third&Objector ? count(operations,two)
```

The first query yields **BOTH**, the second **SUPPORTED**. Change the premise to `count(operations,one)` and the results reverse. The corresponding independence result lives in [Independence.agda](../../agda/Independence.agda).
