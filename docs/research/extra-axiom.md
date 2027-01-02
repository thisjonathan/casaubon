# Can naming the Father carry the inference to Florence?

In the [Spirit clause of the creed attributed to Constantinople I](../../sources/catalog.json#L79-L94),
*τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον* names the Father as the one from whom
the Holy Spirit proceeds. Only when the creed turns to worship do we
hear *σὺν πατρὶ καὶ υἱῷ*, “with Father and Son”. A writer so ready
to name both may have meant to exclude the Son by naming only
the Father in speaking of procession.

On that reading the creed would contradict the decree of Florence,
which we take to say that the Spirit proceeds jointly from Father
and Son. But how far towards Florence would we get by rejecting
that reading of the creed?

We can hesitate to supply “alone” and still have no reason to
include the Son. Suppose we go further and expressly deny that
the Spirit proceeds from the Father alone. Even that denial names
no one else. To infer **the Son’s participation**, we have to take
the denial, together with the Father’s participation, to require
another contributor to the Spirit’s eternal origin. We also have
to assume that only the Son can fill that place.

Together these assumptions give us an extra rule for inferring
the Son’s participation. John’s Gospel lets us isolate what the
Father’s name contributes to that inference. Florence poses a
further difficulty. If the decree itself gives a reader grounds
to affirm the Son’s participation, how could we tell whether
the reader accepts the rule?

## What would be missing if we erased the Father premise?

In Casaubon an editor records the premises drawn from a passage
as *grants*. For the [381 column, Spirit clause](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
the editor makes two [separate grants](../../sources/03-constantinople/case.json#L15-L18).
The first affirms procession from the Father (**F**, `proceeds(spirit,father)`).
The second concerns shared worship.

To consider F on its own I use [John1526](../../sources/catalog.json#L206-L220).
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

What happens if we read the creed of 381 as exclusive?
The [Florence study](../studies/09-florence.md#try-the-rival-readings)
tries adding E to the creed and denying it in separate trials.
When we add E, we can erase the direct grant of F and still
exclude the Son. The stronger claim that the Father alone is
the origin lets us recover F by `solefather` and exclude the
Son by `solenotson`.

We can use the same test to see whether a conclusion depends
on John’s testimony. Following the
[minimal support argument](theory.md#constructing-the-classes-without-a-table-of-partners),
we remove F while keeping every other input fixed. If the conclusion
survives, we can discard unnecessary premises until we have a
minimal set that proves it without F.

Since F is John’s only grant, erasing it leaves us with no
premise from John. In the [exclusive replacement trial](sign-repair.md),
John’s reader replaces F with E and leaves the other readings
fixed. The reader can then recover F from E.

In the creed of 381, erasing F leaves the grant of shared worship
intact. Withdrawing the whole creed would cost us both grants
from the Spirit clause.

A conclusion may survive the loss of F even if one of the
arguments for it used F. For J and E we can say more.
**No proof of either can use F** as long as we retain [`jointfather` and `solefather`](../../casaubon/corpus.py#L78-L89)
and keep the rules acyclic. To see why, we draw an arrow from
each premise of a rule to its conclusion, keeping affirmations
and denials distinct. Both J and E already lead to F. Any route
from F back to either would complete a cycle, however many steps
we added. In general, if we can follow one or more arrows from
a conclusion to a grant, using that grant in a proof of the
conclusion would give us a path back.

## How little would suffice for the Son?

No path leads from S back to F, so we can try an inference in
the other direction. Suppose we keep John’s *qui a Patre procedit*
and add our denial of “alone”. Under the registered rules we
still have no answer about the Son. With the extra rule we can
infer S. If we now erase John’s clause, the rule loses its premise
that the Father contributes. The denial on its own cannot supply it.

Could a reader use F and a denial of joint origin to argue
against the Son’s participation? To compare the arguments for
S and its denial (!S), I allow six **hypothetical** edits.
Each costs one, whether it adds a local grant or a ground rule.
A denial (`!`) needs evidence. Silence about joint origin won’t do.

* **N** denies that the Father alone is the origin (`!soleorigin(spirit,father)`).
  **D** denies joint origin (`!jointorigin(spirit,father,word)`).
* **P** takes F and N to S. It requires a further contributor and
  identifies the Son as the only candidate.
* **M** takes F and D to !S. It assumes the Son could contribute only
  jointly with the Father. A reader who allows separate contributions
  has reason to resist M.
* **C** and **T** grant `count(principles,one)` and `count(principles,two)`
  respectively. They test whether the count can settle participation.

We want an argument that needs F and at least one other premise.
I exclude giving either answer outright, paraphrasing it, or making
it follow from F alone. Granting E or J would settle participation
even after we erased F, so I exclude those grants too.

Starting from F, we need P to reach S because the registered route
to S requires J, which none of the edits supplies. To use P we
also need N. Together they suffice, so **NP** is the unique minimal
addition for S. Likewise, without E we need M to reach !S and D
to use M. The unique minimal addition for !S is **DM**. A reader
who already accepts P needs only N. Without either new rule even
all four grants fail to settle participation.

NP adds exactly N and S to the closure, the full set of premises
and consequences. We have now reached the two attributions that
the distributive reading of the Quicumque gave us directly.
In both cases joint origin and the count remain OPEN, meaning that
neither affirmation nor denial follows in this fragment. Adding C
settles the count, but no combination of the six edits supplies J.

Could a reader starting from John get by with a single edit
if we widened the choice? Suppose one edit can add any single
signed grant or any one acyclic ground rule with at least one
premise, keeping the same exclusions. No registered rule uses F,
so adding a grant cannot make F necessary.
Since F by itself yields nothing further, a new rule would have
only F to work with. It would have to give S directly or supply J,
the sole registered premise for S. The first move is excluded
and the second closes a cycle. The same goes for !S through E.

The restriction to John’s one grant matters here. With the creed
of 381 a single rule could take F and shared worship to S, if we
treated worship as evidence about procession. None of
the six edits does so, which explains why John and the creed agree
in the table. How do the same edits affect a text that already
affirms the Son’s participation?

For each starting point the table counts all 64 subsets of the
six edits, including the empty set. A trial that yields both S
and !S counts in both sign columns. A clash is the presence of
both signs of any claim. Each group of letters in the last
column causes a clash that disappears if we remove any member
of that group.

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
alone. Of the 64 selections, 16 contain CT and four contain NDPM.
Only the selection of all six contains both groups, giving
16 + 4 − 1 = 19 trials with a clash.

The last two witnesses support S in every trial. Why does D
alone suffice for a clash at Florence? On the collective reading
of *ex utroque*, D denies the very claim Florence grants. On the
distributive reading of the Quicumque, joint origin remains
open. Here we need M as well as D to produce a clash
over S. A reader who accepts M and denies joint origin must deny
the participation the Quicumque affirms.

## Could we tell which rules a reader accepts?

The [study of rule deletion](minimal-rule-set.md) asks which rules
the recorded replies can reveal. At Florence a reader who accepts
P can put it to use. Joint origin gives us both premises, procession
from the Father by `jointfather` and a denial of “alone” by
`jointnotsole`. But the same grant of joint origin gives us
procession from the Son by `jointson`. A reader who rejects P can
therefore give exactly the same answer.

Could we find another document that would bring the difference
to light? No registered document grants N or D directly.
The only registered way to derive N starts from J, which already
gives S. Likewise D comes only from E, which already gives !S.
Pooling documents cannot change how we obtain either denial.
Even if we asked every question of every pool, readers could
disagree about both rules and agree on every signed consequence.

What if we let readers grant the denials directly? One question
about the Son distinguishes readers who accept P, M, both, or neither
exactly when the closure under the registered rules contains
F, N, and D and leaves S open. Each rule can then add its own
sign. An existing answer would hide one rule’s effect, and
neither rule can supply a missing premise for the other.

Of the 128 subsets of F, E, J, N, D, S, and !S tried as starting
premises, only the set consisting of F, N, and D works. In a
fresh session the reader takes F from John and uses the two
minus signs to deny both sole and joint origin. That leaves
room for another contributor while ruling out joint action.

```dialogue
Reader uses John1526
Reader - soleorigin(spirit,father)
Reader - jointorigin(spirit,father,word)
Reader ? proceeds(spirit,word)
```

The registered answer is OPEN. P alone gives SUPPORTED, M alone
OPPOSED, and both rules together BOTH. John’s Latin supplies
neither denial.

## The registered comparison

What evidence of disagreement do we have when we return to the
creed of 381 and Florence? This time the reader of the creed adds “alone”,
the very claim we just asked John’s reader to deny.

In the [original exchange](../../sources/09-florence/dialogue.txt)
both readers start without documents, local grants, or readings.
GreekText reads the creed and UnionText the decree. This shorter
exchange keeps the pooled question about joint origin (`&`) before,
during, and after GreekText temporarily adds “alone”.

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
throughout. Between `push` and `pop`, GreekText’s “alone” gives
us E, from which `solejoint` yields the denial of J. The pooled
answer changes from SUPPORTED to BOTH and returns to SUPPORTED
when GreekText withdraws the premise.

The clash depends on taking the Father’s name in the creed to
exclude the Son. A reader could reject P and still give all
three answers. To credit the writers of the creed with P we
would need evidence that they took the Father’s participation
and a denial of “alone” to require a further contributor who
could only be the Son. By the time the Spirit clause names the
Son, the creed has turned from procession to worship.

[Agda’s emitted contexts](../../agda/Sessions.agda#L1034-L1074)
cover the original pooled judgments. The [offline test](../../tests/test_inquiry_extra_axiom.py)
checks the reduction and compares two calculations for every table
entry. One evaluates the extended rules in dependency order. The other
closes the grants under the registered rules before applying the
hypothetical conditions, since neither new answer feeds another rule.

```sh
python3.12 -B -m unittest tests.test_inquiry_extra_axiom
```
