# Constantinople III and Cairo · Whose “one will”?

*υἱὸν δέ, τοῦτ᾿ ἔστι τὴν τοῦ πατρὸς βούλησιν* — “the Son, that is,
the Father’s will”. In [Constantine’s letter to
Nicomedia](../history/facsimiles/gelasius-1918-193.jpg) a singular
noun, “will”, names the Son himself. Can we cite Constantine
for one personal will in Christ? He has told us whose
will the Son **is**. To ask how many wills the Son **has** is already
to change his place in the sentence.

In the *Exposition of faith* of the Third Council of Constantinople
we do hear about Christ’s own wills. On the reading adopted here,
the council identifies one acting subject and says that Christ’s
human will follows his divine will.
To say that one *follows* the other is already to distinguish
two capacities to will, one belonging to each nature. If the
same person exercises both and they agree, can we credit the
council with affirming “one will”?

In Casaubon’s dialogue “one will” is **AMBIGUOUS** until we say
**what bears the will**. Two imaginary readers, A and B, put
those words to the same council. A asks about a single natural
faculty of willing, which the council’s count of two rules out
(**OPPOSED**). B asks whether Christ as the person who acts has
one personal will. The selected clauses give B grounds neither
to affirm that count nor to deny it (**OPEN**).

B keeps the personal reading and admits a second witness, the
Cairo agreement of 2014. On the local reading of §8, B can now
affirm one personal will (**SUPPORTED**). Since §8 also assigns
a will to each of Christ’s two natures, we can cite Cairo alone
for both counts. To see whether the two witnesses disagree, we
need to know when a passage actually counts wills and when we
have supplied the count ourselves.

## From a phrase to a count

