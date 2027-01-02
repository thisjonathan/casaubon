# Does healing prove assumption?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt) · [Agda proof](../../agda/Healing.agda)

In [Gregory of Nazianzus, Letter 101 to Cledonius against Apollinarius](https://www.newadvent.org/fathers/3103a.htm), Gregory asks what would become of us if Christ lacked a human mind. In **Ep. CI** the paragraph that raises this objection leads into the example of half of Adam and the distinction between a human soul and a human intellect. The argument turns on a maxim.

> For that which He has not assumed He has not healed.

Gregory explicitly affirms that Christ had a human mind. Could a reader who knew only the maxim and believed that the human mind had been healed reach the same conclusion? The answer depends on what we take a denial to mean.

## Map the passage

| Reading | Representation | Status in this experiment |
| --- | --- | --- |
| The Word took a human mind | `mind(word)` | Gregory’s stated position |
| Healing presupposes assumption | `requires(intellect)` | Enables the rule `healing`, specialized to the intellect |
| Christ did not assume a human mind | `!mind(word)` | Temporary objection |
| The human intellect is healed | `healed(intellect)` | A premise the reader supplies to test the inference |
| The intellect is not healed | `!healed(intellect)` | Derived from the maxim and the temporary objection |

Under `Gregory101` we record both Gregory’s affirmation that Christ took a human mind and his maxim that what Christ did not assume he did not heal. It also gives three points of comparison with [Cyril](../04-ephesus/README.md) from the earlier discussion of Mary and the passion. We deliberately leave the healing premise to the reader so the example can test it independently.

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run

```sh
python3 -m casaubon run 12
python3 -m casaubon source Gregory101
python3 dialogue.py --common Gregory101 431
```

**Signed reports.** In the dialogue a denial counts as a premise in its own right. The maxim tells us what follows if someone denies that Christ assumed a human mind. Granting that the mind was healed gives us no such denial, so with just those two premises the mind question remains **OPEN**.

The temporary objection supplies the missing denial. Both signs of healing now follow, while the unrelated creation question stays open. Once we include the letter itself, Gregory’s explicit affirmation makes the mind claim **SUPPORTED** directly.

**Constructive logic.** We can also read a negation as a map to the empty type. With this interpretation we can show why denying assumption would lead to a contradiction. If $A$ stands for assumption of a human intellect and $H$ for its healing, the maxim $m : \neg A \to \neg H$ and a witness $h:H$ give

$$
\lambda n.\,m(n)(h) : \neg\neg A.
$$

A decision procedure for $A$ suffices to recover $A$. More sharply, the uniform principle

$$
\prod_{A,H} ((\neg A \to \neg H) \to H \to A)
$$

is equivalent to double-negation elimination. For the hard direction take $H$ to be the unit type. Then $\neg H$ is equivalent to the empty type. The two short proofs are `converseImpliesDNE` and `dneImpliesConverse`. This is a result about the chosen logical reading, with no claim that Gregory needed a general classical principle for this particular argument.

**Try a variation.** Start the reader with `Reader uses 382` as well. Watch what happens to the temporary denial of the human mind. The [382 letter](../03-constantinople/README.md) supplies the competing premise before the maxim is invoked.
