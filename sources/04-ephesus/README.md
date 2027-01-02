# How can the Word suffer if divinity is impassible?

Cyril and Nestorius agree that the divine nature cannot suffer. Why, then, do they differ over what we can say about Mary’s child? The two letters in the collection for [Ephesus, 431](https://www.papalencyclicals.net/councils/ecum03.htm) let us follow the disagreement from the Passion to Mary’s title. In his second letter Cyril explains the union, discusses suffering in §2, and closes by defending Mary’s title. Nestorius commends Cyril’s account of divine impassibility in his reply, yet prefers *Christotokos*. The council accepted Cyril’s letter and condemned the reply. We give the letters separate keys, `431` and `Nestorius`, so that we can examine each argument on its own.

| What the text contributes | How the checker uses it |
| --- | --- |
| Both deny suffering in the divine nature. | Both support `!suffered(word,divine)`. |
| Cyril identifies Mary's child with the Word. | `sameperson(child,word)` and `suffered(child,human)` yield `suffered(word,human)` by `passion`. |
| Cyril attributes the human birth to that same person. | `birth` yields `born(word,mary,human)`. With `god(word)`, the rule `title` yields `theotokos(mary)`. |
| Nestorius prefers the title Mother of Christ. | `christotokos(mary)` supplies no count of persons. `N ? count(subjects,two)` stays open. |

## God suffered

When Cyril says that the Word of God suffered in the flesh, does he attribute suffering to the divine nature? In the [dialogue language](../../docs/dialogues/README.md), we can give “God suffered” two readings. In both, the subject is the Word, God’s Son (`word`). The choice between `flesh` and `divinity` changes the second argument of `suffered(Person,Nature)`. A nature in the first slot, as in `suffered(divine,human)`, is a type error before any search for evidence.

Once we have identified the person who suffered, we can ask how each text warrants the attribution. Two further **excerpt-based readings** illustrate the difference between asserting suffering and inferring it from crucifixion. They rely only on the supplied English words and description of Leo’s contrast. The linked editions were not consulted. Neither key changes what `431` or `use seven` grants.

* **`Cyril12`** · [Cyril of Alexandria, *Twelve Anathemas*, 12](https://www.papalencyclicals.net/councils/ecum03.htm) requires confession that “the Word of God suffered in the flesh and was crucified in the flesh”. We take the content of the confession as premises. “Word of God” names `word`, and “in the flesh” qualifies each event by its human respect. This grants both `suffered(word,human)` and `crucified(word,human)`. The rule `cross` could also yield the first from the second. The trace keeps the direct proof. A narrower reading of “flesh” as bodily tissue alone would need a distinction this vocabulary lacks. Withholding both translations would leave human suffering open. The excerpt supplies no identity premise about Mary’s child and no denial of divine suffering.
* **`Leo28`** · [Leo I, *Letter 28 to Flavian*, V, opening paragraph](https://www.newadvent.org/fathers/3604028.htm) is a later comparison, separate from the proceedings at Ephesus. “The Son of God is said to have been crucified and buried” names the Son, for whom the vocabulary uses `word`. We read “is said” as licensing personal attribution and take “in His weak human nature” to locate the crucifixion. We grant only `crucified(word,human)`. Burial has no predicate here. We use the suffering phrase to select the respect, leaving `cross` to derive `suffered(word,human)`. Counting that phrase as a separate direct assertion would keep the verdict but change the trace. Reading “is said” as a report alone would withhold the grant and leave the question open.

Leo’s contrast with divinity could be read as excluding divine suffering. On that stronger reading, adding `!suffered(word,divine)` would make the divine query `OPPOSED`. We use the contrast only to identify the human respect. Neither new mapping supplies a signed denial. Silence alone never supplies one.

From the repository root, compare each document in isolation. Omit the claim to see all grants and additional consequences.

```sh
for key in 431 Nestorius Cyril12 Leo28
do
  python3 -m casaubon source "$key" 'suffered(word,human)'
  python3 -m casaubon source "$key" 'crucified(word,human)'
  python3 -m casaubon source "$key" 'suffered(word,divine)'
  python3 -m casaubon source "$key" 'suffered(child,human)'
done
```

| Key | Word suffered, human | Word crucified, human | Word suffered, divine | Child suffered, human |
| --- | --- | --- | --- | --- |
| `431` | SUPPORTED by `passion` | OPEN | OPPOSED | SUPPORTED directly |
| `Nestorius` | OPEN | OPEN | OPPOSED | OPEN |
| `Cyril12` | SUPPORTED directly | SUPPORTED directly | OPEN | OPEN |
| `Leo28` | SUPPORTED by `cross` | SUPPORTED directly | OPEN | OPEN |

The two excerpts agree that the Word suffered in the flesh. `Cyril12` supplies that claim directly, while `Leo28` reaches it by `cross`. Neither route lets us infer the child’s suffering from the Word’s, since no rule runs `passion` backwards. The selected reply from Nestorius supplies neither the pair of premises for `passion` nor the crucifixion premise for `cross`. An `OPEN` result means that neither sign follows within the fragment. A signed denial would itself be a claim in the language. Proving that no derivation exists is a separate obligation in [Agda](../../agda/README.md#what-the-check-establishes). The original transcript below selects neither new key, so its certificates do not check these additional queries.

## Run the exchange

From this directory run the [transcript](dialogue.txt).

```sh
python3 ../../dialogue.py dialogue.txt
```

From the repo root use `python3 -m casaubon run 04`.

The transcript returns to the two letters. When Nestorius’s reader tries `N by title`, the rule is **blocked**. The selected reply supplies `god(word)`, but the argument also needs a premise about the Word’s human birth.

## Try an extra premise

The reader of Nestorius’s reply (`N`) has grounds for the Word’s divinity. What would it take to derive the title *Theotokos*, Mother of God? We can try adding the premise that Mary gave birth to the Word in his humanity. The following lines go at the end of a copy of the transcript.

```text
push
N + born(word,mary,human)
N by title
pop
```

The rule `title` now succeeds. The additional premise belongs to our experiment and carries no attribution to Nestorius. The [1994 Catholic–Assyrian declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html), in the paragraphs on Christ's birth and Marian titles, gives a separate historical example of both titles affirmed together.

[Source index](../README.md) · [Source mapping](case.json)
