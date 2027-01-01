# Does a smallest repair preserve everything the speakers agree on?

[Investigations](README.md) · [Procession](../studies/13-procession.md) · [Executable comparison](../../tests/test_inquiry_sign_repair.py)

Cross out “alone” in “the Spirit proceeds from the Father alone”
and you can still read “the Spirit proceeds from the Father”.
In John 15:26 the [local Latin catalog](../../sources/catalog.json#L206-L268)
already gives us *qui a Patre procedit*, “who proceeds from the Father”.
Suppose a reader takes the clause to name every source of the Holy
Spirit’s eternal origin and records only “from the Father alone”.

A reader of Augustine takes Father and Son together to be the source.
If “from” means that each has a part in the Spirit’s origin, both
readers can say “from the Father”. They disagree about the Son.

What happens to their agreement if John’s reader withdraws the claim
that the Father alone is the source? In this comparison we can strike
out a whole entry, but we cannot edit it word by word. John’s reader
has just one entry. Withdrawing it ends the dispute. On the evidence
that remains, **only Augustine’s reader** can say “from the Father”.

It might seem wasteful to record “from the Father” separately when
“from the Father alone” already implies it. Yet that second entry
would let John’s reader give up exclusivity and still cite *a Patre*.
We will compare the concessions available to each reader to see why
it matters who yields. Then we will ask how keeping the weaker claim
can raise the cost of ending a dispute when other speakers join in.

## What does each reader grant?

A **grant** is a claim a reader accepts directly. The
[registered reading](../../sources/13-procession/case.json) of
[`John1526`, Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
grants procession from the Father (**F**, `proceeds(spirit,father)`)
and leaves exclusivity open. In the trial called **exclusive
replacement** we substitute the Father alone (**E**,
`soleorigin(spirit,father)`) for F. The [source note](../../sources/13-procession/README.md)
suggests adding E to F instead. Neither trial takes “alone” from the Latin.

The [Quicumque, Spirit clause](https://sourcebooks.fordham.edu/source/quicumque.asp)
gives us *a Patre et Filio*. Applying “from” to each name separately,
we grant F and procession from the Son (**S**, `proceeds(spirit,word)`).
Here `word` names the Son. The creed also denies that the Spirit was
created.

For [`Augustine5`, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
*unum principium* gives us a count of one principle, or source.
The excerpt names neither the Father nor the Son. We rely on the
catalog editor’s account of the preceding argument to identify
Father and Son together as that source (**J**, `jointorigin(spirit,father,word)`).
With the count alone we could identify neither participant and would
have neither agreement nor dispute with John’s reader.

[`1439`, Florence, *Laetentur caeli*, §1300, concluding clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm)
says both *ex utroque* (from both) and *ab uno principio* (from one
principle). Its [mapping](../../sources/09-florence/case.json) likewise
grants J and the count. We used the local excerpts and notes. The
external editions remain unconsulted.

The [rules](../../casaubon/corpus.py#L78-L89) give the readers of
John and Augustine different grounds for F. If the Father is the
sole source (E), he is a source. If Father and Son are the source
together (J), we take each to participate in the Spirit’s origin.
That step lets us infer both F and S from J without assuming that
either acts separately.

The same step brings the readers into conflict over S, since E
excludes the Son’s participation. And each account rules out the
other’s starting point. E denies J, and J denies E. Pooling the two
accounts therefore gives us three **clashes**. For each of S, E,
and J we can prove both signs, the affirmation and the denial.
A denial supplies no proof that the affirmation is underivable.

## Which agreements survive?

We compare the documents in pairs, one per speaker. A **repair**
clears every clash by withdrawing direct grants. Each withdrawal
costs one per speaker, even for identical grants. We count all ties
at the least cost. Weakening E to F in one move would change the
experiment.

To check for clashes we pool the surviving grants and apply the rules
until nothing more follows. This gives the **closure** of the pool.
To measure agreement we take each speaker’s closure separately and
keep only the signs common to both.

With the registered readings only [Nicaea and Arius](../../sources/01-nicaea/case.json)
clash. [`325`, profession §1 and anathemas §2](https://www.papalencyclicals.net/councils/ecum01.htm)
and [`Arius`, close of the letter in Theodoret I.4](https://www.newadvent.org/fathers/27021.htm)
both grant that the Father begets the Son (**B**, `begotten(word,father)`).
The mapping takes Arius to assert that before his generation the Son
did not exist (**P**, `priorabsence(word)`). It reads the council’s
condemnation as **−P**. Treating the quotation as mere mention would
remove the dispute.

When we replace F with E in John’s record and leave the other
readings fixed, four pairs clash. Each pair has two ways to end
the dispute at the cost of one grant. The last column counts how many
of those two repairs preserve everything the speakers agreed on.
Each arrow leads from a single withdrawal to the entire agreement
left afterwards (∅ means none).

| Speakers | Clashes | Shared before | First withdrawal → shared after | Second withdrawal → shared after | Preserve |
| --- | --- | --- | --- | --- | ---: |
| 325 / Arius | P | B | 325 −P → B | Arius P → B | 2 |
| John1526 / Quicumque | S | F | John1526 E → ∅ | Quicumque S → F | 1 |
| John1526 / Augustine5 | S, E, J | F | John1526 E → ∅ | Augustine5 J → ∅ | 0 |
| John1526 / 1439 | S, E, J | F | John1526 E → ∅ | 1439 J → ∅ | 0 |

Nicaea and Arius can each surrender the disputed claim and still
affirm that the Father begets the Son. In the second row only the
reader of the creed has that freedom. Since we recorded a separate
grant for each name in *a Patre et Filio*, the reader can give up
“from the Son” and keep “from the Father”.

Why does neither withdrawal preserve the agreement in the third row?
We have seen what John’s reader loses by withdrawing E. If Augustine’s
reader yields instead, withdrawing J leaves a count of one principle
but no way to identify the Father as a participant. John’s reader can
still prove F from E. Either way, **the pool still gives us F**.
Only when we ask each reader separately do we discover that we can
no longer cite both. The same holds for Florence because we recorded
*ex utroque* as a single joint claim.

## Why can an apparently redundant grant matter?

The [procession study](../studies/13-procession.md#can-q-accept-an-open-claim-without-a-clash)
explains why the creed gives one clash and the joint reading three.
Yet one withdrawal clears all three. To prove both signs of S we
need J for the affirmation and E for the denial. To prove both signs
of E we need E itself and J for its denial. For J the roles reverse.
The same two entries thus appear in every dispute. What would we
have to check if a reader had more than one way to prove a sign?

The whole-document [union theorem](theory.md#one-theorem-about-all-selections)
does not cover cuts within a passage. We can instead use the
[minimal support argument](theory.md#constructing-the-classes-without-a-table-of-partners).
A **support** lists enough direct grants to prove a sign, here keeping
each speaker’s name beside each grant. It is minimal if dropping
any entry leaves too little to prove the sign.
[GrantSupports](../../agda/GrantSupports.agda#L128-L163) relates such
minimal contexts to the premises used at the leaves of a proof.

For each clash we combine every minimal support for the affirmation
with each minimal support for the denial. **A repair must remove
at least one entry from every combined list.** An untouched list
would let us repeat both proofs. This condition also suffices.
If a clash survived, we could trim each of its two finite supports
until it was minimal, giving us an untouched list.

When the least cost is one, the smallest repairs are exactly
the entries common to all the lists.
To keep every agreement as well, we must spare any entry that either
speaker needs in every proof of some shared sign.

In the third row both E and J occur on every combined list, yet
each is indispensable to its owner’s proof of F. Recording F
alongside E gives John’s reader a second proof. Could that extra
entry also prevent a repair?

## Which repairs survive a separate record of the conclusion?

Let k be the least number of withdrawals that clears every clash.
A reader now records a sign s that the pool already proves. This
new grant can be withdrawn separately. The initial pooled closure
stays fixed, and **the new minimum is k or k + 1**.

At least k old grants must go, since adding a premise preserves any
clash among the old grants. At cost k we must therefore keep the new
grant. For each old minimum repair we restore s and draw all the
conclusions again. The repairs that leave no clash are precisely the
repairs of cost k. If none succeeds, withdrawing the new grant along
with any old minimum repair works at cost k + 1.

We can start this check with the conclusions we already drew after
each repair. Write A for the surviving old signs before inference
and C for closure. The symbol ∪ joins two sets. Adding s before
or after drawing those conclusions gives the same result.

$$
C(A \cup \{s\}) = C(C(A) \cup \{s\}).
$$

Since C(A) includes A, every proof on the left works on the right.
Conversely, the left side already contains C(A) and s and is closed
under the rules, so the right side adds nothing. Applying the rules
again matters because a consequence of s may conflict with a surviving
claim even when the denial of s is absent.

If s still follows after withdrawal, restoring it changes nothing
in the pool. Suppose more than k speakers can each prove s from
their own grants. Since each withdrawal affects only one speaker,
at least one proof remains intact after any k withdrawals. Hence
**every minimum repair survives**.

In each of John’s three encounters in the table, two speakers can
prove F and one withdrawal suffices. So when we record **E and F**
for John, all the smallest repairs stay the same, as do the initial
answers. Yet the counts of repairs preserving agreement become
**2, 2, 1, 1** in table order. In the third row, for instance,
John’s reader can now withdraw E and still cite F directly while
Augustine’s reader infers F from J. If Augustine’s reader withdraws
J instead, the extra entry in John’s record is of no help to the
reader left with just the count. What if a repair can take both
readers’ proofs at once?

## When both proofs of procession can be withdrawn

Let X grant E and Y grant J. A hypothetical third speaker Z denies
that the Spirit proceeds from the Father (**D**, `!proceeds(spirit,father)`).
Neither `John1526` nor `Augustine5` supplies this denial. It challenges
the very claim X and Y share.

Every pair clashes. E and J disagree about the Son, and each gives
us F against D. Since any one grant can stand alone, the smallest
repairs withdraw {E, J}, {E, D}, or {J, D}. The first lets Z keep
the denial by removing both grounds for the affirmation.

Once X records F separately, withdrawing {E, J} leaves X affirming
what Z denies. The initial pool gives exactly the same answers and
the least cost is still two, but **only {E, D} and {J, D}** remain.
Both require Z to yield. Only {E, D} preserves the agreement between
X and Y, since X keeps F directly and Y can still infer it from J.

Return to X with E alone and add a fourth hypothetical speaker W.
W grants the same denial as Z, here called D′ to mark its owner.
Now the only two-grant repair withdraws {E, J}. Keeping either
would require removing both denials, and removing both would leave
E at odds with J. Once X also records F,
even {E, J} fails. The three cheapest choices are now {E, J, F},
{E, D, D′}, and {J, D, D′}. Counting the denials as one would hide
the increase.

Agda, the proof checker, verifies verdicts in the contexts it receives
and the support results cited above. The repair theorem is proved here
on paper.

Neither proof tells us that John meant “alone”. Recording *a Patre*
separately lets a reader retract that interpretation without
retracting the words that prompted it.

## A replay of the loss

Each dialogue starts afresh without books, commitments, or chosen
readings. A `+` records a grant for X (John’s reader) or Y (Augustine’s).
The first two `?` lines ask each reader about the Father. Only the
last question pools their premises, asking about the Son.

```text
X + soleorigin(spirit,father)
Y + count(principles,one)
Y + jointorigin(spirit,father,word)
X ? proceeds(spirit,father)
Y ? proceeds(spirit,father)
X&Y ? proceeds(spirit,word)
```

Deleting the count gives the smallest premises for the same three
answers, SUPPORTED, SUPPORTED, and BOTH.

```text
X + soleorigin(spirit,father)
Y + jointorigin(spirit,father,word)
X ? proceeds(spirit,father)
Y ? proceeds(spirit,father)
X&Y ? proceeds(spirit,word)
```

In either dialogue, deleting X’s premise leaves X’s answer OPEN
and the pooled answer on the Son SUPPORTED. Deleting Y’s joint
premise leaves Y’s answer OPEN and the pooled answer OPPOSED.
Where the pool once gave both signs, it now gives only the
affirmation or only the denial. OPEN means neither sign follows
from that reader’s remaining fragment. No further deletion can
restore the lost proof.

The [offline test](../../tests/test_inquiry_sign_repair.py) checks all
231 unordered pairs of distinct keys under each of the three assignments.
For every clashing pair it tries every single withdrawal, always
finding a repair (8 trials at baseline, 18 under replacement, and 21
under addition). It also reconstructs proof supports backwards and
checks the two dialogues against the certificate generator.

For the constructed pools the test includes the empty withdrawal and
finishes every size through the first success. With Z it examines
1 + 3 + 3 choices before adding F and 1 + 4 + 6 afterwards. With Z
and W the corresponding totals are 1 + 4 + 6 and 1 + 5 + 10 + 10.
For each old minimum it compares the result of restoring F to the
closed survivors with a fresh calculation from the remaining grants.

```sh
python3.12 -B -m unittest tests.test_inquiry_sign_repair
```
