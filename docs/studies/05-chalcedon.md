# Chalcedon · How far does “without confusion” take us?

Vincent and the Definition both give us grounds to deny fusion. Can we
also deny division? Start with the two passages side by side. From the
repository root run `python3.12 -B -m casaubon catalog --case 05`.

## Vincent14 · Who remains unchanged?

[vincent-union](../../sources/catalog.json#L285-L301) records Vincent of
Lérins, *Commonitorium*, **XIV, analogy of soul and flesh**. The catalog
credits [The Latin Library](https://thelatinlibrary.com/vicentius.html).

> Verbum Deus, absque ulla sui conversione, uniendo se homini, non confundendo, non imitando factus est homo, sed subsistendo

Local English gloss

> God the Word became human without any change of himself, uniting himself to humanity, without confusion or imitation, by subsisting.

Follow *se* and *sui* back to the Word. The [three direct grants](../../sources/05-chalcedon/case.json#L28-L37)
take *uniendo se homini* as `union`, *non confundendo* as `!fusion`
and *absque ulla sui conversione* as `!changed`. The gloss says “of
himself”. The [predicate](../../casaubon/corpus.py#L45) has no slot for
whose change is excluded. A [narrower reading](../../sources/05-chalcedon/README.md#L21-L30)
could keep the first two grants and withhold the third. Try that below.
Neither *non imitando* nor the analogy in the locator supplies a numerical
premise in this mapping.

## 451 · Count first, then read each adverb

[chalcedon-natures](../../sources/catalog.json#L156-L174) records the
Definition of Chalcedon, **Final confession, four adverbs**, from
[Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Local English gloss

> Recognized in two natures without confusion, change, division or separation.

| Greek | Direct grant in the editorial reading | What Vincent’s mapping shares |
| --- | --- | --- |
| ἐν δύο φύσεσιν | `count(natures,two)` | No count |
| ἀσυγχύτως | `!fusion` | *non confundendo* |
| ἀτρέπτως | `!changed` | *absque ulla sui conversione*, with the scope caveat above |
| ἀδιαιρέτως | `!divided` | No corresponding grant |
| ἀχωρίστως | `!separated` | No corresponding grant |

The [wider mapping](../../sources/05-chalcedon/case.json#L4-L25) places
all five under **Definition, final confession** alongside `union` and
`count(subjects,one)`. Those last two come from the wider reading of
[one Son and the union](../../sources/05-chalcedon/README.md#L3-L12).
The separate heading **Definition, exclusions** supplies
`!suffered(word,divine)`. The [case’s link to the Definition](https://www.papalencyclicals.net/councils/ecum04.htm)
differs from the catalog’s Greek source. Only local records were consulted.
All external links here identify sources for further checking.

## Ask the same question twice

Run `python3.12 -B dialogue.py` at the repository root and paste this
[dialogue](../dialogues/README.md) into a fresh session. Begin without
documents, commitments or readings. Each hypothetical reader selects
one fragment privately. “One nature” is a trial question in the
[interpreter’s vocabulary](../../casaubon/dialogue.py#L40-L55).
The comments give expected answers. On a `+` line the answer precedes
the commitment.

```text
V uses Vincent14
V ? union                # SUPPORTED
V ? !fusion              # SUPPORTED
V ? !changed             # SUPPORTED
V ? count(natures,two)   # OPEN
V ? !divided             # OPEN
V ? !separated           # OPEN
V read nature union
V ? one nature           # OPEN

C uses 451
C ? union                # SUPPORTED
C ? !fusion              # SUPPORTED
C ? !changed             # SUPPORTED
C ? count(natures,two)   # SUPPORTED
C ? !divided             # SUPPORTED
C ? !separated           # SUPPORTED
C read nature union
C ? one nature           # SUPPORTED
C read nature number
C ? one nature           # OPPOSED
C read nature fusion
C ? one nature           # OPPOSED

# Hypothetical additions to Vincent, one at a time
push
V + count(natures,two)   # OPEN
V ? united               # OPEN
pop
push
V + !divided             # OPEN
V ? united               # SUPPORTED
V ? count(natures,two)   # OPEN
pop
V ? united               # OPEN

# Hypothetical narrower reading of Vincent, starting empty
Trial + union            # OPEN
Trial + !fusion          # OPEN
Trial ? !changed         # OPEN
```

**Find the missing premise.** The [rule for `united`](../../casaubon/corpus.py#L74-L75)
reads “one nature” weakly as union without fusion or division. Both
readers have `union` and `!fusion`. Only C has `!divided`. Adding two
natures to V leaves the gap intact. Adding just the denial of division
closes it while leaving the count open. Neither `!changed` nor
`!separated` is required by this rule. Each `pop` restores V’s original
grants. Trial withholds the broad denial of change. Its `!changed`
is now `OPEN` where V’s was `SUPPORTED`.

**Hold the document fixed.** C’s numerical question is
`count(natures,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes one on the same axis as two. Counting one subject poses no
conflict. C’s fusion question is also opposed, this time by a direct
denial. The three readings change the question while keeping every
grant fixed.

**Check the boundary.** Run `python3.12 -B dialogue.py --common Vincent14 451`.
The separate closures intersect in just `!changed`, `!fusion` and `union`.
Pooling with `V&C ? united` would let C supply the missing premise.
An `OPEN` answer means neither sign follows in the selected fragment
under these rules. It cannot tell us whether Vincent accepted division.

## Return to the canonical exchange

Run `python3.12 -B -m casaubon run 05` for the [original transcript](../../sources/05-chalcedon/dialogue.txt).
To isolate division, keep only lines 2 and 7 in a fresh session.

```text
use 451
A ? divided
```

Here `451` is shared. Expect `OPPOSED` for the affirmation, matching
C’s `SUPPORTED` for the denial. In [answer 40](../../agda/Sessions.agda#L571-L579)
`proof-13` derives the signed denial and `absent-12` separately takes
any derivation of the affirmation to the empty type. The latter is
constructive negation of derivability. [Agda checks emitted contexts](../../agda/README.md#what-the-check-establishes).
The expanded dialogue above runs in Python. Its historical readings
remain editorial judgments.
