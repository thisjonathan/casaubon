# Constantinople III and Cairo · Whose “one will”?

In the local account of the *Exposition of faith* at Constantinople III
the human will follows the divine. If the two agree and Christ is one,
what difficulty could there be in speaking of “one will”? The will
that follows and the will it follows are precisely the two natural
wills the council distinguishes.
To ask instead how many personal wills belong to the one who acts is
to change the question. The selected clauses leave that question open.

The Cairo agreement supplies an answer in §8. It attributes one personal
will to the acting subject while retaining a will for each nature.
What Cairo adds comes into view when we keep the personal question
fixed and admit the second witness. Otherwise it can look as though Cairo
affirms precisely what the council excludes.

## From a phrase to a count

The difficulty begins well before we reach a dispute over wills.
Chalcedon gives us a numeral and tells us what it qualifies. The
catalog entry [chalcedon-natures](../../sources/catalog.json#L156-L174),
key `451`, transcribes Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Its local gloss reads

> Recognized in two natures without confusion, change, division or separation.

In *ἐν δύο φύσεσιν* the numeral counts natures. The editor accordingly
records `count(natures,two)` and takes the four adverbs as constraints
on the union. None of these five premises, or grants, counts wills
or distinguishes the later senses of “will” at issue here. Even the
wider fragment `451` in the [Chalcedon study](05-chalcedon.md), which
adds one subject and union among other grants, leaves both
`count(naturalwills,two)` and `count(personalwills,one)` **OPEN**.
For each claim the fragment yields neither an affirmation nor a denial.

What would it take to carry the numeral over to wills? The
[proof note on natural faculties](../../agda/README.md#what-forces-two-natural-wills)
offers a hypothetical argument. If each nature has a will and we can
tell from the will which nature it belongs to, the two natures must
have distinct wills. Even that argument reaches only natural faculties.
A different difficulty arises when a passage names a person and a will
in the same breath.

## Whose will at Nicomedia?

The word “will” might name the Son himself. In chapter 1, section 1 of the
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
*De decretis Nicaenae synodi (Chapters 41 and 42)*, but the salutations
identify Constantine as the speaker. Transmission of his words gives us no
separate endorsement by Athanasius. The Latin helps us read the Greek
without supplying an independent vote for a count.

It is tempting to hear a personal count in the singular “will” precisely
because it designates one person. But between “the Son is called the Father’s will”
and “the Son has one will” the Son changes places. Only in the latter
sentence does he bear the will we propose to count. Neither the Greek
nor the Latin enumerates the wills of the acting Christ or distributes
faculties between his natures. Neither reader key supplies a case grant.

The difference shows up if a hypothetical reader, B, first reports
the proposed personal count (`~`) and then accepts it (`+`). With only
the council fragment `681` shared, the report leaves the question
**OPEN**. When the answer becomes **SUPPORTED**, its sole warrant is
B’s own commitment. One natural will remains **OPPOSED** throughout.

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

In 1.1 Constantine calls the Son the Father’s will. In 1.2 the will
itself becomes the grammatical subject of two verbs of action. Here
the singular invites a different inference, from one agent to one
operation.

| Passage | How the Son comes forth | Subject | Coordinated verbs |
| --- | --- | --- | --- |
| [`decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L141-L148) | “ἀμερίστῳ προελεύσει” | “ἡ γὰρ βούλησις” | “πράττει τε καὶ διοικεῖ” |
| [`decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L125-L132) | “individua proeessione” | “Voluntas enim” | “et agit et administrat” |

My tentative local glosses for the corresponding phrases are “by an
undivided coming forth”, “for the will” and “both acts and governs”.
The Latin translation retains the Greek pairing. In both, the intervening
words describe things requiring different care according to the character
of each (also a tentative gloss).

On one attractive reading, governing tells us how the will acts.
Diverse as the objects of its care may be, a single subject carries
on one sustained activity. The language of indivisibility just before
the verbs seems to confirm this impression. Yet “undivided” qualifies
the coming forth. Even if the verbs describe a single undertaking,
we still need a reason to believe that it draws on exactly one natural
principle of action. Counting the verbs would no more settle the matter
than counting their subject.

The [case mapping](../../sources/07-wills/case.json#L8-L21) makes the
difficulty concrete by granting one subject and two natural operations.
In a fresh hypothetical trial with shared `681`, no readings and no
commitments, B alone accepts `count(operations,one)` on turn 5.
The explicit questions distinguish the count of operations from both
counts of wills. Neither reader key enters the grants.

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

B’s affirmation changes the answer for one operation from **OPPOSED**
to **BOTH** because the council’s grant of two still yields a denial
by `operationsTwoExcludesOne`. The conflict extends to two operations
as well, since one excludes two in return. Neither count of wills changes.
One personal will stays **OPEN** in this fragment, while the separate grant of two
natural wills still makes one natural will **OPPOSED** by
`naturalwillsTwoExcludesOne`. [Agda answer 63](../../agda/Sessions.agda#L835-L846)
checks the original opposition to one operation under `681`. The added
commitment and its consequences belong to the Python trial.

## Whose command does creation receive?

In 1.2 the will acts and governs, yet Constantine has just described
the Son as remaining in the Father. The place where we might hope to
learn how the will likewise remains fixed presents a difficulty.
In [`decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L146-L148)
the line breaks after *τῷ*.

```grc
ἡ γὰρ βούλησις ὁμοῦ καὶ τῷ
>αὐτῆς ἐμπέπηγε
```

The [Latin translation, `decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L130-L132)
reads “in habitaculo suo simul fixa est”. My tentative local gloss is
“at the same time it is fixed in its own dwelling”. What belongs to
the will here is the dwelling. The Latin thus offers an image for how
the Son can come forth and remain in the Father, but gives us no warrant
to insert a noun after *τῷ* in the Greek or to make the Son the possessor
of a faculty.

In 1.3 Constantine asks whether anything stands between Father and Son.
His answer is “nothing” in my tentative gloss. The sentence that follows
turns from the one who acts to the recipient of the command. In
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

The translation becomes especially useful when Constantine goes on
to deny separation. The corresponding lines in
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

In 1.1 the genitive named the Father as possessor of the will.
By 1.2 the subject “the will” stands without a named possessor,
and in 1.3 “the Father’s” qualifies substance while “the will’s”
qualifies command. To identify the commanding will with the Son of
1.1 takes a contextual inference. Both the question about Father and
Son and the denial of separation favour that continuity.

There is also room for an analogy. A will can govern what lies outside
it while remaining with its bearer, illustrating how the Son acts in
creation while remaining in the Father. On either reading Constantine
need ascribe no distinct faculty to the Son, much less count the natural
wills of the incarnate Christ. Even if the command identifies a single
speaker, the personal question concerns how many wills that speaker
has. Neither count enters the grants.

A reader who took the single commanding will to exhaust Christ’s
natural wills would therefore be supplying a premise. This hypothetical
trial isolates its effect with only `681` shared and no initial readings
or commitments.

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

As long as B merely reports one natural will, it remains **OPPOSED**.
Accepting it yields **BOTH**, since B’s affirmation stands alongside
the signed denial that still follows from the council’s grant of two
by `naturalwillsTwoExcludesOne`. One personal will remains **OPEN**
in this fragment before and after the commitment.

The contrast with 1.1 depends entirely on what B accepts. Without the
`B +` line in each will trial, the final questions in both sessions
leave one personal will **OPEN** and one natural will **OPPOSED**.
In 1.1 B supplied an answer where the council fragment gave none.
Here B introduces a conflict on the natural count alone. To find a
warrant for either count independent of B, we have to return to the
passages that supply the case grants.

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

At Nicomedia we could follow the genitives in the Greek. For the two
documents in case 07 the catalog contains no transcription or gloss
of either passage. We can compare the [local summaries](../../sources/07-wills/README.md#L5-L14)
with their [editorial mapping](../../sources/07-wills/case.json)
and follow the consequences of that reading. “One will” and “two wills”
are English [dialogue phrases](../../casaubon/dialogue.py#L39-L57).
The external links identify editions that were not consulted.

**`681` · [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm).**
In the local account of the *Exposition of faith*, just after the summary
of the five synods, the human will follows the divine. The force of
*follows* lies in the distinction between the will that follows and
the one it follows. Agreement can therefore be affirmed and opposition
denied without giving up the explicit count of two. Reading agreement
as identity of natural will would contradict that count.

| Local locator | Relevant direct signed grants |
| --- | --- |
| [Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15) | `count(subjects,one)`, `count(natures,two)`, `union` |
| [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21) | `count(naturalwills,two)`, `count(operations,two)`, `concord`, `!opposition` |

**`2014` · [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).**
Here the local account assigns will and energy to each nature. When
§8 goes on to count one personal will, the bearer is the acting subject.
Both attributions belong to the same passage.

| Local locator | Direct signed grants |
| --- | --- |
| [§§4–5, union and distinction](../../sources/07-wills/case.json#L28-L33) | `union`, `!fusion`, `!separated`, `!divided` |
| [§8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39) | `count(subjects,one)`, `count(naturalwills,two)`, `count(operations,two)`, `count(personalwills,one)` |

The striking parallel is between the two passages on action. Each
grants two natural wills and two operations, and both documents grant
one subject. If one subject sufficed to establish one personal will,
the first passage of `681` would already settle the question and Cairo
would merely repeat the result. But the [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes other numbers only for the same thing counted. No rule carries
a count from subjects to wills. The distinctive evidence in §8 is thus
the direct attribution of one personal will. How far does the apparent
disagreement survive once we ask both witnesses the same question?

## Must the unit change between witnesses?

We can keep the unit fixed throughout. On the natural reading both
witnesses reject “one will”. On the personal reading the council
fragment leaves the matter open and Cairo affirms it. Only by changing
the unit between witnesses can we obtain a rejection followed by an
affirmation.

[OneWill.certified](../../agda/Separation.agda#L81-L115) gives the four
separate answers for “one will”. The [comparison of signs](../research/translation-loss.md#which-pairs-disappear)
also gives the cells for “two wills”. What matters for disagreement is
which answers we may cite together. A **linked** comparison keeps one
sense throughout so that each witness answers the same proposition.
An **independent** comparison allows the local wording to select a
different unit in each document. Within a document the unit stays
fixed as the numeral changes. Each witness contributes all its own
grants and no others, with no speaker commitments. The first two
columns vary only the questions put to that evidence.

| 681 sense | Cairo sense | Admitted by | One in 681 | One in Cairo | Two in 681 | Two in Cairo |
| --- | --- | --- | --- | --- | --- | --- |
| natural | natural | Both | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED |
| natural | personal | Independent only | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |
| personal | natural | Independent only | OPEN | OPPOSED | OPEN | SUPPORTED |
| personal | personal | Both | OPEN | SUPPORTED | OPEN | OPPOSED |

The second and fourth rows agree about Cairo. They differ over what
we have asked the council. Only the second gives support for both
“two” in the council and “one” in Cairo, just as the qualifiers in
the local accounts suggest. Those two claims can stand together even
in Cairo alone. To cite the rejection and affirmation of one in that
row as a contradiction would be to pass from a faculty of nature to
the will of the acting subject halfway through the argument.

The fourth row keeps the personal question in view and so shows what
§8 adds. The reverse crossing in the third row also begins with the
council’s silence on that question, but then asks Cairo about natural
faculties, passing over the very attribution that answers it.

### When can separate answers be combined?

For the supposed reversal, the set of senses yielding rejection in
the council is {natural}. The set yielding affirmation in Cairo is
{personal}. Each has a member, so a reader choosing independently
can obtain both answers. Their intersection is empty, so no reader
using one sense throughout can do so.

The same argument works for any list of questions under a shared
vocabulary. Each document admits the senses that give its requested
answers. Independent choices work exactly when each set has a member,
an instance of [Independent.combine and project](../../agda/Observations.agda#L67-L79)
with the local condition “yields these answers”. A linked choice works
exactly when the sets intersect, since a member of the intersection
supplies a sense for every document and any common sense belongs to
every set. This applies equally to the [local ties](../research/observations.md#when-do-local-ties-combine)
in the observations guide.

Whether we can *see* the difference depends on what we record. If we
record only whether an affirmation follows for “one will”, the council
gives the same **no** for opposition and silence. Both policies then
yield just (no, no) and (no, yes). Adding “two wills” restores the
distinction even on this reduced record. The council affirms two only
on the natural reading, while Cairo’s affirmation of one already
identifies the personal reading. Together these observations recover
both choices, hence all four independent rows and just two linked rows.

### Would unity of agency suffice?

The fourth row is vulnerable to a more substantial objection. A reader
might take the council’s one acting subject and the agreement of the
wills as sufficient reason to count exactly one personal will. Yet
agreement tells us how the two wills relate. Where would we find the
premise that fixes the personal count? Constantine’s singular designates
the Son as the Father’s will without saying how many he possesses,
and the numeral in *ἐν δύο φύσεσιν* counts natures. Neither passage
supplies it.

The [offline test](../../tests/test_foundations_faculties.py) isolates
the disputed premise by using [`assess`](../../casaubon/observations.py)
on four separate mappings. **Council** and **Cairo** retain all
registered grants. Adding only `count(personalwills,one)` to Council
as a hypothetical commitment gives **Unity**, where the personal
answer is SUPPORTED just as it is in Cairo. The converse test is more
telling. **Withheld** removes only that grant from Cairo. Although the
single subject remains, the personal answer becomes OPEN. One natural
will stays OPPOSED in all four mappings. No bridge rule enters the
calculus.

For the *Exposition* the decisive evidence would be wording that
explicitly counts the personal will of the single agent beyond saying
that the human will follows the divine. For §8 the question is whether
“one” qualifies the will itself or only its bearer. The local summary
expressly favours the former. Withholding the count shows how much
depends on that attribution, but no local transcription lets us check
the syntax of either passage against the linked editions. The proof
about compatible choices cannot decide which wording a witness used.

## Can refinement connect the two counts?

If the two natural wills are exercised by one agent, it may seem that
we have simply counted the same things twice, first making a distinction
and then disregarding it. That is the sort of comparison for which
[Relative.Refinement.injective](../../agda/Counting.agda) gives an
injection from coarse indices to fine ones **at one respect**. Each
coarse representative lies in a fine class. If two representatives
land in the same fine class, weakening makes them equivalent under
the coarse criterion, so their indices coincide.

Even the stronger local comparison across faculties,
[FacultyMap.factor and unique](../../agda/Independence.agda), starts
with a shared index of natures. A map on will images respecting those
indices exists exactly when every identification of wills also
identifies the corresponding activities. Its values are then forced.
Neither theorem supplies an index pairing natural faculties with
personal wills. We would have to say which bearers on one side go
with which on the other.

### Where does the common domain come from?

Suppose an editor proposes links between eligible bearers in two
finite frames. Each link picks out a pair of classes, one at each end.
For **exactly these pairs** to form the graph of a surjection from
source classes to target classes, two conditions are necessary and sufficient.

1. **Every class on each side occurs in a link.**
2. **Links from the same source class end in the same target class.**

The common domain for refinement is now the **set of links**. We can
group the very same links in two ways, by the class of their source
or by the class of their target. Since (1) leaves no class unrepresented,
the groups on each reckoning correspond bijectively to the original
classes on that side. By (2) each source group lies in a single target
group. This containment is precisely refinement on the links.

Sending each source group to its containing group gives the unique
function indicated by the pairs. It is onto because every target group
contains a link, so the target count cannot exceed the source count.
Conversely, the graph of a surjection covers both sides and, being
the graph of a function, satisfies (2). The reduction to refinement
is a prose argument. The Agda injection applies once the two counts
on links are presented.

Diagonal links on a single domain recover ordinary refinement. Pairing
the two faculty images of each nature recovers the
[activity question](../../agda/README.md#do-two-activities-require-two-wills),
where the sections ensure coverage. The distinction between a class
and a bearer matters here. A bearer with no link may have a classmate
with one, so a claim about **each nature** needs evidence for each
bearer beyond this class test.

### What would the links mean in §8?

In this hypothetical [counting model](../research/theory.md#what-does-the-numeral-count),
the divine and human natures each index one faculty slot. We can keep
the slots distinct (`fine`) or group them together (`merged`). For
`agent` we start afresh with the acting subject, who indexes one
personal will by stipulation. The terms name the indices without
identifying a faculty with a nature or a will with a person.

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

Both `merged` and `agent` give us one. Only `merged` gives us one
natural will and so conflicts with both witnesses. The personal count
in `agent` can stand beside the two natural wills in `fine`, but
`fine.refines(agent)` raises `ValueError`. Even changing just the
respect or just the eligible set breaks frame equality.

Suppose the Word exercises both faculties and every exercise by that
agent is referred to the same personal will. The links `(d, w)` and
`(h, w)` then send two classes onto one. The reverse links give one
input two distinct outputs, so no function respecting both can recover
the nature from the agent. More revealing still is the loss of
`(h, w)`. The remaining link covers the one class in `merged` but
leaves the human class in `fine` unrepresented. An abstract function
to a singleton still exists in either case. Its existence cannot
establish the missing human attribution.

The [local account of §8](../../sources/07-wills/README.md) warrants
a change of respect by qualifying the will as personal and a change
of eligible bearers by turning from each nature to the single acting
subject. A reader could accept both attributions independently. To
warrant the links as well, a passage would have to ascribe the exercise
of **both** faculties to that subject and explain why identity of
agent suffices for identity of personal will.

This is where the proposed inference from the *Exposition* falls short.
The human will’s following the divine describes agreement. Two source
classes could still map onto two distinct targets, one apiece. To infer
one personal will for `681` from the links, both faculties would have
to lead to the same personal class and exhaust the personal count.
The registered answer remains **OPEN**. Cairo supplies one directly.

The [offline controls](../../tests/test_structure_counts.py) check the
projected pairs and both separate closures. The proposed links constrain
an editorial reading and add no signed grants or rules.

```sh
python3.12 -B -m unittest -v tests.test_structure_counts
```

## Replay the two readings

The dialogue separates the two changes that a comparison of the
council with Cairo can so easily run together. A and B deliberately
share all the grants of `681` while each privately chooses a sense of
will. Finding the personal question still open, B admits `2014` and
asks that same question again.

| Reader and evidence | Typed question | Result |
| --- | --- | --- |
| A before choosing | No typed question yet | **AMBIGUOUS** is a diagnostic. |
| A with `681` | `count(naturalwills,one)` | **OPPOSED**. Two natural wills yield the inferred denial `!count(naturalwills,one)`. |
| B with `681` | `count(personalwills,one)` | **OPEN**. Neither sign follows in this fragment. |
| B with `681` and `2014` | `count(personalwills,one)` | **SUPPORTED** directly by §8. B kept the same reading. |

The denial A obtained still holds when B speaks. It bears on natural
faculties and so leaves B’s personal question untouched. Admitting Cairo
then gives B a reason to affirm without changing what B means.

The intervening exchanges in
[lines 6–9](../../sources/07-wills/dialogue.txt#L6-L9) help distinguish
the grounds for a denial. A’s “two wills” means `count(naturalwills,two)`
and gets support, while one operation faces a separate count of two.
By contrast, `opposition` asks whether the wills conflict. Its
**OPPOSED** verdict comes directly from `!opposition`, and `concord`
has its own positive grant.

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

**Who can use Cairo?** For each `A&B` question the readers pool their
premises for one turn. B’s §8 is available for the joint proof, yet
A alone still gets **OPEN** on the explicit personal question. The
[intersection of separate closures](../dialogues/README.md#choosing-the-documents)
keeps only the signed conclusions that follow from each document on
its own. It includes two natural wills and omits one personal will.

**Cairo alone.** The combined replay displays `681` for two natural
wills because the [interpreter](../../casaubon/dialogue.py#L110-L131)
keeps one proof per sign. Removing the shared documents with `use none`
reveals the other warrant. B retains `2014` and the personal reading,
so B’s “two wills” asks `count(personalwills,two)`. Cairo’s one personal
will supplies a reason to deny two. The explicit natural questions
reverse the numbers, confirming that Cairo alone supplies both positive
counts.

## What the certificates cover

The proofs show why A receives a denial while B initially finds
neither sign of the personal claim. In [answer 61](../../agda/Sessions.agda#L806-L821),
`proof-3` derives the signed denial of one natural will. A separate
term, `absent-1`, maps any derivation of the affirmation to the empty
type. This is constructive negation of derivability. For B’s **OPEN**
in [answer 66](../../agda/Sessions.agda#L868-L885) we need two such
absence proofs, one for each sign of the personal claim.

[Answer 67](../../agda/Sessions.agda#L887-L907) uses the added grant.
The separate [cairo proof](../../agda/Conversation.agda#L70-L79) pairs
both positive counts from `2014` alone. Forward closure and backward
certificate search use the same grants and rules, and the
[Agda checks](../../agda/README.md#what-the-check-establishes) concern
the emitted contexts. The additional dialogue trials run in Python.

We can thus say quite precisely what admitting Cairo changes. It gives
us a reason to affirm one personal will while leaving intact the reason
to deny one natural will. Neither the proofs nor the silence of the
selected clauses tells us how the council would have answered had the
question been put in Cairo’s personal register.
