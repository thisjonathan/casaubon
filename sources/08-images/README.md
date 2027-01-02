# Which predicates pass from an image to its prototype?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt)

When a person venerates an image of Christ, whom does that person honor? The [Definition of Nicaea II (787)](https://www.papalencyclicals.net/councils/ecum07.htm) answers this question in the passage that begins by listing the figures that may be depicted. It traces honor to the person represented and reserves *latria*, or adoration, for the divine nature. The first of the *Anathemas concerning holy images* addresses the prior question of whether Christ can be depicted in his humanity.

If honor passes from an image to the person it depicts, can a claim about the person pass back to the image? To ask which claims make sense, we need a way to distinguish the two subjects. In this example `icon` has sort `Image`, and its prototype `word` has sort `Person`.

| Claim | Formula | Role |
| --- | --- | --- |
| Christ can be depicted in his humanity | `depictable(word,human)` | Anathema 1 |
| The image depicts the Word | `represents(icon,word)` | Chosen instance |
| Veneration is permitted | `permitted(veneration,icon)` | Definition |
| Adoration of the image is excluded | `!permitted(latria,icon)` | Definition |
| The honor reaches the depicted person | `honourreaches(icon,word)` | Conclusion of the rule `honour` |

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run `python3 -m casaubon run 08`.

The three questions fail in different ways. The council rules out adoration of this icon, so the answer is **OPPOSED**. Asking whether the icon suffered in the flesh is **ILL-TYPED** because only a person can be the subject of that predicate. Asking whether the honor reaches the Father makes sense, but the fragment supplies no answer either way. That question remains **OPEN**.

## Try isolating the rule

If an icon depicts the Word, does that alone tell us where honour paid to it goes? A fresh session lets us try the rule before and after we grant permission to venerate the icon.

```text
use none
A + represents(icon,word)
A by honour
A + permitted(veneration,icon)
A by honour
```

The first attempt is **BLOCKED**. The second derives `honourreaches(icon,word)`. The model reconstructs the direction of permissible honor. Neither premise records that anyone actually venerated the icon.
