# When can “one nature” and “two natures” coexist?

At [Constantinople II, 553](https://www.papalencyclicals.net/councils/ecum05.htm), the bishops consider two ways a speaker might go wrong. In anathema 7 the speaker uses the distinction of natures to divide Christ into separate subsistences. In anathema 8 the speaker takes “one incarnate nature” to mean a substance compounded from divinity and humanity. To see why the inference matters, we give three readers the same text. Each must explain what a speaker commits to by saying “one nature”.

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

The first question returns **ambiguous** because A has yet to explain what “one” qualifies. Once A uses the phrase to describe the union, both `united` and `count(natures,two)` are supported. The former tells us how the natures are united, and the latter tells us how many remain distinguishable.

## Try changing the subject

Anathemas 3 and 10 of Constantinople II connect the Passion in the flesh to the Word. Does the Father’s sharing the Word’s divine nature give us grounds to say that the Father suffered too? We can compare the two attributions at the end of a copy of the transcript.

```text
A ? suffered(word,human)
A ? suffered(father,human)
```

The first has a proof by `cross` from `crucified(word,human)`. The second remains **open**. The checker has no rule for transferring a passion between persons by shared essence.

[Source index](../README.md) · [Source mapping](case.json)
