# How can the Word suffer if divinity is impassible?

[Ephesus, 431](https://www.papalencyclicals.net/councils/ecum03.htm) prints two second letters. Read Cyril on the union, §2 on suffering, and the final explanation of Mary's title. Then read Nestorius's reply where he praises Cyril on divine impassibility and prefers *Christotokos*. The council accepted Cyril's letter and condemned the reply. The keys `431` and `Nestorius` let us examine their arguments separately.

| What the text contributes | How the checker uses it |
| --- | --- |
| Both deny suffering in the divine nature. | Both support `!suffered(word,divine)`. |
| Cyril identifies Mary's child with the Word. | `sameperson(child,word)` and `suffered(child,human)` yield `suffered(word,human)` by `passion`. |
| Cyril attributes the human birth to that same person. | `birth` yields `born(word,mary,human)`. With `god(word)`, the rule `title` yields `theotokos(mary)`. |
| Nestorius prefers the title Mother of Christ. | `christotokos(mary)` supplies no count of persons. `N ? count(subjects,two)` stays open. |

## Run the exchange

From this directory run the [transcript](dialogue.txt).

```sh
python3 ../../dialogue.py dialogue.txt
```

From the repo root use `python3 -m casaubon run 04`.

Watch for `N by title`. The rule is **blocked** because the selected reply lacks the premise about the Word's human birth. The checker still grants `god(word)`.

## Try an extra premise

Append these lines to a copy of the transcript.

```text
push
N + born(word,mary,human)
N by title
pop
```

The inference now succeeds. This is a hypothesis about the argument. The [1994 Catholic–Assyrian declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html), in the paragraphs on Christ's birth and Marian titles, gives a separate historical example of both titles affirmed together.

[Source index](../README.md) · [Source mapping](case.json)
