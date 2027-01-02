# From a passage to a theological claim

What does a citation establish? In John 15:26 the phrase *qui a Patre
procedit* names the Father as the one from whom the Spirit proceeds.
The [Latin excerpt](13-procession/README.md) leaves a question open
that a later reader might bring to it. Does the Spirit proceed from
the Father *alone*? If we supply that one word, we settle the question
of the Son’s participation before we have even begun to compare John
with [Florence](09-florence/README.md).

To see where a reading like this enters an argument, we can follow a
claim through three stages. First we need the words of the passage,
then an account of what the editor takes them to mean, and finally a
record of what a particular speaker was prepared to accept. The table
below gives an example of each and shows how to compare witnesses.

Even identifying the words of a quotation can take some care. In
[the sculptor’s workshop](../docs/history/divine-plurals.md#the-sculptors-self-address),
for example, the same Greek verb occurs twice, first in the sculptor’s
speech and then in a quotation from Genesis. The [Greek reader](_texts/first1k/README.md)
places both occurrences in context.

The [historical essays](../docs/history/README.md) go on to ask what
later readers made of the words they quoted. For this question the
[reception records](_reception/command-and-touch.json) preserve each
act of interpretation separately. That is how the [study of Cyril
and Maximus](../docs/history/command-and-touch.md) distinguishes
Cyril’s argument from the uses Maximus made of it.

| Reader's question | Evidence in this directory | Further analysis |
| --- | --- | --- |
| Which words survive here? | [Greek and Latin catalog](catalog.json) and [two editions of John](_texts/README.md) | [Text and translation](../docs/john/README.md) |
| What did the editor infer? | [The two letters](04-ephesus/README.md#L3) and [signed premises](04-ephesus/case.json) | [Ephesus and the Marian title](../docs/studies/04-ephesus.md) |
| Which reading did a speaker adopt? | [Dialogue on the wills](07-wills/dialogue.txt) | [The type system](../docs/language.md) |
| Which texts distinguish the readings? | [Anathemas of 553](06-one-nature/README.md) and [the two accounts of will](07-wills/README.md) | [A comparison of all 22 fragments](../docs/research/witnesses.md) |

Within each numbered directory, the source note explains the reading,
`case.json` records the premises it supplies, and `dialogue.txt` shows
what a speaker can do with those premises in a constructed exchange.
The [historical sequence](../docs/history.md) relates the cases to one
another. The readings and the material needed to check them are
available offline, although links to the editions lead outside this
repository.

## Run an example in place

The [Ephesus study](../docs/studies/04-ephesus.md) asks whom Mary bore.
The transcript runs in its own directory, starting at the [project root](../README.md).

```sh
cd sources/04-ephesus
python3 ../../dialogue.py dialogue.txt
```

The following commands run from the root. Both routes produce the same
judgments. The CLI also accepts a case slug such as `ephesus`.

```sh
python3 -m casaubon run 04
python3 -m casaubon source 431
python3 -m casaubon source 431 'theotokos(mary)'
python3 -m casaubon source Nestorius 'theotokos(mary)'
python3 dialogue.py --common 431 Nestorius
```

The number `04` names an **experiment**. The key `431` names one **document fragment** within it. The first `source` command lists each grant under its passage and then the additional conclusions. With a claim, the command explains one proof per available sign. For an open query it lists any rules concluding either sign and the premises those rules lack. The final command intersects the two sets of signed conclusions.

## Reading order

The council numbers follow the conventional sequence from Nicaea I to Nicaea II. The comparison texts have separate keys. No sequence of documents is loaded automatically.

| Case | Documents defined here | What to watch |
| --- | --- | --- |
| [01 · Nicaea I and Arius](01-nicaea/README.md) | `325`, `Arius` | Existence before the ages and absence before generation are separate claims. |
| [02 · Alexandria and Antioch](02-hypostasis/README.md) | `362`, `Tert25` | Does Tertullian’s unity of substance settle the count of hypostases? |
| [03 · Constantinople I and the 382 synod](03-constantinople/README.md) | `381`, `382` | Compare shared worship with an explicit denial that the Spirit is created. |
| [04 · Ephesus and comparison texts](04-ephesus/README.md) | `431`, `Nestorius`, `1994`, `Cyril12`, `Leo28` | Trace *Theotokos* through birth and [“God suffered”](04-ephesus/README.md#god-suffered) through identity, a direct grant or crucifixion. |
| [05 · Chalcedon](05-chalcedon/README.md) | `451`, `Vincent14` | Compare Vincent’s language of union with the count and exclusions in the Definition. |
| [06 · Constantinople II](06-one-nature/README.md) | `553` | Try three readings of “one nature” against anathemas 7–8. |
| [07 · Constantinople III and Cairo](07-wills/README.md) | `681`, `2014` | Vary the unit of counting before comparing one will with two. |
| [08 · Nicaea II](08-images/README.md) | `787` | An image and its prototype have different types. Which predicates transfer? |
| [09 · Florence and the Spirit clause](09-florence/README.md) | `1439`, reuses `381` | Try adding exclusivity to a statement of origin. |
| [10 · A proof distributed across two speakers](10-premises/README.md) | Constructed exercise | A pooled context can prove a claim neither speaker establishes alone. |
| [11 · Heresies and other counterpositions](11-counterpositions/README.md) | Reuses earlier documents | Locate clashes with ten specific theses. Separate an attribution from a trial objection. |
| [12 · Gregory of Nazianzus](12-gregory/README.md) | `Gregory101` | Compare what the maxim yields with what the writer expressly affirms. |
| [13 · Latin accounts of procession](13-procession/README.md) | `John1526`, `Quicumque`, `Augustine5` | Separate naming both Father and Son from counting principles. |

## Historical catalog

A quotation sometimes raises a question that we can answer only by reading
further. In [Gregory's Oration 31](_texts/first1k/README.md), for example, what
does Gregory infer from the very clause about procession with which we began?
The thirteen local editions include the five theological orations, the three
orations against the Arians, and two witnesses to a letter addressed to
Nicomedia.

To compare Gregory’s quotation with the verse itself, we can look up John 15:26
in [Greek and Latin texts of John](_texts/README.md) with `python3 -m
casaubon.library 15:26`. The full Latin volume is the Clementine Vulgate. A
catalog excerpt of the same verse may come from another edition, so each
excerpt retains its own attribution.

The [catalog](catalog.json) contains short transcriptions from linked digital texts,
including Latin translations. Each record gives its own edition, locator and URL.
The English gloss and interpretive note are local. A passage can contain words
the author rejects. Compare the two results of the first search below.

```sh
python3 -m casaubon catalog 'ουκ ην'
python3 -m casaubon catalog --grant '!created(word)'
python3 -m casaubon catalog --case procession --json
python3 -m casaubon catalog --language la 'unum'
```

Search ignores case, accents and the difference between the two lowercase
forms of sigma. The output preserves the transcribed text in Unicode NFC.
Queries match passages, identifiers, works, editions, locators, glosses and
notes. Filters combine. The case filter uses the folder defining a document.
The JSON output adds that folder name as `case`.

An excerpt can illustrate a premise without supplying its whole context.
For example, compare Gregory's language of capacity with the event described by
the mapped predicate. A Greek and a Latin text linked to the same key
share one formal interpretation. The Latin excerpts `Tert25` and `Vincent14`
have their own keys. Select each separately to see what it leaves open.
Neither belongs to `seven`.

To add a transcription, give it a stable lowercase hyphenated ID and follow
the record format in the catalog. Use `grc` for Greek or `la` for Latin.
Preserve wording, identify the translation or edition actually consulted,
and flag any limits on access. Use `null` for an unlinked document and
an empty grant list. Otherwise link only exact direct grants from that key's
`case.json`. The registry supplies their locators. Run `python3 -m casaubon check`
to catch stale links and duplicate IDs. It cannot check the transcription
against the edition or decide whether the reading is justified.

## Where the interpretation enters

Cyril of Alexandria’s Second Letter to Nestorius explains why Christians call Mary *Theotokos*, Mother of God. What would we need to infer the title from Cyril’s account of the birth? [Case 04’s mapping](04-ephesus/case.json) records `sameperson(child,word)` and `born(child,mary,human)` under Cyril’s discussion of union and birth. It records `god(word)` as well. Leaving the title itself out of the premises lets us test whether the argument succeeds.

| Step | Inputs | Output |
| --- | --- | --- |
| Passage reading | Cyril’s second letter | The three grants above |
| Rule `birth` | Personal identity and the child’s human birth | `born(word,mary,human)` |
| Rule `title` | The Word’s human birth and divinity | `theotokos(mary)` |
| Speaker choice | `C uses 431` | C can use the grants. Other voices need their own grounds. |

To test the reading without editing a source, run `python3 dialogue.py` and enter

```text
A + born(child,mary,human)
A + god(word)
A by title
push
A + sameperson(child,word)
A by title
pop
A ? theotokos(mary)
```

The intermediate proof works because the speaker identifies Mary’s child with
the Word. Once `pop` removes that premise, the question about the title is open
again. The [language reference](../docs/dialogues/README.md) explains how to
repeat the comparison with supplementary documents, denials, and local
readings.

## Add a case

Create a new folder under `sources/` using an unused two-digit number and a lowercase slug. For example, a minimal experiment in `14-shared-worship/` could start with this `case.json`.

```json
{
  "question": "Does shared worship settle createdness?",
  "documents": {}
}
```

Create `dialogue.txt` in the same folder.

```text
Reader uses 381
Reader ? coworship(spirit)
Reader ? created(spirit)
Reader uses 381 382
Reader ? created(spirit)
```

Write a `README.md` giving the text, a locator, the interpretation, any disputed choices, and the command `python3 ../../dialogue.py dialogue.txt`. Link the new folder in the table. With the current rules, expect `SUPPORTED`, `OPEN` and `OPPOSED`.

For a new historical witness, follow [the single-document example](12-gregory/case.json). Add a unique alphanumeric key under `documents`. Each entry needs a `title`, an HTTPS `url` and a `passages` object mapping locators to lists of signed formulas. Reserve `seven` and `none`. Use `python3 dialogue.py --language` to find the available terms and `--rules` to check what is already derivable. A key becomes available to every transcript. Each speaker still has to select it.

From the root, replay, regenerate, inspect the changed proofs and verify.

```sh
python3 -m casaubon run 14
python3 -m casaubon generate
python3 -m unittest -v
(cd agda && agda --no-libraries All.agda)
```

The [registry](../casaubon/registry.py) discovers case folders. The [vocabulary and rules](../casaubon/corpus.py) are shared across the corpus. Keep the dependency graph of the ground rules acyclic for the backward proof generator. A new way to prove a claim can require another branch in a hand-written impossibility proof. Check that branch against the new premise before changing the proof. See the [Agda guide](../agda/README.md).
