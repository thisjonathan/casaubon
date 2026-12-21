# Constantinople III and Cairo · Whose “one will”?

What changes when “one will” names the will of the acting subject
instead of a natural faculty? The two natural wills in the selected
clauses of Constantinople III rule out a single natural will. They
leave the personal question open. Cairo retains both natural wills
and attributes one personal will to the acting subject.

## From a phrase to a count

The catalog entry [chalcedon-natures](../../sources/catalog.json#L156-L174),
key `451`, transcribes Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Its local gloss reads

> Recognized in two natures without confusion, change, division or separation.

In *ἐν δύο φύσεσιν* the numeral counts natures. The editor maps it
to `count(natures,two)` and reads the four adverbs as constraints on
the union. The quotation neither counts wills nor distinguishes the
later senses of “will” at issue here.

The [Chalcedon study](05-chalcedon.md) lets us test whether a wider
reading of the Definition closes that gap. The fragment `451` adds,
among other grants, one subject and union to the five grants of the
excerpt. Even then, both `count(naturalwills,two)` and
`count(personalwills,one)` remain **OPEN**. The [proof note on natural faculties](../../agda/README.md#what-forces-two-natural-wills)
illustrates a possible extra premise. If each nature has a will and
the will identifies its nature of origin, the two natures must have
distinct wills. That hypothetical argument concerns natural faculties alone.

## Whose will at Nicomedia?

What if “will” names the Son himself? In chapter 1, section 1 of the
[Greek edition](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml)
(`decrees-grc` 1.1), Constantine writes to the church at Nicomedia.
After speaking of the Father he turns to the Son, “υἱὸν δέ, τοῦτ᾿”,
then “τὴν τοῦ πατρὸς βούλησιν”. The
[Latin translation](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml)
(`decrees-lat` 1.1) makes the connection explicit with *hoc est* in
“filium autem, hoc est voluntatem patris”. My tentative local gloss
of the Latin is “the Son, that is, the Father’s will”. The Greek
genitive *τοῦ πατρὸς* likewise answers “whose?”

Both XML headers list Athanasius of Alexandria under
*De decretis Nicaenae synodi (Chapters 41 and 42)*. The salutations
identify Constantine as the speaker. Transmission of his words gives
us no separate endorsement by Athanasius. The translation helps us
read the Greek but adds no independent vote for a count.

One might hear a personal count here because the singular “will”
designates one person. But “the Son is called the Father’s will”
and “the Son has one will” reverse the Son’s role in the sentence.
The latter makes him the bearer of what we count. Neither version
enumerates the wills of the acting Christ or distributes faculties
between his natures. Neither reader key supplies a case grant.

In this hypothetical trial B first reports that proposed personal
count (`~`), then accepts it (`+`). With only `681` shared, the report
leaves the personal question **OPEN**. B’s commitment alone makes it
**SUPPORTED**. One natural will remains **OPPOSED** throughout.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.1
python3.12 -B -m casaubon.patristics decrees-lat 1.1
python3.12 -B dialogue.py <<'END'
use 681
B ~ count(personalwills,one)
B ? count(personalwills,one)
B + count(personalwills,one)
B ? count(personalwills,one)
B ? count(naturalwills,one)
END
```

## Does one agent imply one operation?

In 1.1 Constantine calls the Son the Father’s will. In 1.2 that will
becomes the grammatical subject of verbs of action. What could a reader
now count?

| Passage | How the Son comes forth | Subject | Coordinated verbs |
| --- | --- | --- | --- |
| [`decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L141-L148) | “ἀμερίστῳ προελεύσει” | “ἡ γὰρ βούλησις” | “πράττει τε καὶ διοικεῖ” |
| [`decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L125-L132) | “individua proeessione” | “Voluntas enim” | “et agit et administrat” |

My tentative local glosses for the corresponding phrases are “by an
undivided coming forth”, “for the will” and “both acts and governs”.
The Latin translation retains the Greek pairing. In both, the intervening
words describe things requiring different care according to the character
of each (also a tentative gloss).

One might read governing as a description of how the will acts. The two
verbs then describe one sustained activity across diverse objects. The
singular subject supports that reading, and the preceding language of
indivisibility makes it attractive. Yet “undivided” qualifies the coming
forth. The verbs tell us what the same agent does. Even if they describe
a single undertaking, why must it draw on exactly one natural principle
of action? That further premise would turn unity of agency into
`count(operations,one)`. Neither the number of subjects nor the number
of verbs settles that count. The [case mapping](../../sources/07-wills/case.json#L8-L21)
illustrates the alternative with one subject and two natural operations.

This hypothetical trial starts afresh with shared `681`, no readings and
no commitments. The explicit questions keep the three counts separate.
B alone accepts the proposed inference on turn 5. Neither reader key
enters the grants.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.2
python3.12 -B -m casaubon.patristics decrees-lat 1.2
python3.12 -B dialogue.py <<'OPERATIONS'
use 681
B ? count(operations,one)
B ? count(personalwills,one)
B ? count(naturalwills,one)
B + count(operations,one)
B ? count(operations,one)
B ? count(personalwills,one)
B ? count(naturalwills,one)
OPERATIONS
```

One operation moves from **OPPOSED** to **BOTH**. B supplies its only
affirmation. The direct grant of two operations from `681` still yields
the denial through `operationsTwoExcludesOne`. The commitment also
triggers a conflict over two operations because one excludes two in
return. One personal will stays **OPEN** in this fragment. One natural
will stays **OPPOSED** by `naturalwillsTwoExcludesOne` from the separate
grant of two natural wills. [Agda answer 63](../../agda/Sessions.agda#L835-L846)
checks the original opposition under `681`. The added commitment and
its consequences belong to the Python trial.

## Whose command does creation receive?

In 1.2 the will acts and governs. Where does it remain while it acts?
In [`decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L146-L148)
the line breaks after *τῷ*.

```grc
ἡ γὰρ βούλησις ὁμοῦ καὶ τῷ
>αὐτῆς ἐμπέπηγε
```

The [Latin translation, `decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L130-L132)
reads “in habitaculo suo simul fixa est”. My tentative local gloss is
“at the same time it is fixed in its own dwelling”. The dwelling belongs
to the will. The Latin gives us an image for how the Son can come forth
and remain in the Father. It gives us no warrant to insert a noun after
*τῷ* in the Greek or to make the Son the possessor of a faculty.

In 1.3 Constantine asks whether anything stands between Father and Son.
His answer is “nothing” in my tentative gloss. Who now receives the command? In
[`decrees-grc` 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L151-L152)
the subject of *παρείληφε* is

```grc
αὕτη γὰρ ἡ τῶν
πραγμάτων συμπλήρωσις
```

My tentative local gloss is “for this fullness of things”.
Creation receives the will’s command. The same shift appears in the
[Latin translation, `decrees-lat` 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L134-L139).
In “rerum plenitudo sensu accepit voluntatis praeceptum” it is the
fullness of things that receives, and *voluntatis* tells us whose
command it receives.

What does the translation make explicit? The corresponding lines in
[`decrees-grc` 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L150-L155)
break twice at crucial points.

```grc
παρείληφε τὸ τῆς βουλήσεως πρόσ-
 >ταγμα, οὐχὶ δὲ μερισθεῖσαν ἐκ τῆς τοῦ πατρὸς οὐσίας τὴν
>διέστησεν.
```

The first break divides the word for command. At the second, the
article *τὴν* is followed across the line by the verb *διέστησεν*.
The Latin reads “non autem divisam ex patris substantia voluntatem separavit”.
My tentative gloss is “but it did not separate off a will divided
from the Father’s substance”. Latin names the object *voluntatem*.
The Greek paragraph has no second noun for will at that point.

Whose will? In 1.1 the genitive explicitly names the Father as its
possessor. The subject “the will” in 1.2 leaves the possessor unnamed.
In 1.3 “the Father’s” qualifies substance, and “the will’s” qualifies
command. Identifying the commanding will with the Son of 1.1 is a
contextual inference. The question about Father and Son and the denial
of separation favour that continuity. On an analogy reading, a will can
govern what lies outside it while remaining with its bearer. That would illustrate how
the Son acts in creation while remaining in the Father. Neither reading
requires Constantine to attribute a distinct faculty to the Son, much
less to count the natural wills of the incarnate Christ. Even if the
command identifies a single speaker, the personal count asks how many
wills that speaker has. Neither count enters the grants.

What if a reader nevertheless took the single commanding will to exhaust
Christ’s natural wills? This hypothetical trial starts with no readings
or commitments and shares only `681`.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.3
python3.12 -B -m casaubon.patristics decrees-lat 1.3
python3.12 -B dialogue.py <<'NATURAL'
use 681
B ~ count(naturalwills,one)
B ? count(naturalwills,one)
B ? count(personalwills,one)
B + count(naturalwills,one)
B ? count(naturalwills,one)
B ? count(personalwills,one)
NATURAL
```

Reporting one natural will leaves it **OPPOSED**. Accepting it yields
**BOTH**. B supplies the affirmation while the council’s grant of two
still yields the signed denial by `naturalwillsTwoExcludesOne`.
One personal will remains **OPEN** in this fragment before and after
the commitment. In the 1.1 trial B filled that gap. Here B introduces
a conflict on the natural count alone.

What if B only reports the proposed count? With the `B +` line omitted
from each will trial, the final questions give the same pair in both
sessions. One personal will is **OPEN** and one natural will is
**OPPOSED**. The difference between the trials depends on which claim
B accepts.

### Editions for the Nicomedia passages

The [reader guide](../../sources/_texts/first1k/README.md) identifies
Loeschke and Heinemann’s *Gelasius Kirchengeschichte* (1918). The XML
publication statements date to 2016. Neither date belongs to the address.
The [manifest](../../sources/_texts/first1k/editions.json) supplies the revision
for these short excerpts from Open Greek and Latin’s First1KGreek
[Greek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml)
and [Latin](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml)
texts, 1.1–1.3, p. 193, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The two Greek snippets in 1.1 omit the intervening line break and `>`
marker. The table extracts separate phrases without intervening text.
The Greek blocks retain line breaks and display `&gt;` as `>`.
The command excerpt in 1.3 omits the XML line tag. The Latin dwelling
excerpt joins two lines with a space. Spelling is unchanged, including Latin
*proeessione*. I consulted the local XML only, without checking the
printed pages or manuscripts.

## What each document contributes

The catalog has no transcription or gloss for either case 07 document.
The evidence here consists of the [local summaries](../../sources/07-wills/README.md#L5-L14)
and their [editorial mapping](../../sources/07-wills/case.json).
“One will” and “two wills” are English [dialogue phrases](../../casaubon/dialogue.py#L39-L57).
The external links identify editions that were not consulted.

**`681` · [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm).**
In the local account of the *Exposition of faith*, just after the summary
of the five synods, the human will follows the divine. That description
distinguishes the will that follows from the one it follows. To equate
their agreement with a single natural will would contradict the explicit
count of two.

| Local locator | Relevant direct signed grants |
| --- | --- |
| [Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15) | `count(subjects,one)`, `count(natures,two)`, `union` |
| [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21) | `count(naturalwills,two)`, `count(operations,two)`, `concord`, `!opposition` |

**`2014` · [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).**
The local account assigns will and energy to each nature and one personal
will to the acting subject. Both counts occur together in §8.

| Local locator | Direct signed grants |
| --- | --- |
| [§§4–5, union and distinction](../../sources/07-wills/case.json#L28-L33) | `union`, `!fusion`, `!separated`, `!divided` |
| [§8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39) | `count(subjects,one)`, `count(naturalwills,two)`, `count(operations,two)`, `count(personalwills,one)` |

Both mappings grant one subject, two natural wills and two operations.
Why not infer one personal will from the unity of the subject? On that
reading, the first passage of `681` would already settle the question,
and Cairo would merely repeat the result. The [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes other numbers only for the same thing counted. No rule carries
a count from subjects to wills. The distinctive evidence in §8 is the
direct attribution of one personal will.

## Must the unit change between witnesses?

No. Cairo alone supports both counts. A reader can also ask the same
personal question of both witnesses and see what §8 adds. What **does**
require a change of unit is the apparent reversal from rejection of
“one will” in the council to affirmation in Cairo.

[OneWill.certified](../../agda/Separation.agda#L81-L115) already gives
the four separate answers for “one will”. The [comparison of signs](../research/translation-loss.md#which-pairs-disappear)
also gives the cells for “two wills”. Which cells can a reader cite
together? A **linked** comparison uses one sense throughout, as when
asking whether the witnesses disagree on a single proposition. An
**independent** comparison lets the local wording select the unit in
each document. Within each document the unit stays fixed as the numeral
changes. Each column uses the full grants of its own document alone,
without speaker commitments. The two sense columns describe the questions.
They leave the grants intact.

| 681 sense | Cairo sense | Admitted by | One in 681 | One in Cairo | Two in 681 | Two in Cairo |
| --- | --- | --- | --- | --- | --- | --- |
| natural | natural | Both | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED |
| natural | personal | Independent only | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |
| personal | natural | Independent only | OPEN | OPPOSED | OPEN | SUPPORTED |
| personal | personal | Both | OPEN | SUPPORTED | OPEN | OPPOSED |

Only the second row gives support for both “two” in the council and
“one” in Cairo. The qualifiers in the local account already direct the
reader to those units, natural for the first and personal for the second.
Explicitly typed, the two claims can stand together even in Cairo alone.
Citing the first two answers in that row as a contradiction
would switch propositions halfway through the argument. The reverse
crossing tests the boundary. It asks the council a personal question
for which the selected clauses supply no answer, then passes over the
very attribution in §8 that would answer it.

### When can separate answers be combined?

For each document take the set of senses that give its requested
answers. Independent choices work exactly when each set has a member.
This is an instance of
[Independent.combine and project](../../agda/Observations.agda#L67-L79)
with the local condition “yields these answers”. A linked choice works
exactly when the sets intersect. A common sense belongs to every set,
and any member of the intersection supplies that sense. This argument
applies to any list of questions under a shared vocabulary, including
the [local ties](../research/observations.md#when-do-local-ties-combine)
in the observations guide. Here the supposed reversal requires
{natural} and {personal}. Their intersection is empty.

What if a reader records only whether an affirmation follows? For
“one will” the council then gives the same **no** for opposition and
silence. Both policies yield just (no, no) and (no, yes). Adding
“two wills” restores the difference even on this reduced record.
The council affirms two only on the natural reading, and Cairo’s
affirmation of one already identifies the personal reading. Together
they recover both choices, hence all four independent rows and just two
linked rows.

### Would unity of agency suffice?

The rival reading takes a single acting subject to have exactly one
personal will. It has a foothold in the council’s one subject and the
agreement of the wills. Yet agreement describes how the two wills
relate. Even the singular in Constantine’s address above designates
the Son as the Father’s will, leaving the number he possesses unstated.
Likewise the numeral in *ἐν δύο φύσεσιν* counts natures. Neither
passage supplies the missing premise.

The [offline test](../../tests/test_foundations_faculties.py) uses
[`assess`](../../casaubon/observations.py) on separate named mappings.
**Council** and **Cairo** retain all registered grants. **Unity** adds
only `count(personalwills,one)` to Council as a hypothetical commitment.
This makes the personal answer SUPPORTED in both witnesses. **Withheld**
removes only that grant from Cairo as a stress test. Its answer becomes
OPEN despite the remaining one subject. One natural will stays OPPOSED
in all four mappings. No bridge rule enters the calculus.

The decisive wording to check in the *Exposition* would explicitly
count the personal will of the single agent, beyond saying that the
human will follows the divine. For §8 the question is whether “one”
qualifies the will itself or only its bearer. The local summary expressly
favours the former. Withholding the count tests dependence on that
attribution. No local transcription of either passage lets us check
the syntax against the linked editions. The proof about compatible
choices cannot decide which wording a witness used.

## Can refinement connect the two counts?

[Relative.Refinement.injective](../../agda/Counting.agda) gives an
injection from coarse indices to fine ones **at one respect**. Each
coarse representative lies in a fine class. If two representatives
land in the same fine class, weakening makes them equivalent under
the coarse criterion, so their indices coincide. The stronger local
comparison across faculties, [FacultyMap.factor and unique](../../agda/Independence.agda),
uses a shared index of natures. A map on will images respecting those
indices exists exactly when every identification of wills also
identifies the corresponding activities. Its values are then forced.
Neither theorem supplies an index pairing natural faculties with
personal wills.

### Where does the common domain come from?

Suppose an editor proposes links between eligible bearers in two
finite frames. Each link gives a pair of classes, one at each end.
When do **exactly these pairs** form the graph of a surjection from
source classes to target classes? Two conditions suffice and are necessary.

1. **Every class on each side occurs in a link.**
2. **Links from the same source class end in the same target class.**

The common domain for refinement is now the **set of links**. Group
links first by the class of their source and separately by the class
of their target. By (1), the groups on each reckoning correspond
bijectively to the original classes on that side. By (2), each source
group lies in one target group. This is precisely refinement on the
links. Sending each source group to its containing group gives the
unique indicated function, onto because every target group contains a
link. Hence the target count cannot exceed the source count. Conversely,
a surjective graph covers both sides and a function gives (2).
The reduction to refinement is a prose argument. The Agda injection
applies once these two counts on links are presented.

Diagonal links on a single domain recover ordinary refinement.
Pairing the two faculty images of each nature recovers the
[activity question](../../agda/README.md#do-two-activities-require-two-wills).
The sections there ensure coverage. In general even a bearer with
no link may have a classmate with one. A claim about **each nature**
would require evidence for each bearer beyond this class test.

### What would the links mean in §8?

In this hypothetical [counting model](../research/theory.md#what-does-the-numeral-count),
each nature indexes one faculty slot. The acting subject indexes one
personal will by stipulation. The terms name the indices. The model
does not identify a faculty with a nature or a will with a person.

```python
from casaubon.counting import Count, CountFrame
from casaubon.terms import Term

d, h, w = map(Term, ("divine", "human", "word"))
natural = CountFrame(Term("naturalwills"), w, "natural faculty", {d, h})
personal = CountFrame(Term("personalwills"), w, "acting subject", {w})
fine = Count(natural, [{d}, {h}])
merged = Count(natural, [{d, h}])
agent = Count(personal, [{w}])
assert fine.certifies([d, h]) and agent.certifies([w])
assert fine.refines(merged) and not merged.refines(fine)
```

The merged count of one would conflict with both witnesses on the
natural axis. The personal count of one can stand beside two natural
wills. Even though `merged` and `agent` have the same number,
`fine.refines(agent)` raises `ValueError`. Changing just the respect
or just the eligible set also breaks frame equality.

Suppose both faculties are exercised by the Word and every exercise
by that agent is referred to the same personal will. The proposed
links `(d, w)` and `(h, w)` send two classes onto one. The reverse
links give one input two distinct outputs, so no function respecting
both links can recover the nature from the agent. Dropping `(h, w)`
loses coverage for `fine`, though it preserves coverage for `merged`.
The abstract function to a singleton still exists in either case.
Its existence cannot establish the missing human attribution.

The [local account of §8](../../sources/07-wills/README.md) warrants
changing respect where it qualifies the will as personal, and changing
the eligible bearers where it turns from each nature to the single
acting subject. A reader could accept both attributions independently.
To warrant the proposed links as well, a passage would have to ascribe
the exercise of **both** faculties to that subject and explain why
identity of agent suffices for identity of personal will. Merely
following the divine will in the *Exposition* describes agreement.
Two source classes can just as well map onto two distinct targets,
one apiece. To infer one personal will for `681` from the links,
the two faculties would have to lead to the same personal class
and exhaust the personal count. Its registered
personal answer remains **OPEN**. Cairo supplies one directly.

The [offline controls](../../tests/test_structure_counts.py) check the
projected pairs and both separate closures. The proposed links constrain
an editorial reading and add no signed grants or rules.

```sh
python3.12 -B -m unittest -v tests.test_structure_counts
```

## Replay the two readings

A and B are trial readers. They deliberately share all the grants of
`681` so that the evidence stays fixed while each chooses a sense
privately. B then adds `2014` without changing the question.

| Reader and evidence | Typed question | Result |
| --- | --- | --- |
| A before choosing | No typed question yet | **AMBIGUOUS** is a diagnostic. |
| A with `681` | `count(naturalwills,one)` | **OPPOSED**. Two natural wills yield the inferred denial `!count(naturalwills,one)`. |
| B with `681` | `count(personalwills,one)` | **OPEN**. Neither sign follows in this fragment. |
| B with `681` and `2014` | `count(personalwills,one)` | **SUPPORTED** directly by §8. B kept the same reading. |

In [lines 6–9](../../sources/07-wills/dialogue.txt#L6-L9) A’s “two wills”
means `count(naturalwills,two)` and gets support. One operation faces a
separate count of two. The question `opposition` concerns conflict between
wills. Its **OPPOSED** verdict comes from the direct denial `!opposition`,
while `concord` has its own positive grant.

### Reproduction

From the repository root, the first two queries check the wider
Chalcedon reading outside the dialogue. The catalog search returns no
excerpts. The remaining commands replay the [original dialogue](../../sources/07-wills/dialogue.txt#L2-L17),
compare the documents independently and check the table and rival reading.

```sh
python3.12 -B -m casaubon source 451 'count(naturalwills,two)'
python3.12 -B -m casaubon source 451 'count(personalwills,one)'
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon run 07
python3.12 -B dialogue.py --common 681 2014
python3.12 -B -m unittest -v tests.test_foundations_faculties
```

For the shorter replay, start `python3.12 -B dialogue.py` with no
documents, commitments or readings. Paste all three groups together.
The first retains original lines 2–5, 10–11 and 13–17. The last two
are hypothetical tests. Comments give expected replies.

```text
use 681
A ? one will                     # AMBIGUOUS
A read will natural
A ? one will                     # OPPOSED
B read will personal
B ? one will                     # OPEN
B uses 2014
B ? one will                     # SUPPORTED
B ? count(naturalwills,two)      # SUPPORTED
A&B ? count(personalwills,one)   # SUPPORTED
A&B ? count(naturalwills,two)    # SUPPORTED

A ? count(personalwills,one)     # OPEN
B ? two wills                    # OPPOSED

use none
B ? one will                     # SUPPORTED
B ? two wills                    # OPPOSED
B ? count(naturalwills,two)      # SUPPORTED
B ? count(naturalwills,one)      # OPPOSED
```

**Who can use Cairo?** The two `A&B` questions pool premises for one
turn each. A alone still gets **OPEN** on the explicit personal question.
The [intersection of separate closures](../dialogues/README.md#choosing-the-documents)
includes two natural wills and omits one personal will. A pooled proof can
use B’s §8 even where the documents have no common answer.

**Cairo alone.** `use none` clears shared documents. B retains `2014`
and the personal reading. B’s “two wills” asks `count(personalwills,two)`.
Now one personal will supplies a reason to deny two on that axis. Asking
explicitly about natural wills reverses the numbers. Cairo alone supplies
both positive counts, even though the combined replay displays `681` for
two natural wills. The [interpreter](../../casaubon/dialogue.py#L110-L131)
keeps one proof per sign.

## What the certificates cover

In [answer 61](../../agda/Sessions.agda#L806-L821), `proof-3` derives
a signed denial. Separately, `absent-1` maps any derivation of the
affirmation to the empty type. This is constructive negation of derivability.
[Answer 66](../../agda/Sessions.agda#L868-L885) requires two such absence
proofs for B’s **OPEN**. [Answer 67](../../agda/Sessions.agda#L887-L907)
uses the added grant. The separate [cairo proof](../../agda/Conversation.agda#L70-L79)
pairs both positive counts from `2014` alone.

Forward closure and backward certificate search use the same grants
and rules. The [Agda checks](../../agda/README.md#what-the-check-establishes) concern
emitted contexts. The additional dialogue trials run in Python. Neither
the checks nor the silence of the selected council clauses settles how
the council would have answered a question in Cairo’s personal register.
