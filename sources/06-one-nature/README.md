# When can “one nature” and “two natures” coexist?

Read [Constantinople II, 553](https://www.papalencyclicals.net/councils/ecum05.htm), anathemas 7 and 8 together. The seventh examines a speaker who uses the distinction of natures to divide Christ into separate subsistences. The eighth examines a speaker who uses the language of one incarnate nature to introduce a substance compounded from divinity and humanity. The intended inference matters in each case.

| Speaker's choice | Formal reading | Expected result under `553` |
| --- | --- | --- |
| `A read nature union` | `united` follows from `union`, `!fusion` and `!divided` using anathemas 4–5 and 7–8. | Supported |
| `B read nature fusion` | `fusion` conflicts with the denial in anathemas 7–8. | Opposed |
| `C read nature number` | `count(natures,one)` conflicts with `count(natures,two)`. | Opposed |

The first reading extracts a minimal condition on union. It leaves much of miaphysite Christology unspecified. The numerical reading counts the distinguishable natures in this particular encoding.

## Run the exchange

From this directory run the [transcript](dialogue.txt).

```sh
python3 ../../dialogue.py dialogue.txt
```

From the repo root use `python3 -m casaubon run 06`.

The first question returns **ambiguous**. After the speakers choose their readings, compare A's two supported claims, `united` and `count(natures,two)`. They answer different questions.

## Try changing the subject

Anathemas 3 and 10 connect the passion in the flesh to the Word. Append these queries to a copy of the transcript.

```text
A ? suffered(word,human)
A ? suffered(father,human)
```

The first has a proof by `cross` from `crucified(word,human)`. The second remains **open**. The checker has no rule for transferring a passion between persons by shared essence.

[Source index](../README.md) · [Source mapping](case.json)
