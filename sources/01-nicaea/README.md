# Did Arius think the Son existed before the ages?

Yes. A better question for distinguishing these texts is whether the Son lacked existence before his generation.

## Read the witnesses

In [Theodoret, *Church History* I.4](https://www.newadvent.org/fathers/27021.htm), read the final two paragraphs of Arius’s letter to Eusebius of Nicomedia. Earlier in the letter Arius reports his opponent’s teaching. Near the close he gives his own account. He places the Son before time and still attributes a beginning to him.

Compare [Nicaea I, Profession of the 318](https://www.papalencyclicals.net/councils/ecum01.htm). Section 1 distinguishes begetting from making. The opening exclusions of §2 address the claim about prior nonexistence directly.

| Witness | Proposition | Signed premise |
| --- | --- | --- |
| Both | The Father begets the Son | `begotten(word,father)` |
| `Arius` | The Son exists before the ages | `beforeages(word)` |
| `Arius` | Before his generation the Son did not exist | `priorabsence(word)` |
| `325` | The council excludes that proposition | `!priorabsence(word)` |
| `325` | The Son is uncreated | `!created(word)` |

The predicates leave the meaning of priority unresolved. No inference rule turns the first temporal claim into a denial of the second.

## Run the comparison

From this directory run the [transcript](dialogue.txt).

```sh
python3 ../../dialogue.py dialogue.txt
```

From the repository root run the same example.

```sh
python3 -m casaubon run 01
```

The pooled question about `priorabsence(word)` returns **BOTH**. Each proof names its witness. The question about natural wills remains **OPEN** despite that clash.

**Try a variation.** Replace the pooled question about prior absence with `Reader&Defender ? begotten(word,father)`. Expect **SUPPORTED**. To see the independent grounds for agreement, compare the two speakers’ opening questions.

[Source index](../README.md) · [Source mapping](case.json)
