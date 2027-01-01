# Can naming the Father carry the inference to Florence?

In the [Spirit clause of the creed attributed to Constantinople I](../../sources/catalog.json#L79-L94),
*τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον* names the Father as the one from whom
the Holy Spirit proceeds. Only when the creed turns to worship do we
hear *σὺν πατρὶ καὶ υἱῷ*, “with Father and Son”. A writer so ready
to name both may have meant the first name to exhaust the list.

We can hesitate to supply “alone” and still have no reason to
include the Son. Suppose we go further and expressly deny that
the Spirit proceeds from the Father alone. Even that denial names
no one else. To infer **the Son’s participation**, we have to take
the denial, together with the Father’s participation, to require
another contributor to the Spirit’s eternal origin. We also have
to assume that only the Son can fill that place.

That extra rule gives the Son a part in procession. Can we go
on to infer that Father and Son act jointly, as we read the decree
of Florence to say? A clause from John lets us isolate what the Father’s
name contributes to the argument. Florence itself will help us
see why a reader can affirm the Son’s participation without ever
accepting the rule.

## What would be missing if we erased the Father premise?

In Casaubon an editor records the premises drawn from a passage
as *grants*. The [381 column, Spirit clause](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/)
supplies two [editorial grants](../../sources/03-constantinople/case.json#L15-L18),
**F** for procession from the Father (`proceeds(spirit,father)`) and a
separate claim about worship. To isolate F I use [John1526](../../sources/catalog.json#L206-L220).
The [Nova Vulgata, John 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
has *qui a Patre procedit*. I take only this relative clause,
leaving aside the earlier verb of sending. On these readings neither
passage grants **E**, the Father alone as origin
(`soleorigin(spirit,father)`), or its denial.

At [Florence, 1439](../../sources/catalog.json#L254-L269), the catalog
identifies the pair in *ex utroque* from the preceding clause and
reads “from both” collectively. This gives **J**, joint origin
(`jointorigin(spirit,father,word)`). In the same
[definition, conclusion of Denzinger §1300](https://www.clerus.org/bibliaclerusonline/en/dvr.htm),
*ab uno principio* separately warrants a count of one principle.
From J we can infer F and **S**, procession from the Son
(`proceeds(spirit,word)`, where `word` names the Son).

Why can’t we put F and S back together to get J? In the
[Quicumque, Spirit clause after *Filius a Patre solo*](https://sourcebooks.fordham.edu/source/quicumque.asp),
the [distributive reading](../../sources/catalog.json#L222-L236)
of *a Patre et Filio* applies “from” to each person. That gives
us F and S while leaving open how they act together. A collective
reading would supply J. I consulted the local catalog and mappings
throughout. The linked external editions remain unconsulted.

The [Florence study](../studies/09-florence.md#try-the-rival-readings)
tries adding E and denying it in separate trials. When we add E,
we can exclude the Son even if we erase the direct grant of F.
For we have added the entire claim that the Father alone is the
origin. From that claim we can recover F by `solefather` and
exclude the Son by `solenotson`.

We want to know when the Father’s name in John does work that
the added premises cannot do on their own. Following the
[minimal support argument](theory.md#constructing-the-classes-without-a-table-of-partners),
we remove F while keeping every other input fixed. If the conclusion
survives, we can discard unnecessary premises until we have a
minimal set that proves it without F.

For J and E we can say more. **No proof of either can use F**
as long as we retain [`jointfather` and `solefather`](../../casaubon/corpus.py#L78-L89)
and keep the rules acyclic. Both J and E already lead to F.
Any route from F back to either would complete a cycle, however
many steps we added. The same argument works whenever arrows from
signed premises to conclusions trace a path of one or more steps
from a conclusion to a grant. Using that grant in a proof of the
conclusion would give us a path back.

This test removes just one grant. Removing the whole creed would
also remove the worship clause, while changing the translation in
the [exclusive replacement trial](sign-repair.md) supplies E directly.

## How little would suffice for the Son?

No path leads from S back to F, so we can try an inference in
the other direction. Suppose we keep John’s *qui a Patre procedit*
and add our denial of “alone”. Under the registered rules we
still have no answer about the Son. The extra rule lets us infer
that the Son participates because it assumes he is the only
possible further contributor. If we erase John’s clause, the rule
loses its premise that the Father contributes. The denial on its
own cannot supply it.

To see what it takes to reach S or its denial (!S) in this way,
I allow six **hypothetical** edits. Each costs one, whether it
adds a local grant or a ground rule. A denial (`!`) needs evidence.
Silence about joint origin won’t do.

* **N** denies that the Father alone is the origin (`!soleorigin(spirit,father)`).
  **D** denies joint origin (`!jointorigin(spirit,father,word)`).
* **P** takes F and N to S. It requires a further contributor and
  identifies the Son as the only candidate.
* **M** takes F and D to !S. It assumes the Son could contribute only
  jointly with the Father. A reader who allows separate contributions
  has reason to resist M.
* **C** and **T** grant `count(principles,one)` and `count(principles,two)`
  respectively. They test whether the count can settle participation.

I exclude giving either answer outright, paraphrasing it, or making
it follow from F alone. Granting E or J would settle participation
even after we erased F, so I exclude those grants too.

When we start with F alone, every combination of the six edits
that yields S includes both the denial and the rule. Together
they suffice, so **NP** is the unique minimal addition for S.
The unique minimal addition for !S is **DM**. A reader who already
accepts P needs only N. Without either new rule even all four
grants fail.

NP adds exactly N and S to the closure, the full set of premises
and consequences. We have now reached the two attributions that
the distributive reading of the Quicumque gave us directly.
In both cases joint origin and the count remain OPEN, meaning that
neither affirmation nor denial follows in this fragment. Adding C
settles the count, but no combination of the six edits supplies J.

Why must John’s reader make at least two edits even with more choices?
Suppose one edit can add any single signed grant or any one acyclic
ground rule with at least one premise, keeping the same exclusions.
No registered rule uses F, so adding a grant cannot make F necessary.
Since F by itself yields nothing further, a new rule would have
only F to work with. It would have to give S directly or supply J,
the sole registered premise for S. The first move is excluded
and the second closes a cycle. The same goes for !S through E.

With the whole creed a single rule could take F and shared worship
to S, if we treated worship as evidence about procession. None of
the six edits does so, which explains why John and the creed agree
below.

The table counts all 64 subsets per row, including the empty set.
Each sign column includes cases with both signs. A clash is the
presence of both signs of any claim. Each group of letters in the
last column causes a clash that disappears if we remove any member.

| Starting evidence | S | !S | Both | Any clash | Minimal clashes |
| --- | ---: | ---: | ---: | ---: | --- |
| Nothing | 0 | 0 | 0 | 16 | CT |
| John1526 | 16 | 16 | 4 | 19 | CT, NDPM |
| 381 | 16 | 16 | 4 | 19 | CT, NDPM |
| Quicumque | 64 | 16 | 16 | 28 | CT, DM |
| 1439 | 64 | 16 | 16 | 48 | D, T |

Erasing F from John gives the first row. Even all six edits now
leave participation open, though CT still produces a clash over
each count. Restoring F lets NDPM produce a clash over the Son
alone. Just one selection contains both minimal conflicts, giving
16 + 4 − 1 = 19 trials with a clash.

The last two witnesses support S in every trial. Yet at Florence
D alone contradicts *ex utroque*, whereas on the distributive
reading of the Quicumque we need M as well. By accepting M a reader
who denies joint origin would have to deny the very participation
the creed affirms.

## Could we tell which rules a reader accepts?

The [study of rule deletion](minimal-rule-set.md) asks which rules
the recorded replies can reveal. At Florence a reader who accepts
P can put it to use. Joint origin gives us both premises, procession
from the Father by `jointfather` and a denial of “alone” by
`jointnotsole`. But the same grant of joint origin gives us
procession from the Son by `jointson`. A reader who rejects P can
therefore give exactly the same answer.

No pool of registered documents can reveal whether a reader
accepts P or M. No document grants N or D directly.
The only registered way to derive N starts from J, which already
gives S. Likewise D comes only from E, which already gives !S.
Even if we asked every question of every pool, readers could
disagree about both rules and agree on every signed consequence.

We can distinguish readers who accept P, M, both, or neither by
letting them grant the denials directly. One question about the
Son distinguishes all four policies exactly when the original
closure contains F, N, and D and leaves S open.
Each rule can then add its own sign. An existing answer would hide
one rule’s effect, and neither rule can supply a missing premise
for the other.

Of the 128 subsets of F, E, J, N, D, S, and !S tried as starting
premises, only the three grants F, N, and D together work. In a
fresh session the reader takes F from John and adds both denials
with the minus signs, allowing another contributor while rejecting
joint origin.

```dialogue
Reader uses John1526
Reader - soleorigin(spirit,father)
Reader - jointorigin(spirit,father,word)
Reader ? proceeds(spirit,word)
```

The registered answer is OPEN. P alone gives SUPPORTED, M alone
OPPOSED, and both rules together BOTH. John’s Latin supplies neither
denial. The comparison of the creed with Florence also lets a
reader supply a premise, but there the reader adds “alone”.

## The registered comparison

In the [original exchange](../../sources/09-florence/dialogue.txt)
both readers start without documents, local grants, or readings.
This shorter exchange keeps the pooled question (`&`) before, during,
and after GreekText temporarily adds “alone”.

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

Read separately before the trial, the two fragments share only F.
Pooling lets one argument draw on both texts. Florence supplies J
throughout, while the temporary “alone” supplies a denial of J
between `push` and `pop`. Hence the sequence SUPPORTED, BOTH, and
SUPPORTED.

A reader could reject P and still give all three answers. To credit
the writers of the creed with P we would need evidence that they
reasoned from a denial of “alone” to the Son as the only possible
further contributor. By the time the Spirit clause names the Son,
the creed has turned from procession to worship.

[Agda’s emitted contexts](../../agda/Sessions.agda#L1034-L1074)
cover the original pooled judgments. The [offline test](../../tests/test_inquiry_extra_axiom.py)
checks the reduction and compares two calculations for every table
entry. One evaluates the extended rules in dependency order. The other
closes the grants under the registered rules before applying the
hypothetical conditions, since neither new answer feeds another rule.

```sh
python3.12 -B -m unittest tests.test_inquiry_extra_axiom
```
