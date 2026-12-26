# Constantinople III and Cairo · Whose “one will”?

If Christ is one and his human will follows the divine, why hesitate
to speak of “one will”? In the local account of the *Exposition of faith*
at Constantinople III, the relation that expresses agreement also
distinguishes the two natural wills. One follows the other. The
selected clauses leave open how many personal wills belong to the
one who acts.

On the local reading of §8, the Cairo agreement attributes one personal
will to the acting subject while retaining a will for each nature.
Cairo can seem to affirm what the council excludes if we let the bearer
of the will change in the course of the comparison. To see what the
second witness contributes, we need to put the personal question to
the council first and then ask it again with Cairo in view.

## From a phrase to a count

How much can a numeral tell us when there is no doubt about the noun
it qualifies? The catalog entry [chalcedon-natures](../../sources/catalog.json#L156-L174),
key `451`, transcribes Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Its local gloss reads

> Recognized in two natures without confusion, change, division or separation.

In *ἐν δύο φύσεσιν* the numeral counts natures. The editor accordingly
records `count(natures,two)` and takes each of the four adverbs as a
constraint on the union. These five premises, or grants, give us no
count of wills and no distinction between the later senses of “will”
at issue here. Even the wider fragment `451` in the
[Chalcedon study](05-chalcedon.md), which adds one subject and union
among other grants, leaves both `count(naturalwills,two)` and
`count(personalwills,one)` **OPEN**. In this fragment neither claim
can be affirmed or denied on the available premises.

What would it take to carry the numeral over to wills? The
[proof note on natural faculties](../../agda/README.md#what-forces-two-natural-wills)
offers a hypothetical argument. Suppose each nature has a will and
we can tell from the will which nature it belongs to. The two natures
must then have distinct wills. Even this argument reaches only natural
faculties. A passage that names a person and a will in the same
breath presents a different difficulty.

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
identify Constantine as the speaker. We have no grounds here for
attributing a separate endorsement to Athanasius. The Latin helps
us read the Greek without supplying an independent vote for a count.

The singular “will” is tempting evidence for a personal count precisely
because it designates one person. Yet the Son changes places between
“the Son is called the Father’s will” and “the Son has one will”.
Only in the latter sentence does he bear the will we propose to count.
Neither the Greek nor the Latin enumerates the wills of the acting
Christ or distributes faculties between his natures. Neither reader
key supplies a case grant.

Who supplies the missing premise? In a hypothetical trial a reader,
B, first reports the proposed personal count (`~`) and then accepts
it (`+`). With only the council fragment `681` shared, the report
leaves the question **OPEN**. B’s own commitment is the sole reason
the personal count becomes **SUPPORTED**, while one natural will
remains **OPPOSED** throughout.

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

In 1.1 Constantine calls the Son the Father’s will. By 1.2 the will
itself is the grammatical subject of two verbs of action. If both
verbs have a single subject, might we infer a single operation?

| Passage | How the Son comes forth | Subject | Coordinated verbs |
| --- | --- | --- | --- |
| [`decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L141-L148) | “ἀμερίστῳ προελεύσει” | “ἡ γὰρ βούλησις” | “πράττει τε καὶ διοικεῖ” |
| [`decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L125-L132) | “individua proeessione” | “Voluntas enim” | “et agit et administrat” |

My tentative local glosses for the corresponding phrases are “by an
undivided coming forth”, “for the will” and “both acts and governs”.
The Latin translation preserves the pairing of the Greek verbs. In
both texts the intervening words describe things requiring different
care according to the character of each (also a tentative gloss).

On one attractive reading, governing tells us how the will acts.
Diverse as the objects of its care may be, a single subject carries
on one sustained activity. The preceding reference to indivisibility
seems to favour this reading, but “undivided” qualifies the coming
forth. Even if the verbs describe a single undertaking,
we still need a reason to believe that it draws on exactly one natural
principle of action. Counting the verbs would no more settle the matter
than counting their subject.

The [case mapping](../../sources/07-wills/case.json#L8-L21) grants one
subject and two natural operations. A fresh hypothetical trial begins
with only `681` shared and no readings or commitments. On turn 5 B
alone accepts `count(operations,one)`. By asking the same questions
before and after that turn we can follow the effect on operations
and on each count of wills separately. Neither reader key enters
the grants.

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
to **BOTH**. The council’s grant of two still yields a denial by
`operationsTwoExcludesOne`, and since one excludes two in return,
the conflict extends to two operations as well.

Neither count of wills changes. One personal will stays **OPEN** in
this fragment, while one natural will remains **OPPOSED** on the
strength of a separate grant of two and the rule
`naturalwillsTwoExcludesOne`. [Agda answer 63](../../agda/Sessions.agda#L835-L846)
checks the original opposition to one operation under `681`. The added
commitment and its consequences belong to the Python trial.

## Whose command does creation receive?

In 1.2 the will acts and governs, yet Constantine has just described
the Son as remaining in the Father even as he comes forth. Where
does the will likewise remain fixed? Just where we might expect an
answer in
[`decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L146-L148)
the line breaks after *τῷ*.

```grc
ἡ γὰρ βούλησις ὁμοῦ καὶ τῷ
>αὐτῆς ἐμπέπηγε
```

The [Latin translation, `decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L130-L132)
reads “in habitaculo suo simul fixa est”. My tentative local gloss is
“at the same time it is fixed in its own dwelling”. Here it is the dwelling
that belongs to the will. The Latin offers an image for how the Son
can come forth and remain in the Father. It gives us no warrant either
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
Creation receives the will’s command, as we can see also in the
[Latin translation, `decrees-lat` 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L134-L139).
In “rerum plenitudo sensu accepit voluntatis praeceptum” the fullness
of things is the recipient, while *voluntatis* tells us whose command
it receives.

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
from the Father’s substance”. The Latin names the object *voluntatem*
where the Greek paragraph has no second noun for will.

In 1.1 the genitive named the Father as possessor of the will.
By 1.2 the subject “the will” stands without a named possessor,
and in 1.3 “the Father’s” qualifies substance while “the will’s”
qualifies command. Identifying the commanding will with the Son of 1.1
thus requires a contextual inference. Both the question about
Father and Son and the denial of separation favour that continuity.

There is also room for an analogy. A will can govern what lies outside
it while remaining with its bearer, illustrating how the Son acts in
creation while remaining in the Father. Even if we can identify a single
speaker from the command, we have yet to learn how many wills that
speaker has. On either reading Constantine need ascribe no distinct
faculty to the Son, much less count the natural wills of the incarnate
Christ. Neither count enters the grants.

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

Reporting one natural will leaves it **OPPOSED**. When B accepts it
on turn 5, the dialogue prints two conflicts. One natural will becomes
**BOTH** because B now affirms what the council’s count of two excludes
by `naturalwillsTwoExcludesOne`. Why does the count of two change as well?
As in the trial of operations, each exact count excludes the other.
Thus `count(naturalwills,two)` is also **BOTH**. B retains the council’s
direct grant of two from `681`, while `naturalwillsOneExcludesTwo` derives
its denial from B’s commitment to one.

Both conflicts concern natural faculties. One personal will remains
**OPEN** in this fragment before and after the commitment.

What distinguishes this trial from the one at 1.1 is the premise
B accepts. Without the `B +` line in each trial, the final questions
in both sessions leave one personal will **OPEN** and one natural
will **OPPOSED**. At 1.1 B supplied an answer where the council
fragment gave none. Here B contradicts an answer the fragment already
gives, and only on the natural count. For evidence independent of B
we have to return to the passages that supply the case grants.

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
documents in case 07 the catalog contains neither a transcription nor
a gloss of the relevant passages. Here our evidence consists of the
[local summaries](../../sources/07-wills/README.md#L5-L14)
and their [editorial mapping](../../sources/07-wills/case.json).
“One will” and “two wills” are English
[dialogue phrases](../../casaubon/dialogue.py#L39-L57).
I have not consulted the editions identified by the external links.

**`681` · [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm).**
In the local account of the *Exposition of faith*, just after the summary
of the five synods, the human will follows the divine. To read agreement
as identity of natural will would contradict the explicit count of two.
Because *follows* distinguishes the human will from the divine,
the council can affirm agreement and deny opposition without
surrendering that count.

| Local locator | Relevant direct signed grants |
| --- | --- |
| [Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15) | `count(subjects,one)`, `count(natures,two)`, `union` |
| [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21) | `count(naturalwills,two)`, `count(operations,two)`, `concord`, `!opposition` |

**`2014` · [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).**
The local summary attributes both counts to §8. Each nature has its
own will and energy, whereas the bearer of the one personal will is
the acting subject.

| Local locator | Direct signed grants |
| --- | --- |
| [§§4–5, union and distinction](../../sources/07-wills/case.json#L28-L33) | `union`, `!fusion`, `!separated`, `!divided` |
| [§8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39) | `count(subjects,one)`, `count(naturalwills,two)`, `count(operations,two)`, `count(personalwills,one)` |

The parallel between the passages on action is close. Each grants
two natural wills and two operations, and both documents grant one
subject. If the number of subjects fixed the number of personal wills,
the first passage of `681` would already settle the question. Cairo
would merely repeat the result. But the
[exact count rule](../../casaubon/corpus.py#L94-L101) excludes other
numbers only for the same thing counted. No rule carries a count from
subjects to wills. What distinguishes §8 is the direct attribution of
one personal will.

## Must the unit change between witnesses?

Both witnesses reject “one will” on the natural reading. On the
personal reading the council fragment leaves the matter open and
Cairo affirms it. Only a change of unit between witnesses can give
us a rejection followed by an affirmation.

[OneWill.certified](../../agda/Separation.agda#L81-L115) gives the four
separate answers for “one will”, and the
[comparison of signs](../research/translation-loss.md#which-pairs-disappear)
also gives the answers for “two wills”. Which answers may we cite
together? A **linked** comparison keeps the sense fixed across witnesses.
An **independent** comparison lets the wording of each document guide
the choice of sense there. In either comparison the unit stays fixed
within a document as the numeral changes. Each witness contributes all
its own grants and no others, with no speaker commitments. Only the
questions put to that evidence vary in the first two columns.

| 681 sense | Cairo sense | Admitted by | One in 681 | One in Cairo | Two in 681 | Two in Cairo |
| --- | --- | --- | --- | --- | --- | --- |
| natural | natural | Both | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED |
| natural | personal | Independent only | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |
| personal | natural | Independent only | OPEN | OPPOSED | OPEN | SUPPORTED |
| personal | personal | Both | OPEN | SUPPORTED | OPEN | OPPOSED |

The second and fourth rows give exactly the same answers for Cairo.
What changes is the question put to the council. Only the second row
gives us support for both “two” in the council and “one” in Cairo,
just as the qualifiers in the local accounts suggest. Yet Cairo alone
supports both claims. The apparent contradiction in that row arises
when we set the council’s rejection of one natural will beside Cairo’s
affirmation of one personal will and overlook the change of bearer.

In the fourth row we ask about the acting subject throughout. Now
we can see what §8 adds, for the council fragment neither affirms
nor denies the very claim that Cairo affirms. The third row begins
with the same silence but passes over Cairo’s answer by turning back
to natural faculties.

### When can separate answers be combined?

For the supposed reversal we need a sense in which the council
rejects the claim and a sense in which Cairo affirms it. The first
set of candidates is {natural}, the second {personal}. Each has a
member, so an independent choice can give us both answers. The sets
have no member in common.

The same argument works for any list of questions under a shared
vocabulary. For each document we collect the senses that yield the
requested answers. Independent choices work exactly when each set
has a member, an instance of
[Independent.combine and project](../../agda/Observations.agda#L67-L79)
with the local condition “yields these answers”. A linked choice
works exactly when the sets intersect. Any sense in the intersection
works for every document, and any sense that works for every document
belongs to the intersection. The argument applies equally to the
[local ties](../research/observations.md#when-do-local-ties-combine)
in the observations guide.

We can lose sight of this difference even with all the evidence
before us. If we record only whether an affirmation follows for
“one will”, the council gives the same **no** for opposition and
silence. Both policies then yield just (no, no) and (no, yes).
Adding “two wills” restores the distinction even if we still record
only affirmations. The council affirms two only on the natural reading,
while Cairo’s affirmation of one already identifies the personal
reading. Together the observations recover both choices, hence all
four independent rows and just two linked rows.

### Would unity of agency suffice?

A reader might object that the council has already answered the
personal question in the fourth row. If one subject acts and the two
wills agree, why hesitate to count one personal will? Yet agreement
tells us how the two wills relate. We still need a premise that
fixes the personal count, and neither of the earlier passages
supplies it. Constantine’s singular designates
the Son as the Father’s will without saying how many he possesses,
while the numeral in *ἐν δύο φύσεσιν* counts natures.

The [offline test](../../tests/test_foundations_faculties.py) uses
[`assess`](../../casaubon/observations.py) to compare four separate
mappings. **Council** and **Cairo** retain all their registered grants.
In **Unity** a reader adds just `count(personalwills,one)` to Council
as a hypothetical commitment. The personal answer is then SUPPORTED,
as it is in Cairo. The converse test is more telling. **Withheld**
removes only that grant from Cairo, leaving the single subject in place.
The personal answer becomes OPEN. One natural will stays OPPOSED in
all four mappings, and no bridge rule enters the calculus.

What would settle the point in the *Exposition* is wording that
counts the personal will of the single agent explicitly, beyond saying
that the human will follows the divine. For §8 the question is whether
“one” qualifies the will itself or only its bearer. The local summary
expressly favours the former. Withholding the count shows how much
depends on that reading, but we have no local transcription against
which to check the syntax of either passage. A proof about compatible
choices cannot decide which wording a witness used.

## Can refinement connect the two counts?

Perhaps in counting two natural wills exercised by one agent we
have already counted everything we need. Could we arrive at one
personal will simply by disregarding a distinction we made in the
first count? For two ways of counting the same things
**at one respect**, [Relative.Refinement.injective](../../agda/Counting.agda)
gives an injection from coarse indices to fine ones whenever the
finer criterion implies the coarser. Each coarse representative lies
in a fine class. If two representatives land in the same fine class,
they are equivalent by the coarse criterion too, so their indices
coincide.

Even the stronger local comparison across faculties,
[FacultyMap.factor and unique](../../agda/Independence.agda), starts
with a shared index of natures. A map from will images to
activity images that respects those indices exists exactly when
every identification of wills also identifies the corresponding
activities. Its values are then forced.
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

The common domain for refinement is now the **set of links**. We
can group the same links by the class of their source or by the
class of their target. Since (1) leaves no class unrepresented, the
groups on either reckoning correspond bijectively to the original
classes on that side. By (2) each source group lies in a single
target group. This containment is precisely refinement on the links.

Sending each source group to the target group containing it gives
the unique function indicated by the pairs. Every target group
contains a link, so the function is onto and the target count cannot
exceed the source count. Conversely, the graph of a surjection covers
both sides and, being the graph of a function, satisfies (2). The
reduction to refinement is a prose argument. The Agda injection
applies once we have presented the two counts on links.

Diagonal links on a single domain recover ordinary refinement. Pairing
the two faculty images of each nature recovers the
[activity question](../../agda/README.md#do-two-activities-require-two-wills),
where the sections ensure coverage. Coverage of a class can,
however, conceal the absence of a link for one of its members. A claim
about **each nature** needs evidence for each bearer beyond this
class test.

### What would the links mean in §8?

In this hypothetical [counting model](../research/theory.md#what-does-the-numeral-count),
the divine and human natures each index one faculty slot. We can keep
the slots distinct (`fine`) or group them together (`merged`). For
`agent` we begin instead with the acting subject, who indexes one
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

Both `merged` and `agent` give us one. In `merged` we have counted
the two faculty slots as one natural will, in conflict with both
witnesses. In `agent` we have changed the bearer, so the personal
count can stand beside the two natural wills in `fine`. But the
two counts now belong to different frames, which is why
`fine.refines(agent)` raises `ValueError`. Even changing just the
respect or just the eligible set breaks frame equality.

Suppose the Word exercises both faculties and every exercise by that
agent is referred to the same personal will. The links `(d, w)` and
`(h, w)` then send two classes onto one. The reverse links give one
input two distinct outputs, so no function respecting both can recover
the nature from the agent. Removing `(h, w)` exposes a subtler loss.
The remaining link covers the one class in `merged` but leaves the
human class in `fine` unrepresented. In either case an abstract
function to a singleton still exists. Its existence cannot establish
the missing human attribution.

The [local account of §8](../../sources/07-wills/README.md) warrants
a change of respect when it qualifies the will as personal and a
change of eligible bearers when it turns from each nature to the
single acting subject. A reader could accept both attributions
independently. To warrant the links as well, a passage would have
to ascribe the exercise of **both** faculties to that subject and
explain why identity of agent suffices for identity of personal will.

That last step matters for the *Exposition*. The human will’s
following the divine describes agreement, and two source classes
could still map onto two distinct targets, one apiece. To infer
one personal will for `681` from the links, we would need to show
that both faculties lead to the same personal class and that this
class exhausts the personal count. For the council the registered
answer remains **OPEN**, whereas Cairo supplies a count of one directly.

The [offline controls](../../tests/test_structure_counts.py) check the
projected pairs and both separate closures. The proposed links constrain
an editorial reading and add no signed grants or rules.

```sh
python3.12 -B -m unittest -v tests.test_structure_counts
```

## Replay the two readings

A and B deliberately share all the grants of `681`. Each is free
to choose a sense of will, so we can hear how the same words fare
on two readings of the same evidence. Only after B has asked about
the personal will does B admit `2014` and repeat the question.

| Reader and evidence | Typed question | Result |
| --- | --- | --- |
| A before choosing | No typed question yet | **AMBIGUOUS** is a diagnostic. |
| A with `681` | `count(naturalwills,one)` | **OPPOSED**. Two natural wills yield the inferred denial `!count(naturalwills,one)`. |
| B with `681` | `count(personalwills,one)` | **OPEN**. Neither sign follows in this fragment. |
| B with `681` and `2014` | `count(personalwills,one)` | **SUPPORTED** directly by §8. B kept the same reading. |

Between A’s question and B’s, the bearer changes. The denial A
obtained still holds, but it concerns natural faculties and leaves
B’s personal question untouched. Between B’s first and second
questions only the evidence changes. Now B has grounds to affirm
what the council fragment left open.

The intervening exchanges in
[lines 6–9](../../sources/07-wills/dialogue.txt#L6-L9) show why even
two answers of **OPPOSED** can call for different explanations.
A’s “two wills” means `count(naturalwills,two)` and gets support.
One operation is ruled out by a separate count of two. When A asks
instead about `opposition`, the question is whether the wills conflict.
The denial comes directly from `!opposition`, and `concord` has its
own positive grant.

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

**Who can use Cairo?** The readers pool their premises for each
`A&B` question. The joint proof can draw on B’s §8, but the pool
lasts only for that turn. A alone still gets **OPEN** on the explicit
personal question. The [intersection of separate closures](../dialogues/README.md#choosing-the-documents)
asks what each document can establish on its own. Only signed
conclusions common to both survive, among them two natural wills.
One personal will drops out.

**Cairo alone.** The combined replay displays only `681` for two
natural wills because the [interpreter](../../casaubon/dialogue.py#L110-L131)
keeps one proof per sign. Removing the shared documents with `use none`
reveals the other warrant. B retains `2014` and the personal reading,
so B’s “two wills” asks `count(personalwills,two)`. Cairo’s one personal
will supplies a reason to deny two. When B asks explicitly about natural wills,
Cairo supports two and rules out one. Both positive counts are thus
available from Cairo alone.

## What the certificates cover

A proof of a denial and a proof that we cannot derive an affirmation
do different work in [answer 61](../../agda/Sessions.agda#L806-L821).
For A, `proof-3` derives the signed denial of one natural will, while
`absent-1` maps any derivation of the affirmation to the empty type.
The latter is constructive negation of derivability. B’s **OPEN** in
[answer 66](../../agda/Sessions.agda#L868-L885) requires two such
absence proofs, one for each sign of the personal claim.

[Answer 67](../../agda/Sessions.agda#L887-L907) uses Cairo’s direct grant
of one personal will. The separate [cairo proof](../../agda/Conversation.agda#L70-L79) pairs
both positive counts from `2014` alone. Forward closure and backward
certificate search use the same grants and rules, and the
[Agda checks](../../agda/README.md#what-the-check-establishes) concern
the emitted contexts. The additional dialogue trials run in Python.

If we hesitate to speak of one will, the reason depends on whose
will we mean. For the council’s two natural wills, agreement is
compatible with distinction, and it is the explicit count of two
that rules out one. Once we ask about the acting subject, the selected
clauses leave us without an answer. Admitting Cairo supplies one
personal will without disturbing the natural count. Neither the proofs
nor the silence of those clauses tells us how the council would have
answered had the question been put in Cairo’s personal register.
