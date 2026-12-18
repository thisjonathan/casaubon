# Sources and experiments

Each directory is a small reading exercise. Start with the linked passage in its README. Compare the interpretation with `case.json`, then run `dialogue.txt`. The links lead to online editions and translations. The short readings and all the inputs needed to run the checker are local.

## Run an example in place

From the [repo root](../README.md) try

```sh
cd sources/04-ephesus
python3 ../../dialogue.py dialogue.txt
```

Or stay at the root and use the command line below. The two ways of running a case have identical judgments. The CLI also accepts a case slug such as `ephesus`.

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
| [02 · Alexandria and Antioch](02-hypostasis/README.md) | `362` | Ask both parties what they count by *hypostasis*. |
| [03 · Constantinople I and the 382 synod](03-constantinople/README.md) | `381`, `382` | Compare shared worship with an explicit denial that the Spirit is created. |
| [04 · Ephesus and comparison texts](04-ephesus/README.md) | `431`, `Nestorius`, `1994`, `Cyril12`, `Leo28` | Trace *Theotokos* through birth and [“God suffered”](04-ephesus/README.md#god-suffered) through identity, a direct grant or crucifixion. |
| [05 · Chalcedon](05-chalcedon/README.md) | `451` | Separate the count of natures from constraints on their union. |
| [06 · Constantinople II](06-one-nature/README.md) | `553` | Try three readings of “one nature” against anathemas 7–8. |
| [07 · Constantinople III and Cairo](07-wills/README.md) | `681`, `2014` | Vary the unit of counting before comparing one will with two. |
| [08 · Nicaea II](08-images/README.md) | `787` | An image and its prototype have different types. Which predicates transfer? |
| [09 · Florence and the Spirit clause](09-florence/README.md) | `1439`, reuses `381` | Try adding exclusivity to a statement of origin. |
| [10 · A proof distributed across two speakers](10-premises/README.md) | Constructed exercise | A pooled context can prove a claim neither speaker establishes alone. |
| [11 · Heresies and other counterpositions](11-counterpositions/README.md) | Reuses earlier documents | Locate clashes with ten specific theses. Separate an attribution from a trial objection. |
| [12 · Gregory of Nazianzus](12-gregory/README.md) | `Gregory101` | Compare what the maxim yields with what the writer expressly affirms. |

## Where the interpretation enters

[Case 04’s mapping](04-ephesus/case.json) records `sameperson(child,word)` and `born(child,mary,human)` under Cyril’s discussion of union and birth. It records `god(word)` as well. We deliberately leave the title out of those grants so we can reconstruct the argument for it, even though the letter itself discusses the title. This choice makes the inference testable.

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

The intermediate proof depends on the identity claim. After `pop` the question is open again. The [language reference](../docs/dialogues/README.md) explains supplementary documents, denials and local readings.

## Add a case

Create a new folder under `sources/` using an unused two-digit number and a lowercase slug. For example, a minimal experiment in `13-shared-worship/` could start with this `case.json`.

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

For a new historical witness, follow [the single-document example](02-hypostasis/case.json). Add a unique alphanumeric key under `documents`. Each entry needs a `title`, an HTTPS `url` and a `passages` object mapping locators to lists of signed formulas. Reserve `seven` and `none`. Use `python3 dialogue.py --language` to find the available terms and `--rules` to check what is already derivable. A key becomes available to every transcript. Each speaker still has to select it.

From the root, replay, regenerate, inspect the changed proofs and verify.

```sh
python3 -m casaubon run 13
python3 -m casaubon generate
python3 -m unittest -v
(cd agda && agda --no-libraries All.agda)
```

The [registry](../casaubon/registry.py) discovers case folders. The [vocabulary and rules](../casaubon/corpus.py) are shared across the corpus. Keep the dependency graph of the ground rules acyclic for the backward proof generator. A new way to prove a claim can require another branch in a hand-written impossibility proof. Check that branch against the new premise before changing the proof. See the [Agda guide](../agda/README.md).
