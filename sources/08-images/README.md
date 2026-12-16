# Which predicates pass from an image to its prototype?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt)

Read the [Definition of Nicaea II (787)](https://www.papalencyclicals.net/councils/ecum07.htm) from its list of figures that may be depicted through its discussion of honor. Then read the first of the *Anathemas concerning holy images*. The first anathema concerns Christ’s depictability in his humanity. The Definition explains where honor directed toward an image goes and reserves *latria* for the divine nature.

We instantiate the example with one image of Christ. The term `icon` has sort `Image`. Its prototype `word` has sort `Person`.

| Claim | Formula | Role |
| --- | --- | --- |
| Christ can be depicted in his humanity | `depictable(word,human)` | Anathema 1 |
| The image depicts the Word | `represents(icon,word)` | Chosen instance |
| Veneration is permitted | `permitted(veneration,icon)` | Definition |
| Adoration of the image is excluded | `!permitted(latria,icon)` | Definition |
| The honor reaches the depicted person | `honourreaches(icon,word)` | Conclusion of the rule `honour` |

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run `python3 -m casaubon run 08`.

Compare three diagnostics. Adoration of this icon is **OPPOSED**. Asking whether the icon suffered in the flesh is **ILL-TYPED** because the predicate needs a person. Whether the honor reaches the Father is **OPEN** in this fragment. Nothing in the rule licenses arbitrary substitution of image for prototype.

## Try isolating the rule

Run these lines in a fresh session.

```text
use none
A + represents(icon,word)
A by honour
A + permitted(veneration,icon)
A by honour
```

The first attempt is **BLOCKED**. The second derives `honourreaches(icon,word)`. The model reconstructs the direction of permissible honor. Neither premise records that anyone actually venerated the icon.
