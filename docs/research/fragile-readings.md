# Which distinction is easiest to lose when an editor withholds premises?

[Investigations](README.md) · [Source notes](../../sources/05-chalcedon/README.md) · [Executable check](../../tests/test_inquiry_fragile_readings.py)

In his analogy of soul and flesh, Vincent of Lérins describes the Word
uniting himself to humanity *non confundendo*. The
[local excerpt and gloss](../../sources/catalog.json#L285-L301)
render this “without confusion”. Does that qualification warrant a
denial of fusion in the precise sense disputed by readers of “one
nature”? The [mapping for `Vincent14`](../../sources/05-chalcedon/case.json)
says it does. An editor who hesitates over that identification could
retain union and the denial of change while withholding `!fusion`.
Vincent would then leave fusion as open as the count of natures.

How much more would an editor have to withhold before **every** fragment
gave the same answer to fusion and to a count of exactly one nature?
Three witnesses distinguish the readings, whereas only two distinguish
natural from personal will. If each difference cost one premise, the
distinction about will would be uniquely vulnerable. In fact the two
distinctions tie. Each takes three withdrawals from a common mapping,
or two on one side and one on the other if the mappings can differ.

## Where does the third withdrawal go?

A record gives one answer per fragment, keeping all 22 keys separate.
Each answer reports whether the claim follows and whether its signed
denial follows. OPEN means that neither follows from these premises.
A withdrawal removes one direct grant at one key, after which all
consequences are computed afresh. No witness goes missing and no
answer is miscopied.

After Vincent’s denial goes, two differences remain. The
[Exposition following the five synods](../../sources/07-wills/case.json)
at `681` counts two natures, excluding one, while Cairo (`2014`, §§4–5)
denies fusion. Withholding the count at the council and the denial at
Cairo completes the tie. Both readings still meet opposition at
[Chalcedon, final confession](../../sources/05-chalcedon/case.json)
and [Constantinople II, anathemas 7–8](../../sources/06-one-nature/case.json).
Every other entry is OPEN. Where the
[one-withdrawal comparison](README.md#what-if-the-copy-omits-the-editors-decision)
needed a missing entry at Cairo to make the records coincide,
withholding Cairo’s denial now suffices to keep the record intact.

For “one will” the extra cost falls inside Cairo §8. The
[case 07 account](../../sources/07-wills/README.md) assigns two natural
wills both to the council’s Exposition on natural volitions and to
Cairo. Only Cairo assigns one personal will. Withholding both natural
counts leaves the personal affirmation standing there. Conversely,
withholding that affirmation alone leaves the natural reading OPPOSED.
Agreement between the wills and the unity of the subject supply no
personal count under these rules.

In the [original dialogue](../../sources/07-wills/dialogue.txt) and its
[eight-move reduction](error-correction.md#two-ways-to-get-the-same-record),
A and B start without local grants or chosen readings and deliberately
share `681`. The question moves from AMBIGUOUS to OPPOSED for A’s
natural reading and OPEN for B’s personal reading. Only B adds Cairo,
obtaining SUPPORTED. Our comparison takes Cairo separately, as in
[OneWill.certified](../../agda/Separation.agda), so that each withdrawal
can be charged to the passage that supplied the grant.

## When can one withdrawal serve both readings?

[Independent.combine](../../agda/Observations.agda) lets us assemble
one mapping from local choices that produce a tie at each document.
We can apply it here because a choice at Vincent leaves the editor
free to decide what to retain at Cairo. To find the least cost we
also need to know which proofs overlap.
At every differing entry in this study the two answers have no sign
in common. Since deleting premises can only remove derivations, the
only possible tie there is OPEN. Entries already alike can stay intact.

Each proof of either sign at a key uses a set of direct grants.
The answer becomes OPEN exactly when the editor removes at least
one grant from every such set. Any missed proof survives, and any
surviving proof would have been missed. With **independent** mappings
each side therefore pays its own minimum. With a **shared** mapping
the same withdrawals must meet both families of proofs. The local
minima add across keys because grants are charged by document and
the minimizing choices can be combined. This also gives simultaneous
minima for both independent accounts, so their larger cost is the least
uniform budget per account.

Thus the shared minimum lies between the larger independent cost and
the sum. A common choice works on each side, and the union of separate
choices clears both sides at every difference. The latter argument
would need reconsideration for answers sharing a sign, or for a
convention binding several passages together.

| Phrase | Readings | Differing keys | Independent left, right | Per account | Total independent | Shared |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| one hypostasis | essence / person | 4 | 4, 3 | 4 | 7 | 7 |
| three hypostases | essence / person | 4 | 4, 3 | 4 | 7 | 7 |
| one will | natural / personal | 2 | 2, 1 | 2 | 3 | 3 |
| two wills | natural / personal | 2 | 2, 1 | 2 | 3 | 3 |
| one nature | union / fusion | 4 | 3, 4 | 4 | 7 | 4 |
| one nature | union / number | 4 | 3, 3 | 3 | 6 | 6 |
| one nature | fusion / number | 3 | 2, 1 | 2 | 3 | 3 |
| one incarnate nature | union / fusion | 4 | 3, 4 | 4 | 7 | 4 |
| one incarnate nature | union / number | 4 | 3, 3 | 3 | 6 | 6 |
| one incarnate nature | fusion / number | 3 | 2, 1 | 2 | 3 | 3 |
| god suffered | flesh / divinity | 7 | 6, 4 | 6 | 10 | 10 |

The two comparisons involving union reverse order. With separate
accounts, union and number can coincide on three withdrawals apiece,
while fusion needs four on its side. Under a common mapping three
of the four denials of fusion do double duty. At `451`, `553` and `2014`,
each denial also supplies a premise of the
[rule for union without fusion or division](../../casaubon/corpus.py#L74-L75).
Vincent lacks the denial of division, so only the fusion answer changes
there. The count of two natures, by contrast, plays no part in that
rule. At `451` and `553` the editor must withdraw the count as well
as break the argument for union, bringing the shared cost to six.

Even one answer can require two withdrawals. In
[`Cyril12`, anathema 12](../../sources/04-ephesus/case.json), suffering
in the flesh is granted directly and follows again from crucifixion.
The cost measures how the editor recorded the argument. It gives no
reason to prefer one interpretation of Vincent’s Latin.

## Scope and offline check

The test covers all eleven within-phrase pairs and 114 direct grants.
It compares all 539 local contexts obtained by withholding zero, one
or two grants per document, pairing contexts independently and also
using each in common. Every differing entry admits a common tie within
two withdrawals, so larger local choices cannot improve that cost.
Each side can already reach OPEN within two, which also bounds the
independent search. A separate backward construction enumerates proof
leaves and tests subsets in increasing size through the first set
meeting every proof. These minima concern the registered rules and
arbitrary grant omissions. Neither passage deletions nor historical
plausibility constrain the choices.

Only the local records were consulted for [Vincent, *Commonitorium*
XIV](https://thelatinlibrary.com/vicentius.html),
[Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm)
and [Cairo](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).
The linked editions remain unconsulted. The cost argument goes beyond
the Agda checks of the specified contexts.

```sh
python3.12 -B -m unittest tests.test_inquiry_fragile_readings
```
