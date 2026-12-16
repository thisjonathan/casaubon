# Does counting two natures tell us how they are united?

Read the final confession of the [Definition of Chalcedon, 451](https://www.papalencyclicals.net/councils/ecum04.htm) and the exclusions immediately before it. The confession identifies the subject of both divine and human predicates. It also places four constraints on what the union can mean.

| Clause in the Definition | Premises under `451` |
| --- | --- |
| One Son is acknowledged in two natures. | `count(subjects,one)`, `count(natures,two)` |
| The two retain their properties. | `!fusion`, `!changed` |
| The union does not divide or separate them. | `!divided`, `!separated` |
| Christ has a rational human soul. | `mind(word)` captures the narrower claim about a human mind. |

The four exclusions enter independently. A numerical claim alone cannot express them. The dialogue tests a hypothetical advocate of fusion. Attributing that precise formula to Eutyches would require separate evidence.

## Run the exchange

From this directory run the [transcript](dialogue.txt).

```sh
python3 ../../dialogue.py dialogue.txt
```

From the repo root use `python3 -m casaubon run 05`.

After `B ~ fusion`, the query about fusion is **opposed**. Reporting a thesis leaves B's commitments unchanged. Inside the supposition, `B + fusion` supplies a proof alongside the council's denial. The pooled query returns **both**, while A alone still sees only the denial. After `pop`, B is back to **opposed**.

## Try keeping only the counts

Run a fresh transcript with these lines.

```text
use none
A + count(subjects,one)
A + count(natures,two)
A ? count(subjects,two)
A ? fusion
```

The first query is **opposed** by the competing count on the same axis. The second is **open**. The counts leave the mode of union unspecified.

[Source index](../README.md) · [Source mapping](case.json)
