# Does naming two sources of procession count two principles?

Read the three Latin excerpts together with their working glosses.

```sh
python3 -m casaubon catalog --case 13
python3 -m casaubon run 13
```

From this directory run `python3 ../../dialogue.py dialogue.txt`.

## Three readings

* In [John 15:26, Nova Vulgata](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html), focus on the relative clause about the Spirit of truth. The sentence also speaks of sending. We use only the procession clause. Reading it as exclusive would add `soleorigin(spirit,father)`. The Latin here is the wording of this translation.
* The [Latin Quicumque](https://sourcebooks.fordham.edu/source/quicumque.asp) names Father and Son and distinguishes procession from creation and generation. Read the two complements distributively. This grants two relations and leaves their joint mode open. A collective reading could instead grant `jointorigin(spirit,father,word)`. Neither choice supplies a numerical premise by itself. We leave authorship open.
* [Augustine, De Trinitate V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm) distinguishes a principle relative to the Spirit from a principle relative to creation. The first relation fixes what we count here. We also take Father and Son together as the origin. A narrower mapping could grant only the count. Then the rule `jointson` would lack its premise.

## Check the difference

Compare `python3 -m casaubon source Quicumque 'proceeds(spirit,word)'` with
`python3 -m casaubon source Augustine5 'proceeds(spirit,word)'`.
The creed supplies the claim directly. Augustine's mapping supplies the premise
for a rule. Try asking both about `count(principles,two)`. The answers are
**OPEN** and **OPPOSED**. The trial count inside the supposition belongs to
speaker Q alone. Pooling produces **BOTH** until the supposition ends.

[Case 09](../09-florence/README.md) offers another collective reading. Matching
formal consequences leave questions of textual dependence and reception open.

[Source index](../README.md) · [Mapping](case.json) · [Transcript](dialogue.txt)
