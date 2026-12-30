# Constantinople III and Cairo · Whose “one will”?

In the local summary of the *Exposition of faith* at Constantinople III,
Christ’s human will follows his divine will. We might take their
agreement as a reason to speak of “one will”. Yet to say that one
will follows the other is already to distinguish them.

The council counts two natural wills. Here a will is a faculty,
a capacity to will. Christ has one in virtue of his human nature
and one in virtue of his divine nature. The distinction is between
what Christ is, human and divine, and who he is, the one person
who exercises both faculties. Naming that person still leaves a
step to take before we can say how many wills he has **as a person**.

That step explains the four replies in Casaubon’s dialogue. Until
the readers specify what they are counting, the question is
**AMBIGUOUS**. The council’s count of two rules out one natural will
(**OPPOSED**), whereas the selected clauses give us grounds neither
to affirm nor to deny one personal will (**OPEN**). To see why the
last reply is **SUPPORTED**, keep the personal question fixed and
admit a second document. On the local reading of §8, the Cairo
agreement of 2014 attributes one personal will to the person who
acts while retaining a will for each nature.

## From a phrase to a count

The temptation to carry a number from one claim to another arises
even when the wording tells us exactly what to count. Consider the
phrase from Chalcedon’s Definition transcribed in the catalog entry
[chalcedon-natures](../../sources/catalog.json#L156-L174),
key `451`, **Final confession, four adverbs**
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

Suppose each nature has a will. Could the two natures share one?
The [proof note on natural faculties](../../agda/README.md#what-forces-two-natural-wills)
shows what would rule that out. If we could tell from a will alone
which nature it belongs to, a shared will would have to give us two
different answers. The wills would therefore have to be distinct.
Even with this extra premise we have counted only natural faculties.
For a personal count it might seem more promising to start with a
passage in which the word “will” itself designates a person.

## Whose will at Nicomedia?

In chapter 1, section 1 of the
[Greek edition](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml)
(`decrees-grc` 1.1), Constantine writes to the church at Nicomedia.
After speaking of the Father he turns to the Son. The XML gives
“υἱὸν δέ, τοῦτ᾿” and then “τὴν τοῦ πατρὸς βούλησιν”.
At the end of line 1 on [the printed page](../history/facsimiles/gelasius-1918-193.jpg)
we can also read *ἔστι*. The two words *τοῦτ᾿ ἔστι* introduce
an explanation, “that is”. The
[Latin translation](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml)
(`decrees-lat` 1.1) makes the connection explicit with *hoc est* in
“filium autem, hoc est voluntatem patris”. My tentative local gloss
of the Latin is “the Son, that is, the Father’s will”. The Greek
genitive *τοῦ πατρὸς*, the form that expresses possession here,
likewise answers “whose?”

Both XML headers list Athanasius of Alexandria under
*De decretis Nicaenae synodi (Chapters 41 and 42)*, but the salutations
identify Constantine as the speaker. We have no grounds here for
attributing a separate endorsement to Athanasius. The Latin helps
us read the Greek without supplying an independent vote for a count.

The singular “will” looks promising precisely because it designates
one person. But compare “the Son is called the Father’s will” with
“the Son has one will”. In the first sentence the Father possesses
the will and the Son is the one so named. Only in the second does
the Son possess the will we propose to count. Neither the Greek nor
the Latin enumerates the wills of the acting Christ or distributes
faculties between his natures.

We can see how much the second sentence adds by letting a reader,
B, take responsibility for it. In this hypothetical dialogue the
readers share only the council fragment `681`. Neither the Greek nor
the Latin supplies a premise. B first reports the proposed personal
count (`~`), which leaves it **OPEN**, then accepts it (`+`). B’s
own commitment is the sole reason the personal count becomes
**SUPPORTED**, while one natural will remains **OPPOSED** throughout.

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
verbs describe what one agent does, perhaps we can count one
operation. In the council comparison an operation means a natural
principle of action, the power by which the agent acts.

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
and on each count of wills separately. Neither Nicomedia text
supplies any of the grants.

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
to **BOTH**, meaning that the reader now has grounds for an affirmation
and its denial. The council’s count of two still rules out one by
`operationsTwoExcludesOne`. Since B’s count of one in turn rules out
two, the conflict extends to both counts of operations.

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
the XML line breaks after *τῷ*.

```grc
ἡ γὰρ βούλησις ὁμοῦ καὶ τῷ
>αὐτῆς ἐμπέπηγε
```

The last word of [printed line 10](../history/facsimiles/gelasius-1918-193.jpg)
is *οἰκητηρίῳ*, “dwelling”. The [Latin translation, `decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L130-L132)
reads “in habitaculo suo simul fixa est”. My tentative local gloss is
“at the same time it is fixed in its own dwelling”. Here it is the dwelling
that belongs to the will. Both languages offer an image for how the
Son can come forth and remain in the Father. Neither says that the
Son possesses a faculty.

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
XML takes us straight from the article *τὴν* to the verb *διέστησεν*.
The [printed lines 15–16](../history/facsimiles/gelasius-1918-193.jpg)
read *τὴν βούλησιν διέστησεν*.
The Latin reads “non autem divisam ex patris substantia voluntatem separavit”.
My tentative gloss is “but it did not separate off a will divided
from the Father’s substance”. The Latin names the object *voluntatem*
just as the printed Greek names the will. The [disputed ending of
“divided”](../history/textual-limits.md) bears on which thing the
participle describes.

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
by `naturalwillsTwoExcludesOne`. The exclusion works in reverse as well.
Although B retains the council’s direct grant of two from `681`,
`naturalwillsOneExcludesTwo` derives its denial from B’s commitment
to one. Hence `count(naturalwills,two)` is also **BOTH**.

The personal question remains **OPEN** throughout. To see why this
trial differs from the one at 1.1, omit the `B +` line in each.
Both sessions now end alike, with one personal will **OPEN** and
one natural will **OPPOSED**. At 1.1 B supplied an answer where the
council fragment gave none. Here B contradicted an answer it already
gave. The difference turns on which claim B accepted, and neither
trial gives us independent evidence for that claim. For that we need
to see what the documents in the dialogue actually contribute.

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
*proeessione*. The print reads *processione*.
The three Greek line endings above were checked against the
[scan of p. 193](https://archive.org/download/gelasiuskircheng28gelauoft/page/193.jpg).
This is a comparison with the printed edition, without a fresh
collation of its manuscripts.

## What each document contributes

At Nicomedia we could ask whose will or whose command the Greek
wording described. For the two documents in case 07 the catalog
contains neither a transcription nor a gloss of the relevant passages.
Here our evidence consists of the
[local summaries](../../sources/07-wills/README.md#L5-L14)
and their [editorial mapping](../../sources/07-wills/case.json).
“One will” and “two wills” are English
[dialogue phrases](../../casaubon/dialogue.py#L39-L57).
I have not consulted the editions identified by the external links.

**`681` · [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm).**
In the local account of the *Exposition of faith*, just after the summary
of the five synods (earlier councils), the human will follows the
divine. To read agreement as identity of natural will would contradict
the explicit count of two. Because *follows* distinguishes the
human will from the divine, the council can affirm agreement and
deny opposition without surrendering that count.

The tables record the editor’s reading as signed grants, premises
that either affirm a claim or deny it.
The mark `!` signals a denial, so `!opposition` says the wills do
not conflict.

| Local locator | Relevant direct signed grants |
| --- | --- |
| [Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15) | `count(subjects,one)`, `count(natures,two)`, `union` |
| [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21) | `count(naturalwills,two)`, `count(operations,two)`, `concord`, `!opposition` |

**`2014` · [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).**
The local summary of §8 assigns each nature its own will and energy,
its power to act. When the summary speaks of one personal will, it
attributes that will to the acting subject, the person who exercises
those powers.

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

If we read “one will” as a claim about natural faculties throughout,
both witnesses reject it. If we read it as a claim about the person
throughout, the council fragment leaves the matter open and Cairo
affirms it. To get a rejection followed by an affirmation we have
to change what we count between documents.

The proof [OneWill.certified](../../agda/Separation.agda#L81-L115)
in the `OneWill` module of `Separation.agda` (lines 161–194) gives
the four separate answers for “one will”. The
[comparison of signs](../research/translation-loss.md#which-pairs-disappear)
also gives the answers for “two wills”. Each document contributes
all its own grants and no others, with no reader commitments. The
choice facing the editor is which answers to put side by side.

A **linked** comparison asks the same question of both documents.
An **independent** comparison lets the wording of each document
guide the choice of sense there. In either comparison we keep that
sense fixed within a document as we change the numeral from one
to two.

| 681 sense | Cairo sense | Admitted by | One in 681 | One in Cairo | Two in 681 | Two in Cairo |
| --- | --- | --- | --- | --- | --- | --- |
| natural | natural | Both | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED |
| natural | personal | Independent only | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |
| personal | natural | Independent only | OPEN | OPPOSED | OPEN | SUPPORTED |
| personal | personal | Both | OPEN | SUPPORTED | OPEN | OPPOSED |

Look first at the second and fourth rows. Cairo gives exactly the
same answers in both, rejecting “two” and affirming “one” on the
personal reading. Only the second row sets that affirmation beside
the council’s support for two natural wills. The qualifiers in the
local accounts invite just this pairing, but it would be a mistake
to infer a disagreement. Cairo alone supports both counts.

The fourth row shows what the pairing obscures. When we ask about
the acting subject throughout, the council fragment neither affirms
nor denies the very claim that §8 affirms. The third row begins
with the same silence but passes over Cairo’s answer by turning
back to natural faculties.

### When can separate answers be combined?

For the apparent reversal to survive a linked comparison, some
reading would have to yield both replies. The set of readings on
which the council rejects the claim is {natural}, while the set on
which Cairo affirms it is {personal}. We can choose a member of
each set independently, but the sets have no member in common.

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
[`assess`](../../casaubon/observations.py) to compare four ways of
assigning premises. **Council** and **Cairo** retain all the grants
the editor recorded for each document. In **Unity** a reader adds
just `count(personalwills,one)` to Council as a hypothetical
commitment. The personal answer becomes **SUPPORTED**, as in Cairo.

The more telling test runs in reverse. In **Withheld** we take away
only the personal count from Cairo. If naming the single subject
sufficed, we could recover the count from what remains. Instead the
answer becomes **OPEN**. All four versions still give **OPPOSED** for
one natural will. The test changes the premises without adding any
rule connecting the number of persons to the number of wills.

What would settle the point in the *Exposition* is wording that
counts the personal will of the single agent explicitly, beyond saying
that the human will follows the divine. For §8 the question is whether
“one” qualifies the will itself or only its bearer. The local summary
expressly favours the former. Withholding the count shows how much
depends on that reading, but we have no local transcription against
which to check the syntax of either passage. A proof about compatible
choices cannot decide which wording a witness used.

## Can refinement connect the two counts?

There is a subtler way to argue from two to one. We might count the
faculties separately because one is human and one divine, then group
them together because the same person exercises both. To see what
this would establish, we need to distinguish grouping the same things
differently from changing the things we count.

A finer way of grouping things **refines** a coarser one if anything
grouped together by the finer criterion stays together under the
coarser. For two counts of the same things **at one respect**, that
is, with the aspect under consideration held fixed,
[Relative.Refinement.injective](../../agda/Counting.agda)
shows why there can be no more coarse groups than fine ones.
Choose a representative of each coarse group, or class, and record
the fine class it belongs to. Two representatives in the same fine
class would already belong to the same coarse class. We thus have
an injection from coarse indices to fine ones, a map that sends
distinct classes to distinct classes.

Even the stronger comparison between powers of willing and acting in
[FacultyMap.factor and unique](../../agda/Independence.agda) starts
with something shared. Each nature picks out both a will and an
activity. Can we go directly from the will to the corresponding
activity? Exactly when any natures that share a will also share an
activity. Otherwise the same input would require two different
outputs. When the map exists, the pairings by nature fix all its
values.

Neither theorem tells us how to pair natural faculties with personal
wills. To use refinement here we would first have to explain what
connects the two ways of counting.

### Where does the common domain come from?

Suppose an editor proposes links between the bearers eligible for
two counts. Each count has a finite frame specifying what we count,
which bearers qualify, whom the claim concerns and in what respect.
Each link picks out a pair of classes, one in each frame. We want
those pairs to specify a surjection, a function that assigns each
source class one target class and reaches every target class.
For **exactly these pairs** to form its graph, two conditions are
necessary and sufficient.

1. **Every class on each side occurs in a link.**
2. **Links from the same source class end in the same target class.**

The common domain for refinement is now the **set of links**. We
can group the same links by the class of their source or by the
class of their target. Since (1) leaves no class unrepresented, the
groups on either reckoning correspond one to one with the original
classes on that side. By (2) each source group lies in a single
target group. This containment is precisely refinement on the links.

Sending each source group to the target group containing it gives
the unique function indicated by the pairs. Every target group
contains a link, so the function is onto and the target count cannot
exceed the source count. Conversely, the graph of a surjection covers
both sides and, being the graph of a function, satisfies (2). The
reduction to refinement is a prose argument. The Agda injection
applies once we have presented the two counts on links.

Linking each bearer to itself on a single domain recovers ordinary
refinement. Pairing the will and activity assigned to each nature
recovers the [activity question](../../agda/README.md#do-two-activities-require-two-wills).
There the model supplies sections, choices of a nature for each
will and each activity, so every class occurs. But a link for one
member of a class can hide the absence of a link for another.
A claim about **each nature** needs evidence for each bearer.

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

Suppose the Word (the Son) exercises both faculties and every exercise by that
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
pairs of classes and the closure of each document, the full set of
claims and denials that follow from its premises. The proposed
links constrain an editorial reading and add no signed grants or rules.

```sh
python3.12 -B -m unittest -v tests.test_structure_counts
```

## Replay the two readings

The dialogue separates two changes that the second row of the
comparison table made together. A and B deliberately share all
the grants of `681` while choosing their own readings.
This lets us vary the question while holding the evidence fixed.
Then B keeps the personal reading and adds `2014`. We can now see
the effect of new evidence on the very same question.

| Reader and evidence | Typed question | Result |
| --- | --- | --- |
| A before choosing | No typed question yet | **AMBIGUOUS** is a diagnostic. |
| A with `681` | `count(naturalwills,one)` | **OPPOSED**. Two natural wills yield the inferred denial `!count(naturalwills,one)`. |
| B with `681` | `count(personalwills,one)` | **OPEN**. Neither sign follows in this fragment. |
| B with `681` and `2014` | `count(personalwills,one)` | **SUPPORTED** directly by §8. B kept the same reading. |

Of the first two replies to A, only the second gives a reason to
deny a claim. Before A chooses a reading, the dialogue cannot even
tell which claim to test. B’s **OPEN** differs from both replies.
The personal question is precise, but the council fragment provides
no answer either way. That is why B can accept §8 without withdrawing
anything the two readers accepted together.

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

The difference between A’s **OPPOSED** and B’s **OPEN** rests on
two kinds of proof. In [answer 61](../../agda/Sessions.agda#L806-L821),
`proof-3` derives the signed denial of one natural will from the
count of two. A separate proof, `absent-1`, shows that any derivation
of the affirmation from these premises would lead to an impossibility.
In Agda this means mapping such a derivation to the empty type, a
type with no inhabitants. This is constructive negation of derivability.
For B’s **OPEN** in [answer 66](../../agda/Sessions.agda#L868-L885)
we need two such absence proofs, one for the affirmation and one for
the denial of the personal claim.

[Answer 67](../../agda/Sessions.agda#L887-L907) uses Cairo’s direct grant
of one personal will. The separate [cairo proof](../../agda/Conversation.agda#L70-L79) pairs
both positive counts from `2014` alone. The dialogue works forward
from the premises to all their consequences (the closure), while
the certificate search works backwards from a claim to its grounds.
Both use the same grants and rules. The
[Agda checks](../../agda/README.md#what-the-check-establishes) verify
each proof in its emitted context, the premises the software supplied
for that answer. The additional dialogue trials run in Python.

Return to the human will that follows the divine. Their agreement
is compatible with their distinction, and the council’s explicit
count of two rules out one natural will. The selected clauses also
tell us who wills. What they leave open is how many personal wills
to attribute to him. Cairo supplies one without disturbing the
natural count. Neither the proofs nor the silence of those clauses
tells us how the council would have answered had the question been
put in Cairo’s terms.