If Christ has two natures, must he have two wills? We can begin
with a phrase from Chalcedon’s Definition, transcribed in the catalog
entry [chalcedon-natures](../../sources/catalog.json#L156-L174),
key `451`, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Its local gloss reads

> Recognized in two natures without confusion, change, division or separation.

In *ἐν δύο φύσεσιν* the numeral counts natures. The four adverbs
qualify how we recognize Christ in those natures. The editor
records `count(natures,two)` and reads each adverb as a constraint
on the union. These five premises, called *grants*, say nothing
about wills or the later distinction between natural and personal
will. Even the wider fragment `451` in the [Chalcedon study](05-chalcedon.md),
which adds one subject and union among other grants, leaves both
`count(naturalwills,two)` and `count(personalwills,one)` **OPEN**.
Neither claim nor its denial follows here.

Suppose each nature has a will. Could the two natures share one?
The [proof note on natural faculties](../../agda/README.md#what-forces-two-natural-wills)
shows what would rule that out. If we could tell from a will alone
which nature it belongs to, a shared will would have to give us two
different answers. The wills would therefore have to be distinct.
Even with this extra premise we have counted only natural faculties.

For a count of personal wills, Constantine’s letter to Nicomedia
looks more promising. There the singular “will” seems to pick out
the very person whose wills we want to count.

## Whose will at Nicomedia?

Who calls the Son the Father’s will? The Greek text and its Latin
translation both name Athanasius of Alexandria in their XML headers
as the author of *De decretis Nicaenae synodi (Chapters 41 and 42)*.
But the words come from a letter quoted in that work. The Greek
and Latin [salutations](../history/nicomedia.md) agree that
Constantine writes to the church at Nicomedia. To cite his words
as Athanasius’s own confession we would need evidence of
Athanasius’s assent.

The force of the identification is harder to see in the
[Greek XML](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml)
(`decrees-grc` 1.1). The text runs from “υἱὸν δέ, τοῦτ᾿” straight to
“τὴν τοῦ πατρὸς βούλησιν”. At the right edge of
[page 193, line 1](../history/facsimiles/gelasius-1918-193.jpg)
I read *ἔστι*. With it, *τοῦτ᾿ ἔστι* introduces the phrase on line 2
as an explanation of “Son”. The [Latin translation](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml)
(`decrees-lat` 1.1, Latin line 1) has the same construction in
“filium autem, hoc est voluntatem patris”.

Restoring “that is” in the Greek makes the identification clearer.
It leaves *τοῦ πατρὸς* intact. In both languages the “will” belongs
to the Father. Even if the singular designates the Son himself,
it tells us how Constantine names the Son, leaving the number of
the Son’s own wills undecided.

Suppose our reader B takes “the Son is the Father’s will” to warrant “the Son
has one personal will”. We can see who supplies the count by letting
B first report the second claim (`~`), then accept it (`+`).
In this hypothetical dialogue the readers share only the
selected clauses of Constantinople III (`681`), which count two
natural wills. Neither version of the letter supplies a premise.
When B asks (`?`) about the personal count after the report,
neither affirmation nor denial follows. The answer is **OPEN**.
It becomes
**SUPPORTED** solely on B’s commitment. One natural will remains
**OPPOSED** throughout.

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

In 1.2 of his letter to Nicomedia, Constantine gives the will a
new role. Having used it to name the Son, he makes it the grammatical
subject of two verbs. If they describe a single agent at work,
could we count one operation? At Constantinople III we take an
operation to mean a natural principle of action, the power by
which the agent acts.

| Passage | How the Son comes forth | Subject | Coordinated verbs |
| --- | --- | --- | --- |
| [`decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L141-L148) | “ἀμερίστῳ προελεύσει” | “ἡ γὰρ βούλησις” | “πράττει τε καὶ διοικεῖ” |
| [`decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L125-L132) | “individua proeessione” | “Voluntas enim” | “et agit et administrat” |

I read the phrases as “by an undivided coming forth”, “for the will”,
and “both acts and governs”. The Latin keeps the same subject for
both verbs across a description of the different kinds of care
each thing needs. We might take governing to explain how the
will acts. On that reading one agent carries on
a single sustained activity despite the variety of its objects.

The preceding reference to indivisibility seems to favour this
reading until we ask what “undivided” qualifies. It describes the
Son’s coming forth. Even a single undertaking could draw on more
than one power, so counting either the verbs or their subject
leaves the number of natural principles undecided.

The [case mapping](../../sources/07-wills/case.json#L8-L21) grants one
subject and two natural operations. In a fresh trial the readers
share only `681`, with no initial readings or commitments. Neither
Nicomedia text supplies a grant. On turn 5 B alone accepts
`count(operations,one)`. Repeating the questions shows whether
that choice affects either count of wills.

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

In his letter to Nicomedia, Constantine calls the Son the Father’s
will (1.1). When he goes on to speak of the will that commands
creation, does he still mean the Son?

In 1.2 the will acts and governs even as it stays fixed. A gap
in the transcription obscures the comparison with the Son. The
[Greek XML, `decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L146-L148)
leaves us with a dative article followed by a possessive genitive.
The noun they qualify is missing.

```grc
ἡ γὰρ βούλησις ὁμοῦ καὶ τῷ
>αὐτῆς ἐμπέπηγε
```

Across [Greek lines 10–11](../history/facsimiles/gelasius-1918-193.jpg)
I read *τῷ οἰκητηρίῳ αὐτῆς ἐμπέπηγε*. With the noun at the end of
line 10 restored, *τῷ* introduces the dwelling and *αὐτῆς* tells
us whose it is. The will is “fixed in its own dwelling”, as in
[Latin lines 8–9, `decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L130-L132),
“in habitaculo suo simul fixa est”.

Since Greek lines 8–9 describe the Son as always in the Father,
a reader might identify the dwelling with the Father. Yet *αὐτῆς*
relates the dwelling to the will without naming the dwelling’s
referent. The analogy needs only the simultaneity expressed by
*ὁμοῦ* and Latin *simul*. Just as a will can govern things beyond
its dwelling while remaining there, the Son can come forth to order
creation while remaining in the Father. What the will has in this
image is a dwelling. We still have no count of faculties in the Son.

Constantine next asks whether anything stands between Father and
Son. His answer, “nothing”, makes it all the more important to see
what passes to creation. In
[`decrees-grc` 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L151-L152)
the subject of *παρείληφε* (“has received”) is

```grc
αὕτη γὰρ ἡ τῶν
πραγμάτων συμπλήρωσις
```

I take this to mean “for this fullness of things”.
Creation receives the will’s command, as in
[`decrees-lat` 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L134-L139),
“rerum plenitudo sensu accepit voluntatis praeceptum”.
To follow the distinction between the command and the will
that issues it in Greek, we need to account for two successive
breaks in the
[Greek XML](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L150-L155).

```grc
παρείληφε τὸ τῆς βουλήσεως πρόσ-
 >ταγμα, οὐχὶ δὲ μερισθεῖσαν ἐκ τῆς τοῦ πατρὸς οὐσίας τὴν
>διέστησεν.
```

Greek lines 14–15 divide *πρόσ- / ταγμα* just as Latin lines 11–12
divide *prae- / ceptum*. Both halves survive in each language,
though the Latin XML joins them. At the next Greek break no amount
of joining will supply the object. Where the XML goes from the
article *τὴν* to the verb, [lines 15–16](../history/facsimiles/gelasius-1918-193.jpg)
read *τὴν βούλησιν διέστησεν*. What creation received was the
command, and what it did **not** separate was the will.

The Latin names the object *voluntatem* in “non autem divisam ex patris substantia voluntatem separavit”.
With the printed *μερισθεῖσαν*, “divided” agrees with the will,
as *divisam* does in Latin. The [apparatus](../history/textual-limits.md)
cites that Latin form and records *μερισθεῖσα*, which could describe
the recipient instead. The object stays the same either way.
Denying the act of separation need not deny division separately.

Whose will issued the command? *τῆς βουλήσεως* qualifies the command,
while *τοῦ πατρὸς* now qualifies substance. Reading the will as the
Son of 1.1 is a contextual inference, favoured by the question about
Father and Son. Even on that reading, the singular identifies the
source of the command without counting the Son’s faculties.

A reader who took the single commanding will to exhaust Christ’s
natural wills would therefore be supplying a premise. This hypothetical
trial starts with only Constantinople III (`681`) shared and no
initial readings or commitments. The council counts two natural wills.
The reader B first reports (`~`) the proposed count of one, then
accepts it (`+`). Each time B asks (`?`) about both natural and
personal will.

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

Reporting one natural will leaves it **OPPOSED**. Accepting it on
turn 5 produces two conflicts. One natural will becomes **BOTH**
because B affirms what `naturalwillsTwoExcludesOne` rules out. B
also retains the council’s direct grant of two from `681`, while
`naturalwillsOneExcludesTwo` now gives grounds to deny it. Hence
`count(naturalwills,two)` is also **BOTH**. The personal question
remains **OPEN**.

If we omit the `B +` line here and in the trial at 1.1, both end
with one personal will **OPEN** and one natural will **OPPOSED**.
At 1.1 B supplied a personal count where the council gave none.
Here B contradicted its natural count. To find independent grounds
for either claim we must turn to the documents the readers admit.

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
I compared the Greek and the separately numbered Latin below it
on the [local page image](../history/facsimiles/gelasius-1918-193.jpg)
([scan credit](https://archive.org/download/gelasiuskircheng28gelauoft/page/193.jpg)).
The print quotations join lines and omit quotation marks at the
left margin. The Nicomedia glosses are my own. The XML and its printed source
give us one edition. I have not collated the manuscripts.

## What each document contributes

At Nicomedia we could check the Greek against the printed page.
For Constantinople III and the Cairo agreement, the two witnesses
in case 07, the catalog has neither a transcription nor a gloss.
I use the [local summaries](../../sources/07-wills/README.md#L5-L14)
and their [editorial mapping](../../sources/07-wills/case.json).
“One will” and “two wills” are English
[dialogue phrases](../../casaubon/dialogue.py#L39-L57).
I have not consulted the editions linked below.

**`681` · [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm).**
The local summary directs us to the *Exposition of faith* just
after the review of the five synods (earlier councils). The editor
draws the count of one subject from the confession there. In the
local Greek excerpt from that confession (E02), four adverbs
qualify the recognition of Christ in two natures, as at Chalcedon.
The note accompanying the parallel excerpts reports that this
vocabulary recurs when the council turns to willing and acting.

Where does the council answer A’s question about natural wills?
We could accept all four qualifications of the union and still
have to ask whether each nature has a will of its own.
The editor takes the count of two natural wills from
the later clauses. They also describe how the wills agree. Reading
agreement as identity would contradict that count. Each grant
carries a sign, affirmation or denial. The `!` in `!opposition`
denies that the wills conflict.

| Local locator | Relevant direct signed grants |
| --- | --- |
| [Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15) | `count(subjects,one)`, `count(natures,two)`, `union` |
| [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21) | `count(naturalwills,two)`, `count(operations,two)`, `concord`, `!opposition` |

**`2014` · [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).**
I would put the local account of §8 in two sentences.
“Each nature has its own will and
energy. The single acting subject has one personal will.” The
first sentence assigns each nature a will and an energy, or
power to act. In the second, “single” tells us how many subjects
act. Only “one personal will” answers B’s question about the will
of that person. The editor records these two counts separately
among the four grants for §8.

If the wording of §8 itself warranted counting only the subject
here, we could keep the single agent and still have to leave
B’s question **OPEN**.

| Local locator | Direct signed grants |
| --- | --- |
| [§§4–5, union and distinction](../../sources/07-wills/case.json#L28-L33) | `union`, `!fusion`, `!separated`, `!divided` |
| [§8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39) | `count(subjects,one)`, `count(naturalwills,two)`, `count(operations,two)`, `count(personalwills,one)` |

If one subject implied one personal will, the first passage of
`681` would already answer B. The [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes other numbers only for the same thing counted. One
subject rules out two subjects. No rule takes us from a count
of subjects to a count of wills.

### What can the editor leave implicit?

Could Constantinople III have left the personal count implicit?
We can see what it takes to recover an unstated claim by looking at
Mary’s title in the [passage following the five synods](../../sources/07-wills/case.json#L8-L15).
The editor credits the Word (the Son) with a human mind and
divinity and calls Mary *Theotokos*, Mother of God. A reader who
knows whom Mary bore might expect to infer the title even if the
editor omitted it.

To recover a missing grant we need a rule that could supply the
last step of its proof. The [least basis argument](../research/alternative-grants.md#when-is-a-shortest-record-unavoidable)
shows why all ten grants of `681` are indispensable. Even with every
conclusion of the fragment available, none of the ten can be reached
by a final rule. The [rule for the title](../../casaubon/corpus.py#L68-L78),
for instance, requires both that the Word is God and that Mary bore
him in his humanity. The second premise is missing.

Losing the title also changes which witnesses we can cite together.
The [test of the council’s grants](../../tests/test_warrant_warrant_681.py) withdraws
one council grant at a time and counts each of the other 21 witnesses
once if the comparison changes. The first measure asks whether both
sides reach the same conclusion, including a denial, by any argument
of their own. The second asks whether they can reach it using only
premises they share.

| Council record | Grant withheld | Witnesses losing a shared conclusion | Witnesses losing a conclusion from shared grants |
| --- | --- | ---: | ---: |
| Registered | `god(word)` | 7 | 7 |
| Registered | `theotokos(mary)` | 5 | 3 |
| Hypothetical human birth | `theotokos(mary)` | 0 | 1 |

Withholding the Word’s divinity affects more witnesses than any
other omission by either measure. The two sevens agree because all
seven other witnesses that affirm it grant it directly.
Why does Mary’s title give five in one column and three in the
other? Only the declaration of 1994 (`1994`), Constantinople II
(`553`), and Gregory’s Letter 101 (`Gregory101`) grant it directly.
In the mappings of [Cyril’s second letter at Ephesus (`431`)](../../sources/04-ephesus/case.json#L8-L15)
and [Chalcedon (`451`)](../../sources/05-chalcedon/case.json#L11-L25),
the child Mary bore in his humanity is identified with the Word.
Together with his divinity this yields the title. Neither witness
shared that argument with `681` even before the omission. The
[indexed excerpt from Cyril](../../sources/catalog.json#L96-L108)
only denies that the Word’s divinity began from Mary. The positive
argument depends on the wider mapping.

The last row reverses the discrepancy. Suppose the confession at
Constantinople III identifies the Word as the one born of Mary according
to his humanity. Add just that **hypothetical** premise,
`born(word,mary,human)`, to `681` both with and without the title.
Now the council can recover the title, so every agreement in
conclusions survives. The [declaration of 1994](../../sources/04-ephesus/case.json)
and [Constantinople II](../../sources/06-one-nature/case.json) also
share both premises of the proof. [Gregory’s Letter 101](../../sources/12-gregory/case.json)
alone loses a common proof because this selection gives the title
but neither premise. As in the [comparison with Cyril’s account of suffering](../research/theory.md#when-is-a-particular-comparison-safe),
a proof available to one witness can disappear when we restrict
ourselves to shared grounds.

We would need wording that warrants the attribution of human birth
to adopt this wider reading. Even then, one personal will would
remain **OPEN**. For Mary’s title we could name a missing premise
of an existing rule. To infer one personal will from one subject
we would have to justify the rule itself.

### What would we miss if we omitted the personal will from §8?

An editor intent on preserving every agreement with other witnesses
could cut Cairo’s answer to the question of personal will. Suppose
we keep the single acting subject of §8 but withhold the attribution
of one personal will. Cairo alone now leaves one personal will
**OPEN** and still affirms two natural wills, ruling out one. Yet
all 21 comparisons survive because no other fragment supplies the
personal count or either denial it yields.

The [withdrawal test](../../tests/test_warrant_warrant_2014.py)
gives a different result for the subject of that same clause.
Five witnesses (`431`, `451`, `553`, `681`, and `1994`) agree with
Cairo on one subject. Each comparison loses three signs when we
omit that count from Cairo, since we also lose the grounds for denying
two and three subjects. That makes 15 losses across five comparisons.
Withholding union changes 6 comparisons but costs only 8 shared signs.
The same five witnesses and Vincent of Lérins all grant union, but
only `451` and `553` also share the denials of fusion and division
needed for the editor’s further inference to
[`united`](../../casaubon/corpus.py#L74-L75). Union reaches the most
witnesses. Counting each lost affirmation or denial separately gives
first place to one subject.

The entire advantage of union turns on *uniendo se homini*, “uniting
himself to humanity”, in the [local excerpt](../../sources/catalog.json#L286-L300)
from [Vincent’s *Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html)
(`Vincent14`, analogy of soul and flesh). The verb gives good grounds
for saying that the Word unites himself to humanity. A reader might
still hesitate to identify that act with the union confessed in
Cairo §§4–5 without seeing how the two passages describe the resulting
relation. On the registered reading, omitting union from Cairo leaves
only the denial of confusion in common with Vincent. If we withhold
the comparison on union from Vincent’s side throughout, retaining
*non confundendo*, union and one subject tie at five witnesses each.
Neither reading changes Cairo’s answer about personal will.

Over Mary’s title we found that two witnesses could agree without
sharing the grounds for their answer. Why do the two measures of
agreement coincide for Cairo? None of Cairo’s eight grants can be
recovered after withdrawal, since none is the conclusion of a rule.
That explains the loss to Cairo alone. To explain what happens
in comparison, consider the 46 affirmations and denials granted
directly anywhere in the collection. Among these, each of Cairo’s
17 conclusions has just one minimal set of premises, a set from
which nothing can be dropped. By the [least support argument](../research/common-ground.md#why-do-all-the-denials-survive),
any two records drawn from those 46 that establish the conclusion
must share the whole set. Even a shortened Cairo can therefore
prove every point of agreement from grounds it shares with the
other witness.

### How much of the *Exposition* must we cite?

The *Exposition of faith* of Constantinople III and the Cairo
agreement of 2014 both give us one acting subject and two natural
wills in Christ. Even if we withhold the personal will from Cairo
§8, we have shared grounds for each count taken separately.
Can we cite a single passage from each witness for both counts?

In Cairo we need only §8. In the *Exposition* the confession
following the five synods names the subject and the later clauses
on natural volitions count the wills. The local mapping preserves
no wording of the transition to tell us how much of the earlier
confession the later clauses take for granted.

Does any one answer require both citations? Under the
[registered rules](../../casaubon/corpus.py) the earlier passage
yields ten affirmations and denials, the later eight, with none in
common. Together they yield exactly those eighteen. In principle
an old answer could gain a new proof requiring both passages.
Here each answer has just one minimal set of premises, a single
grant. We change citations **between answers**, never in the
course of proving one.

What difference can it make, then, to count the whole council as
one witness? In a [three-way comparison with Chalcedon](../research/agreement-topology.md#what-survives-every-exact-presentation)
we keep all the registered grants, including Cairo’s personal count.
We ask which witnesses affirm two natural wills, which rule out
exactly one nature, and which reject division. For the last question
the choice of premises matters. Both councils use the four adverbs
qualifying the union, but the editor records them as four separate
denials only for [Chalcedon’s final confession](../../sources/catalog.json#L156-L173).
Chalcedon thus shares a denial of division with Cairo §§4–5.

In the [calculation](../../tests/test_warrant_scope_681.py) each
point represents a witness. We draw a side of a triangle whenever
two witnesses share the premises of a proof for one of our answers.
A missing side makes the circuit **absent**. A proof common to all
three fills the triangle. A complete circuit is a **boundary** if
one or more such triangles can fill it, and **nonzero** if no
collection of them can. With Cairo whole, the last two columns
count independent unfilled loops across the collection before and
after we reunite the council passages (23 witnesses, then 22).

| Questions | Earlier passage | Later passage | Whole council | Loops before | Loops after |
| --- | --- | --- | --- | --- | --- |
| Three questions | absent | absent | nonzero | 0 | 1 |
| Add one subject | boundary | absent | boundary | 0 | 0 |

The two absences in the first row have opposite causes. Only the
later passage shares Cairo’s count of two natural wills. Only the
earlier passage shares Chalcedon’s count of two natures, which
rules out exactly one.
The [merger theorem](../research/agreement-topology.md#which-loops-survive-a-merger)
explains why reuniting the passages creates one loop. This time
the points represent proofs. We join two points when one witness
supplies both proofs.
Chalcedon connects the argument from two natures to the denial of
division, and Cairo connects that denial to the count of wills.
Only the reunited council connects the ends of this path.

In “Add one subject” we ask one more question of the same passages.
The earlier passage, Cairo §8, and Chalcedon’s
[full confession](../../sources/05-chalcedon/case.json#L11-L25)
all identify one acting subject. That shared grant fills the
triangle even before the merger. The two zeros tell us that no
unfilled loop remains. To see which citation completes the circuit
we need the first two results in the row. The later passage still
lacks a side to Chalcedon.

Now keep the council whole and separate the Cairo passages.
On the editor’s reading §8 alone supplies both will counts, two
natural and one personal. But to reject division we need §§4–5
and to count one subject we need §8. Neither passage supplies
both agreements with Chalcedon, though every minimal set of
premises for any one Cairo conclusion fits within a single passage.

On the original three questions the [same test](../../tests/test_warrant_scope_2014.py)
shows that the loop survives only when both documents are whole.
Cairo connects the denial of division to the two natural wills
and the council connects those wills to the two natures. Each
connection takes two passages, even when we let each witness
prove its answer in its own way.

A reader might object that the editor’s division has no force
within a continuous profession of faith. In two hypothetical
readings of the *Exposition* we let the later clauses draw on
one earlier count at a time, leaving the earlier passage intact.
This time we change the premises available for an answer. We ask
whether the later passage alone can match §8 on one subject and
two natural wills, then whether it can complete the original
circuit with Cairo as a whole and Chalcedon.

| Earlier count available in the later passage | Both counts with §8? | Circuit through the later passage | Loops among 23 witnesses |
| --- | --- | --- | --- |
| `count(subjects,one)` | yes | absent | 0 |
| `count(natures,two)` | no | nonzero | 1 |

Since the later passage already counts two natural wills, carrying
forward the single subject gives us both agreements with §8.
Carrying forward the two natures instead lets us rule out a single
nature alongside Chalcedon and close the circuit. To choose between
these readings we would need to see how the *Exposition* introduces
the clauses on willing. Does it refer back to the person confessed,
to the distinction of natures, or to both?

## Must the unit change between witnesses?

The [wider Chalcedonian confession](../../sources/05-chalcedon/case.json#L11-L25),
Constantinople III (`681`), and Cairo agree on **who acts**. Only
the last two count wills. The council’s emphasis on nature and Cairo’s
reference to the person invite us to set two natural wills beside
one personal will. Have we asked both witnesses the same question?

Here each document stands alone, with all its own grants and no
reader commitments. In [`Separation.agda`](../../agda/Separation.agda#L81-L115),
the proof `OneWill.certified` in the `OneWill` module (lines 161–194)
checks all four answers to “one will”. The [comparison of signs](../research/translation-loss.md#which-pairs-disappear)
also gives the answers for “two wills”.

A **linked** comparison holds the bearer fixed across documents.
An **independent** comparison lets the wording of each document
guide the choice of bearer there. Both keep the chosen sense within
each document as the numeral changes from one to two.

| 681 sense | Cairo sense | Admitted by | One in 681 | One in Cairo | Two in 681 | Two in Cairo |
| --- | --- | --- | --- | --- | --- | --- |
| natural | natural | Both | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED |
| natural | personal | Independent only | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |
| personal | natural | Independent only | OPEN | OPPOSED | OPEN | SUPPORTED |
| personal | personal | Both | OPEN | SUPPORTED | OPEN | OPPOSED |

The affirmation under “One in Cairo” in the second row seems to
reverse the council’s denial. That impression disappears whichever
bearer we hold fixed. Asked about natural faculties, both witnesses
reject one and affirm two (first row). Asked about the person,
Cairo still affirms one personal will, but the council fragment
is silent (fourth row).

### When can separate answers be combined?

For “one will” the readings that yield the council’s denial form
the set {natural}. Those that yield Cairo’s affirmation form the
set {personal}. Each set has a member, but they have none in common.

The argument works for any list of questions under a shared
vocabulary. Collect for each document the senses that give the
requested answers. Independent choices are possible exactly when
each set has a member, an instance of
[Independent.combine and project](../../agda/Observations.agda#L67-L79)
with the local condition “yields these answers”. A linked choice
must belong to every set, and any member of their intersection
will do. The same reasoning applies to the [local ties](../research/observations.md#when-do-local-ties-combine)
in the observations guide.

What if a report records only whether each text affirms “one will”?
The council’s opposition and its silence both become **no**. The
two policies now yield the same pairs, (no, no) and (no, yes).
Adding “two wills” recovers the distinction even if we still record
only affirmations. The council affirms two only on the natural
reading, while Cairo affirms one only on the personal reading.
We can therefore recover both choices, distinguishing all four
independent rows and just two linked rows.

### Would unity of agency suffice?

In the fourth row Constantinople III leaves the personal count
open. Surely one acting subject whose two wills agree has one
personal will? Agreement describes how the faculties relate.
To see what further work the proposed personal count does,
we can add it to the council’s premises and withdraw it from Cairo’s.

The [test of adding and withholding the personal count](../../tests/test_foundations_faculties.py) uses
[`assess`](../../casaubon/observations.py) to compare four readings.
**Council** and **Cairo** retain all the editor’s grants. In
**Unity** a reader adds only `count(personalwills,one)` to Council
as a hypothetical commitment. The personal answer becomes
**SUPPORTED**, as in Cairo. In **Withheld** we remove just that
count from Cairo. The one subject remains, yet the personal answer
returns to **OPEN**. All four readings give **OPPOSED** for one
natural will. We have varied the premises without introducing a
rule that connects the number of persons to the number of wills.

What would settle the point in the *Exposition* is wording that
counts the personal will of the single agent explicitly, beyond saying
that the human will follows the divine. For §8 the question is whether
“one” qualifies the will itself or only its bearer. The local summary
expressly favours the former. Withholding the count shows how much
depends on that reading, but we have no local transcription against
which to check the syntax of either passage. A proof about compatible
choices cannot decide which wording a witness used.

## Can refinement connect the two counts?

Constantinople III distinguishes Christ’s human and divine wills.
On the local reading of §8, Cairo also attributes one personal
will to Christ. Could we reach that count ourselves by grouping
the two faculties of willing together because the same person
exercises both?

A finer grouping **refines** a coarser one if whatever belongs
together in the finer grouping stays together in the coarser.
For counts of the same things **in the same respect**,
[Relative.Refinement.injective](../../agda/Counting.agda)
shows why the coarser grouping can have no more groups, or
classes, than the finer. Choose one representative of each coarse
class and record its fine class. If two representatives landed
in the same fine class they would already be together in the
coarse grouping. This gives an *injection*, a map sending distinct
coarse classes to distinct fine classes.

Even the stronger comparison between powers of willing and acting in
[FacultyMap.factor and unique](../../agda/Independence.agda) starts
with something shared. In this model each nature picks out both
a will and an activity, and every will and activity comes from
some nature. Can we go directly from the will to the corresponding
activity? Exactly when any natures that share a will also share an
activity. Otherwise the same input would require two different
outputs. When the map exists, the pairings by nature fix all its
values.

Neither theorem tells us how to pair natural faculties with personal
wills. To use refinement here we would first have to explain what
connects the two ways of counting.

### Where does the common domain come from?

Imagine drawing a line from Christ’s human nature to the person
who exercises its power of willing, and another from his divine
nature to that same person.
The two ends of a line belong to different *frames*. A frame
specifies what we count, which bearers qualify, whom the claim
concerns, and in what respect. We group the bearers in each
finite frame according to which of them share a will. Each link
then picks out a source class on the side of the natures and a
target class on the side of the person.

When do **exactly these pairs** describe a surjection, a function
that assigns each source class one target class and reaches every
target class? Two conditions suffice, and both are necessary.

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
we set aside one place for the will of the divine nature (`d`)
and one for the will of the human nature (`h`). We can keep these
slots distinct (`fine`) or group them together (`merged`). For
`agent` we start with the Word (`w`) and stipulate one personal
will. The letters name the bearers, leaving us free to distinguish
each nature from its faculty and the person from his will.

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

The two ways of getting one now have quite different consequences.
In `merged` the divine and human natures still supply the two slots.
Counting them together gives one natural will, which both witnesses
reject. In `agent` the bearer is the person who acts. His one
personal will can stand alongside the two natural wills in `fine`.
Because the frames differ, `fine.refines(agent)` raises `ValueError`.
Even changing just the respect or just the eligible set breaks
frame equality.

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

Two readers, A and B, ask whether Christ has one will. They
deliberately share all the premises from Constantinople III
(`681`). A counts faculties of willing by nature and B asks
about the will of the person who acts. When B alone adds the
Cairo agreement (`2014`), we can see what §8 contributes to
the same personal question.

| Reader and evidence | Typed question | Result |
| --- | --- | --- |
| A before choosing | No typed question yet | **AMBIGUOUS** is a diagnostic. |
| A with `681` | `count(naturalwills,one)` | **OPPOSED**. Two natural wills yield the inferred denial `!count(naturalwills,one)`. |
| B with `681` | `count(personalwills,one)` | **OPEN**. Neither sign follows in this fragment. |
| B with `681` and `2014` | `count(personalwills,one)` | **SUPPORTED** directly by §8. B kept the same reading. |

The practical difference between **AMBIGUOUS** and **OPEN** is
what would resolve each difficulty. A need only clarify the
question. B has already done so and needs further evidence.
B can accept §8 without withdrawing anything the readers
accepted together.

[A’s questions in lines 6–9](../../sources/07-wills/dialogue.txt#L6-L9)
show why two answers of **OPPOSED** can call for different explanations.
A’s “two wills” means `count(naturalwills,two)` and gets support.
One operation is ruled out by a separate count of two. When A asks
instead about `opposition`, the question is whether the wills conflict.
The denial comes directly from `!opposition`, and `concord` has its
own positive grant.

### Reproduction

On our reading of §8 of the Cairo agreement (`2014`), Christ has
two natural wills and one personal will. The first two queries
check whether Chalcedon (`451`) already supplies either count.
Both answers should be **OPEN**. The catalog search for case 07,
which compares Constantinople III (`681`) with Cairo, should
return no excerpts.

Run the commands from the repository root. The last three replay
the [original dialogue](../../sources/07-wills/dialogue.txt#L2-L17),
compare the two documents independently, and check what happens
when we vary the sense of *will* or withhold Cairo’s personal count.

```sh
python3.12 -B -m casaubon source 451 'count(naturalwills,two)'
python3.12 -B -m casaubon source 451 'count(personalwills,one)'
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon run 07
python3.12 -B dialogue.py --common 681 2014
python3.12 -B -m unittest -v tests.test_foundations_faculties
```

For the shorter replay, start `python3.12 -B dialogue.py` with no
documents, commitments, or readings. Paste all three groups together.
The first retains original lines 2–5, 10–11, and 13–17. Both
readers start with the council. A reads *will* as natural and B
as personal. Only B adds Cairo. The second group
checks what each reader can say after pooling evidence for the
joint questions (`A&B`). The third removes the shared council
with `use none` to test Cairo alone. These last two groups are
hypothetical. Comments give expected replies.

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

With Constantinople III alone, A gets **OPPOSED** for one natural
will and B gets **OPEN** for one personal will. The certificates
distinguish a proof of denial from a proof that no derivation exists.
In [answer 61](../../agda/Sessions.agda#L806-L821),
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

When the human will follows the divine, we can distinguish the
two even in their agreement. We also know who exercises them.
To ask how many wills belong to him as a person is to change
the question. Cairo’s §8 answers it without disturbing the count
of natural faculties. Neither the proofs nor the silence of the
selected clauses tells us how the council would have answered
had the question been put in Cairo’s terms.
