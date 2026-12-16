# What changes when we add the letter of 382?

Read three sections on the [Constantinople I source page](https://www.papalencyclicals.net/councils/ecum02.htm). The exposition of the 150 ends with a confession about the Spirit. Canon 1 names the Pneumatomachi, Sabellians and Apollinarians. The synodal letter to Damasus and the other western bishops gives more explicit claims about the Trinity and Christ’s humanity in its doctrinal paragraphs.

The edition prints the creed attributed to 381 from the acts of Chalcedon. The checker gives the letter of 382 its own key. Canon 1 supplies historical context. The program never uses a party’s name as an inference rule.

| Source | Reading | Signed premise |
| --- | --- | --- |
| `381` | The Spirit proceeds from the Father | `proceeds(spirit,father)` |
| `381` | The Spirit receives worship with Father and Son | `coworship(spirit)` |
| `382` | The Spirit belongs to the uncreated Trinity | `!created(spirit)` |
| `382` | The Word and Father are personally distinct | `!sameperson(word,father)` |
| `382` | The Word took humanity with a mind | `mind(word)` |

## Run the comparison

Run the [transcript](dialogue.txt) from this directory.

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
