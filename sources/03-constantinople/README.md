# What changes when we add the letter of 382?

The creed attributed to 381 says that the Spirit receives worship with the Father and the Son. Does that tell us whether the Spirit was created? To see what the synodal letter of 382 adds, we can compare three passages on the [Constantinople I source page](https://www.papalencyclicals.net/councils/ecum02.htm).

The edition prints the creed from the acts of Chalcedon. The confession about the Spirit comes at the end of the exposition of the 150. Canon 1 names the Pneumatomachi, Sabellians, and Apollinarians. Those names help us place the dispute, but no rule infers a doctrine from a party’s name. The synodal letter to Damasus and the other western bishops makes further claims about the Trinity and Christ’s humanity. We give the letter a separate key so we can ask which conclusions depend on it.

| Source | Reading | Signed premise |
| --- | --- | --- |
| `381` | The Spirit proceeds from the Father | `proceeds(spirit,father)` |
| `381` | The Spirit receives worship with Father and Son | `coworship(spirit)` |
| `382` | The Spirit belongs to the uncreated Trinity | `!created(spirit)` |
| `382` | The Word and Father are personally distinct | `!sameperson(word,father)` |
| `382` | The Word took humanity with a mind | `mind(word)` |

## Run the comparison

Does the Spirit’s share in divine worship settle whether the Spirit was created? The [transcript](dialogue.txt) asks the question first of the creed of 381 and then of the creed together with the letter of 382. From this directory the command is

```sh
python3 ../../dialogue.py dialogue.txt
```

Or run it from the repository root.

```sh
python3 -m casaubon run 03
```

The question `A ? created(spirit)` changes from **OPEN** to **OPPOSED** when A adds the letter. The first result reflects the absence of a rule deriving uncreatedness from shared worship. It tells us nothing about whether the council tolerated a created Spirit.

**Try a variation.** Append `A ? soleorigin(spirit,father)`. Expect **OPEN**. In this vocabulary an assertion of procession from the Father leaves the exclusivity question unsettled.

[Source index](../README.md) · [Source mapping](case.json)
