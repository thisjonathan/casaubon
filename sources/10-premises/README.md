# What can two speakers prove together?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt) · [Checked proof](../../agda/Conversation.agda)

This is a constructed exercise. It isolates the argument for *Theotokos* in [Cyril’s second letter](https://www.papalencyclicals.net/councils/ecum03.htm), particularly the closing passage about the title. [Case 04](../04-ephesus/README.md) reads the historical documents. Here we distribute three premises between two speakers and give neither an authoritative text.

| Speaker | Grant | Role in the proof |
| --- | --- | --- |
| A | `born(child,mary,human)` | Identifies the mother and the respect of the birth |
| B | `god(word)` | Supplies the divinity premise for the title |
| B, temporarily | `sameperson(child,word)` | Allows the change of subject name in the rule `birth` |

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run `python3 -m casaubon run 10`.

Inside the supposition, both speakers individually get **OPEN** for the title. The pooled context gets **SUPPORTED**. A then denies the title. The pooled context now gets **BOTH** while the question about Mary bringing divinity into existence remains **OPEN**. After `pop`, the identity premise and the denial both disappear.

## Why this matters to the first study

Write $C(G)$ for closure under the rules. Taking the intersection of two closures finds already shared claims. Pooling grants and *then* taking closure may even exceed their union.

$$
C(G_A) \cup C(G_B) \subsetneq C(G_A \cup G_B).
$$

The witness here is `theotokos(mary)`. The Agda terms `pooled` and `neither` prove the two sides of this example. The [product and core](../../docs/patterns/README.md) address a different problem, finding patterns that already have a realization in every input.

**Try a variation.** Move B’s identity premise outside the supposition by inserting it just before `push`. The final pooled query now succeeds.
