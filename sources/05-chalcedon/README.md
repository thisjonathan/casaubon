# Does counting two natures tell us how they are united?

Read the final confession of the [Definition of Chalcedon, 451](https://www.papalencyclicals.net/councils/ecum04.htm) and the exclusions immediately before it. The confession identifies the subject of both divine and human predicates. It also places four constraints on what the union can mean.

| Clause in the Definition | Premises under `451` |
| --- | --- |
| One Son is acknowledged in two natures. | `count(subjects,one)`, `count(natures,two)` |
| The two retain their properties. | `!fusion`, `!changed` |
| The union does not divide or separate them. | `!divided`, `!separated` |
| Christ has a rational human soul. | `mind(word)` captures the narrower claim about a human mind. |

The four exclusions enter independently. A numerical claim alone cannot express them. The dialogue tests a hypothetical advocate of fusion. Attributing that precise formula to Eutyches would require separate evidence.

## Compare Vincent on union

The [local catalog](../catalog.json) entry `vincent-union` gives
[Vincent of Lérins, *Commonitorium* XIV, analogy of soul and flesh](https://thelatinlibrary.com/vicentius.html).
This comparison uses only the supplied excerpt. The catalog credits
The Latin Library for the Latin and supplies a local English gloss.

| Latin phrase | Proposed direct grant for `Vincent14` |
| --- | --- |
| *uniendo se homini* | `union` |
| *absque ulla sui conversione* | `!changed` for the Word’s own change |
| *non confundendo* | `!fusion` for the denial of confusion |

The predicate `changed` has no argument marking who changes. A more
cautious reading would retain `union` and `!fusion` but leave `changed`
open because *sui* limits the denial to the Word himself. Neither reading
counts natures or takes the denial of confusion to exclude division.

Compare the fragments separately from the repository root.

```sh
python3 -m casaubon source Vincent14 'count(natures,two)'
python3 -m casaubon source 451 'count(natures,two)'
python3 -m casaubon source Vincent14 '!divided'
python3 -m casaubon source 451 '!divided'
python3 -m casaubon source Vincent14 united
python3 -m casaubon source 451 united
```

Each pair returns **OPEN** and **SUPPORTED**. The final confession under
`451` grants the count and `!divided` directly. The rule for `united`
needs `union`, `!fusion` and `!divided`. Only the first two are available
under `Vincent14`. The missing denial leaves division undecided in this fragment.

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
