# What can two speakers prove together?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt) · [Checked proof](../../agda/Conversation.agda)

The closing passage of [Cyril’s second letter](https://www.papalencyclicals.net/councils/ecum03.htm) gives an argument for calling Mary *Theotokos*. [Case 04](../04-ephesus/README.md) examines the historical documents. Here we ask what becomes of the argument if one speaker knows who gave birth to the child and the other knows who the child is. We distribute three premises between two invented speakers, giving neither an authoritative text.

| Speaker | Grant | Role in the proof |
| --- | --- | --- |
| A | `born(child,mary,human)` | Identifies the mother and the respect of the birth |
| B | `god(word)` | Supplies the divinity premise for the title |
| B, temporarily | `sameperson(child,word)` | Allows the change of subject name in the rule `birth` |

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run `python3 -m casaubon run 10`.

A grants that Mary gave birth to the child in his humanity. B affirms the Word’s divinity. Neither speaker can establish the title until someone connects the child with the Word.

Inside the supposition B supplies that identity. Each speaker still gets **OPEN** alone, but together they can now prove the title (**SUPPORTED**). When A denies the title, the pooled account supports both the title and its denial (**BOTH**). Whether Mary brought divinity into existence remains **OPEN**. After `pop`, the identity premise and the denial both disappear.

## Why this matters to the first study

We write $C(G)$ for everything that follows from a set of premises $G$. If we compare the conclusions the two speakers reach separately, their intersection gives us the claims they already share. In this example even the union of their conclusions misses a claim they can establish by pooling their premises first.

$$
C(G_A) \cup C(G_B) \subsetneq C(G_A \cup G_B).
$$

One claim in the right-hand set alone is `theotokos(mary)`. The Agda terms `pooled` and `neither` prove the two sides of this example. The [product and core](../../docs/patterns/README.md) address a different problem, finding patterns that already have a realization in every input.

**Try a variation.** Move B’s identity premise outside the supposition by inserting it just before `push`. The final pooled query now succeeds.
