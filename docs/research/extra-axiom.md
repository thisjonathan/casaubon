# Can naming the Father carry the inference to Florence?

In the [Spirit clause of the creed attributed to Constantinople I](../../sources/catalog.json#L79-L94),
*τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον* names the Father as the one from whom
the Spirit proceeds. Only when the creed turns to worship do we hear
*σὺν πατρὶ καὶ υἱῷ*. If the writer could name both so readily, perhaps
the first list was meant to be exhaustive. But even a reader who
expressly rejects that inference still owes us an account of who else
contributes to procession.

That reader can reach **the Son’s participation** in two hypothetical
steps, by denying exclusivity and accepting a rule that identifies the
other contributor. **Joint origin** presents a different difficulty.
As long as joint origin itself entails procession from the Father, no
acyclic extension of these rules can make that Father premise necessary
to establish joint origin. The same obstacle faces the reader who
wants to infer “alone”.

## What would be missing if we erased the Father premise?

The [381 column, Spirit clause](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/)
supplies two [editorial grants](../../sources/03-constantinople/case.json#L15-L18),
**F** for procession from the Father (`proceeds(spirit,father)`) and a
separate claim about worship. To isolate F I use [John1526](../../sources/catalog.json#L206-L220).
The [Nova Vulgata, John 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
has *qui a Patre procedit*. The mapping takes only this relative clause,
leaving aside the earlier verb of sending. Neither mapping adds **E**,
`soleorigin(spirit,father)`.

At [Florence, 1439](../../sources/catalog.json#L254-L269), *ex utroque*
supplies **J**, `jointorigin(spirit,father,word)`, on the catalog’s
identification of the pair from the preceding clause. In the same
[definition, conclusion of Denzinger §1300](https://www.clerus.org/bibliaclerusonline/en/dvr.htm),
*ab uno principio* separately warrants a count of one. J yields both F
and **S**, `proceeds(spirit,word)`, where `word` names the Son. The
[Quicumque, Spirit clause after *Filius a Patre solo*](https://sourcebooks.fordham.edu/source/quicumque.asp)
shows why S falls short of J. The [distributive reading](../../sources/catalog.json#L222-L236)
of *a Patre et Filio* grants F and S while leaving J open. A collective
reading would supply J as well. I consulted the local catalog and
mappings throughout. The linked external editions remain unconsulted.

The [Florence study](../studies/09-florence.md#try-the-rival-readings)
already shows what happens when a reader adds E or denies it. My test
asks whether the original wording still does any work **after** an
addition succeeds. The [minimal support argument](theory.md#constructing-the-classes-without-a-table-of-partners)
reduces this to deleting F with every other input fixed. If the conclusion
survives, some minimal support omits F. Here we can say more about
every proof, even under changes to the rules.

Draw an arrow from each signed premise to its rule’s conclusion.
Whenever there is a nonempty path from a conclusion to a grant, that
grant cannot occur as a leaf of any proof of the conclusion in an
acyclic graph. Following that leaf up the proof would close a cycle.
Thus [`jointfather` and `solefather`](../../casaubon/corpus.py#L78-L89)
preclude dependence on F for J and E respectively, even through
intermediate claims. This applies to deletion of one grant. Removing
the whole creed would also remove the worship clause. And a reader
could change the translation of the clause itself, as in the
[exclusive replacement trial](sign-repair.md), thereby supplying E
directly.

## How little would suffice for the Son?

All six edits below are **hypothetical**. Each costs one, whether a
local grant or a ground rule. The first two grants deny specific accounts
of origin. A signed denial (`!`) requires evidence of its own. Silence
on joint origin gives us no such denial.

* **N** grants `!soleorigin(spirit,father)`. **D** grants `!jointorigin(spirit,father,word)`.
* **P** licenses F and N together to yield S. This supposes that denying
  sole origin warrants a further contributor and that only the Son can
  fill that place.
* **M** licenses F and D together to yield !S. This supposes that the
  Son could contribute only jointly with the Father. A reader allowing
  separate contributions has reason to resist M.
* **C** and **T** grant `count(principles,one)` and `count(principles,two)`
  respectively. They test whether the count can settle participation.

Neither sign of S, a paraphrase of it, nor a rule giving it from F
alone is eligible. Neither E nor J is offered as an edit. Each would
settle participation even after deletion of F. The counts serve only
as controls for S. None of the six edits supplies J, so even a reader
who grants C cannot recover the full Florentine formula here.

With F alone the unique minimal additions are **NP** for S and **DM**
for !S. With P fixed in advance, N alone suffices. Without either new
rule no selection of the four grants works. Even NP leaves J and the
count open. Indeed NP adds exactly N and S to the original closure.
Here OPEN means that neither sign follows in the selected fragment.

The lower bound for John survives a much larger choice of edits.
Suppose one edit can add any single signed grant or any one acyclic
ground rule with a nonempty body, keeping the same exclusions.
No registered rule uses F, so adding a grant cannot make F necessary.
Starting with F alone, a new rule must first fire on F alone. To
reach S it would have to give S directly or supply J, the sole
registered premise for S. The first move simply asserts the disputed
inference, and the second closes a cycle. The same argument applies
to !S through E. This explains why isolating John matters. With the
whole creed a hypothetical rule from F and shared worship to S could
succeed in one step, at the cost of reading the worship clause as
evidence about procession.

The table counts all 64 subsets per row, including the empty set.
Each sign column includes cases with both signs. A clash is the
presence of both signs of any claim. Letters written together form
one inclusion-minimal set of edits.

| Starting evidence | S | !S | Both | Any clash | Minimal clashes |
| --- | ---: | ---: | ---: | ---: | --- |
| Nothing | 0 | 0 | 0 | 16 | CT |
| John1526 | 16 | 16 | 4 | 19 | CT, NDPM |
| 381 | 16 | 16 | 4 | 19 | CT, NDPM |
| Quicumque | 64 | 16 | 16 | 28 | CT, DM |
| 1439 | 64 | 16 | 16 | 48 | D, T |

The first row removes F from John. The count conflict survives,
whereas even all six edits together now fail to decide participation.
With F restored, NDPM produces a clash over the Son alone. The count
conflict CT is independent and affects both numerical claims. One
selection contains both minimal conflicts, hence 16 + 4 − 1 = 19.

The last two witnesses agree on the Son in every trial, yet D alone
clashes only at Florence. There it meets *ex utroque* directly. In the
Quicumque it takes M as well to contradict the distributive reading.
Accepting M would therefore make a denial of joint mode costly even
for someone who had never affirmed that mode.

## Could we tell which rules a reader accepts?

The [study of rule deletion](minimal-rule-set.md) asks which rules
the recorded replies can reveal. Here even asking every question of
every pool of registered documents would fail to reveal P or M.
Neither denial N nor D occurs as a direct document grant. The only
registered ways to derive them start from J and E respectively, which
already yield the very signs P and M would supply. Thus every such
closure is already closed under both additions. Agreement even on
every signed consequence could conceal a disagreement about inference.

One question separates all four policies exactly when the original
closure contains F, N and D and leaves S open. Each rule must be able
to add its own sign, and neither supplies a premise of the other.
Among all 128 subsets of F, E, J, N, D, S and !S as diagnostic inputs,
only the three grants F, N and D do this. The hypothetical reader
allows another contributor while rejecting joint origin.

```dialogue
Reader uses John1526
Reader - soleorigin(spirit,father)
Reader - jointorigin(spirit,father,word)
Reader ? proceeds(spirit,word)
```

The registered answer is OPEN. With P alone it becomes SUPPORTED,
with M alone OPPOSED, and with both rules BOTH. These are consequences
of hypothetical policies. The Latin supplies neither denial.

## The registered comparison

In the [original exchange](../../sources/09-florence/dialogue.txt)
both readers start without documents, local grants or readings.
Keeping only the moves needed to see the pooled answer before,
during and after the hypothetical commitment gives this reduction.

```dialogue
GreekText uses 381
UnionText uses 1439
GreekText&UnionText ? jointorigin(spirit,father,word)
push
GreekText + soleorigin(spirit,father)
GreekText&UnionText ? jointorigin(spirit,father,word)
pop
GreekText&UnionText ? jointorigin(spirit,father,word)
```

Pooling retains Florence’s J throughout. E supplies its denial until
withdrawn, giving SUPPORTED, BOTH and SUPPORTED. Comparing the readers
separately would find only F in common before the trial.
[Agda’s emitted contexts](../../agda/Sessions.agda#L1034-L1074)
cover the original pooled judgments. The [offline test](../../tests/test_inquiry_extra_axiom.py)
checks the reduction and compares two calculations for every table
entry. One evaluates the extended rules in dependency order. The other
closes the grants under the registered rules before applying the
hypothetical conditions, since neither new answer feeds another rule.

```sh
python3.12 -B -m unittest tests.test_inquiry_extra_axiom
```
