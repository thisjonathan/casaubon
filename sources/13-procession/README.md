# Does naming two sources of procession count two principles?

The three Latin excerpts and their working glosses let us separate three questions. Whom does a text name? Does it describe Father and Son as acting together? How many principles of procession does it count?

```sh
python3 -m casaubon catalog --case 13
python3 -m casaubon run 13
```

From this directory run `python3 ../../dialogue.py dialogue.txt`.

## Three readings

* In [John 15:26, Nova Vulgata](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html), the relative clause says that the Spirit of truth proceeds from the Father. We use that clause alone, leaving aside what the sentence says about sending. Reading it as exclusive would add `soleorigin(spirit,father)`. The Latin here is the wording of this translation.
* The [Latin Quicumque](https://sourcebooks.fordham.edu/source/quicumque.asp) names Father and Son and distinguishes procession from creation and generation. We take the creed to say that the Spirit proceeds from the Father and that the Spirit proceeds from the Son. This distributive reading leaves open whether Father and Son act jointly. A collective reading could instead grant `jointorigin(spirit,father,word)`. Neither choice supplies a numerical premise by itself. We leave authorship open.
* [Augustine, De Trinitate V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm) distinguishes a principle relative to the Spirit from a principle relative to creation. The first relation fixes what we count here. We also take Father and Son together as the origin. A narrower mapping could grant only the count. Then the rule `jointson` would lack its premise.

## Check the difference

Compare `python3 -m casaubon source Quicumque 'proceeds(spirit,word)'` with
`python3 -m casaubon source Augustine5 'proceeds(spirit,word)'`. The creed supplies the claim
directly. In Augustine’s case we reach it by applying `jointson` to the premise about joint origin. Do
both texts also rule out two principles? Asking about `count(principles,two)` gives **OPEN** for the
creed and **OPPOSED** for Augustine. In the transcript, only speaker Q adopts the trial count of
two. Pooling that premise with Augustine’s account produces **BOTH** until the supposition ends.

[Case 09](../09-florence/README.md) offers another collective reading. Matching
formal consequences leave questions of textual dependence and reception open.

[Source index](../README.md) · [Mapping](case.json) · [Transcript](dialogue.txt)
