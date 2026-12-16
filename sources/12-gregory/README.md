# Does healing prove assumption?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt) · [Agda proof](../../agda/Healing.agda)

Read [Gregory of Nazianzus, Letter 101 to Cledonius against Apollinarius](https://www.newadvent.org/fathers/3103a.htm). Find **Ep. CI** and the paragraph beginning with the objection to a man without a human mind. Follow the argument through the example of half of Adam and the distinction between a human soul and a human intellect.

> For that which He has not assumed He has not healed.

Gregory uses the maxim to argue for the completeness of Christ’s humanity. He also explicitly affirms the human mind. We can separate what follows from the maxim alone from what the author himself says.

## Map the passage

| Reading | Representation | Status in this experiment |
| --- | --- | --- |
| The Word took a human mind | `mind(word)` | Gregory’s stated position |
| Healing presupposes assumption | `requires(intellect)` | Enables the rule `healing`, specialized to the intellect |
| Christ did not assume a human mind | `!mind(word)` | Temporary objection |
| The human intellect is healed | `healed(intellect)` | A premise the reader supplies to test the inference |
| The intellect is not healed | `!healed(intellect)` | Derived from the maxim and the temporary objection |

The source key `Gregory101` encodes the author’s commitment and the maxim. It also gives three points of comparison with [Cyril](../04-ephesus/README.md) from the earlier discussion of Mary and the passion. We deliberately leave the healing premise to the reader so the example can test it independently.

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run

```sh
python3 -m casaubon run 12
python3 -m casaubon source Gregory101
python3 dialogue.py --common Gregory101 431
```

**Signed reports.** With only the maxim and healing as grants, the mind question remains **OPEN**. The rule fires on a denial of assumption. It does not infer assumption from a report of healing. Inside the temporary objection both signs of healing become derivable. The unrelated creation question stays open. With the letter loaded, the mind claim is **SUPPORTED** directly.

**Constructive logic.** Change the interpretation. Write $A$ for assumption of a human intellect and $H$ for its healing. Interpret negation as a map to the empty type. The maxim $m : \neg A \to \neg H$ and a witness $h:H$ give

$$
\lambda n.\,m(n)(h) : \neg\neg A.
$$

A decision procedure for $A$ suffices to recover $A$. More sharply, the uniform principle

$$
\prod_{A,H} ((\neg A \to \neg H) \to H \to A)
$$

is equivalent to double-negation elimination. For the hard direction take $H$ to be the unit type. Then $\neg H$ is equivalent to the empty type. The two short proofs are `converseImpliesDNE` and `dneImpliesConverse`. This is a result about the chosen logical reading, with no claim that Gregory needed a general classical principle for this particular argument.

**Try a variation.** Start the reader with `Reader uses 382` as well. Watch what happens to the temporary denial of the human mind. The [382 letter](../03-constantinople/README.md) supplies the competing premise before the maxim is invoked.
