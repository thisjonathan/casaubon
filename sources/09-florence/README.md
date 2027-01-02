# Does “from the Father” imply “from the Father alone”?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt)

The Spirit clause in [Constantinople I, *Exposition of the 150 fathers*](https://www.papalencyclicals.net/councils/ecum02.htm) names the Father. Does that wording exclude the Son? The question becomes more pressing when we read [Florence, *Laetentur caeli*, session 6, 6 July 1439](https://www.papalencyclicals.net/councils/ecum17.htm). Immediately before defining procession, the decree discusses the Greek and Latin accounts, including the formulation *through the Son*. It presents Father and Son as a single principle of the Spirit’s procession.

| Expression | Formula | Origin |
| --- | --- | --- |
| From the Father | `proceeds(spirit,father)` | Premise of 381 and conclusion of the rule `jointfather` in 1439 |
| From Father and Son jointly | `jointorigin(spirit,father,word)` | Premise of 1439 |
| One principle | `count(principles,one)` | A separate premise of 1439 |
| From the Father to the exclusion of the Son | `soleorigin(spirit,father)` | Temporary assumption in the transcript |

For this comparison we translate *from* inclusively. This leaves us free to test what would change if a speaker added *alone*. Each speaker represents a reading of a document. The exercise leaves aside the full semantics of *through*, the authority to amend a creed, and the later reception of the decree.

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run `python3 -m casaubon run 09`.

The pooled query about joint origin changes from **SUPPORTED** to **BOTH** and back to **SUPPORTED**. Inside the supposition, `solejoint` derives the denial of joint origin. The positive proof from Florence survives. The command `pop` removes only the temporary assumption and its consequences.

## Try denying exclusivity

If a reader denies that the Spirit proceeds from the Father alone, must that reader accept the joint origin affirmed at Florence? We can try the denial in a copy of the transcript by adding the following lines.

```text
GreekText - soleorigin(spirit,father)
GreekText ? jointorigin(spirit,father,word)
```

The query is still **OPEN**. Denying an exclusive origin supplies no positive proof of Florence’s specific formulation. The rules have no converse here.
