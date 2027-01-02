# Did Arius think the Son existed before the ages?

Arius places the Son before the ages, yet he also says that the Son had a beginning. To see where he and the bishops at Nicaea disagree, we have to ask what Arius says about the Son *before his generation*.

## Read the witnesses

Did the Son exist before he was begotten? The first answer in Arius’s letter to Eusebius of Nicomedia belongs to his opponent. Arius gives his own answer in the final two paragraphs of the letter preserved by [Theodoret, *Church History* I.4](https://www.newadvent.org/fathers/27021.htm).

The bishops address both the Son’s origin and his prior existence in [Nicaea I, Profession of the 318](https://www.papalencyclicals.net/councils/ecum01.htm). Section 1 distinguishes begetting from making. The opening exclusions of §2 address our question directly by rejecting the claim that the Son once did not exist.

| Witness | Proposition | Signed premise |
| --- | --- | --- |
| Both | The Father begets the Son | `begotten(word,father)` |
| `Arius` | The Son exists before the ages | `beforeages(word)` |
| `Arius` | Before his generation the Son did not exist | `priorabsence(word)` |
| `325` | The council excludes that proposition | `!priorabsence(word)` |
| `325` | The Son is uncreated | `!created(word)` |

The table gives the two claims about priority separate names. A reader can therefore accept both of Arius’s statements without deciding what kind of priority he has in mind. No rule takes existence before the ages to imply existence before generation.

## Run the comparison

From this directory run the [transcript](dialogue.txt).

```sh
python3 ../../dialogue.py dialogue.txt
```

From the repository root run the same example.

```sh
python3 -m casaubon run 01
```

When we pool the two accounts, the question about `priorabsence(word)` returns **BOTH**. The proof for the claim cites Arius, and the proof against it cites the council. To see how far this clash reaches, the transcript asks about Christ’s natural wills. Neither side of that further question follows, so the answer remains **OPEN**.

**Try a variation.** Replace the pooled question about prior absence with `Reader&Defender ? begotten(word,father)`. Expect **SUPPORTED**. To see the independent grounds for agreement, compare the two speakers’ opening questions.

[Source index](../README.md) · [Source mapping](case.json)
