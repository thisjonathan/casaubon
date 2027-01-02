# Trace a signed question offline

In his twelfth anathema Cyril of Alexandria asks Christians to confess
that the Word of God suffered in the flesh and was crucified in the
flesh. When we ask whether the Word suffered in the flesh, the
argument map cites this passage twice. Why cite the second clause
when the first already answers our question?

To argue from the second clause we have to accept that crucifixion
entails suffering. We can see how much depends on that inference
by setting the first clause aside. In Gregory of Nazianzus’s
Letter 101 we face a different difficulty. Does describing Christ
as capable of suffering tell us that he suffered?

The map expresses our claim as `suffered(word,human)`. Here `word`
names the person, God’s Son, and `human` says in what respect he
suffered. A *signed* question asks about an affirmation or a denial
(marked with `!`). Here **Query** traces the affirmation and **Opposite**
traces `!suffered(word,human)`, the denial that the Word suffered in
his humanity. Asking about the denial reverses the panels.

Both panels pool the selected documents. A rule can draw its premises
from different passages, so we need to follow the branches back to
their sources to see which argument each writer could make alone.

<details>
<summary>Generate the maps and navigate them by keyboard</summary>

To follow Cyril’s two clauses on screen, run the `Cyril12` command
with `--limit 5` from the repository root and open `cyril.html`
directly in a browser. The first command below finds `crucifixus`
in the catalog. The others let us compare the grounds for suffering,
inspect Mary’s title and the Spirit’s procession, and look for evidence
on both sides of a dispute. The last map uses a premise of our own.
No server, scripts, or network are needed. Edition addresses are plain text.

```sh
python3.12 -B -m casaubon catalog crucifixus
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --output passion.html
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --limit 5 --output cyril.html
python3.12 -B -m casaubon.argument_map Nestorius 'theotokos(mary)' --output title.html
python3.12 -B -m casaubon.argument_map Quicumque 'proceeds(spirit,word)' --limit 4 --output spirit.html
python3.12 -B -m casaubon.argument_map 325 Arius '!priorabsence(word)' --output conflict.html
python3.12 -B -m casaubon.argument_map none '!fusion' --local fusion --limit 1 --output trial.html
```

The command line checks document keys before formulas. Given `Leo29`
and `suffered(divine,human)`, it reports the unknown key first.
Correcting it to `Leo28` (listed under `04-ephesus`) reveals that
`divine` names a nature where the formula requires a person.

```sh
python3.12 -B -m casaubon list
python3.12 -B -m casaubon.argument_map Leo28 'suffered(word,human)' --output leo.html
```

Tab and Shift+Tab move between controls. Press Enter on Query or Opposite
to jump to that panel. The query appears on the left on wide screens
and first in a single column at 320 pixels. Rules start open. Enter or
Space toggles a rule or source.

</details>

## Why does Cyril appear twice?

In `cyril.html` both grounds under **Query** lead to
**Cyril12 · Twelve Anathemas, 12**. The
[case notes on Cyril](../../sources/04-ephesus/README.md#god-suffered)
take the content of the required confession as given. The editor
reads σαρκὶ (in the flesh) as a reference to Christ’s humanity
in both clauses. Each thus supplies a premise, or *grant*.

Under **Ground 1 of 2**, the **Direct grant** ends in the very
formula we asked about, `suffered(word,human)`. We can underline
παθόντα, the word for suffering. **Ground 2 of 2** begins with
**Rule · cross**. A rule needs **all** the premises beneath it.
Here it needs just one, `crucified(word,human)`. The direct grant
under that premise takes us to ἐσταυρωμένον, the word for crucifixion.
The inference from this verb to suffering is ours.

Either ground suffices for the affirmation. The **Opposite** panel
marks the denial **Missing**. Since only the affirmation follows,
the map labels it **SUPPORTED** and the denial **OPPOSED**.

To compare the words cited for each ground, open `cyril.html` afresh
and use this sequence, leaving `cross` open.

```text
Tab Tab Tab Enter Space Tab Tab Enter Space
```

Enter opens each source and Space closes it. The two Tabs between
sources pass through `cross`. Both sources show the same `cyril-cross`
transcription. **Current ground** tells us which grant the argument
uses at this point. When crucifixion is the current ground, suffering
appears under **Other editorial mappings** because it comes from the
same excerpt. Only crucifixion serves as a premise for `cross`.

Why does **Query** say **TRUNCATED** when we can see both grounds?
The claim, its direct grant, `cross`, the crucifixion claim, and that
claim’s grant fill all five places, or *nodes*. At the default limit
we also see a dashed branch for `passion`. This rule would let us
attribute the suffering of Mary’s child to the Word if we could
establish both that the child suffered in the flesh and that he was
the Word. The anathema as mapped supplies neither premise, so the
branch shows a **Blocked rule** and adds no third ground.

At `--limit 4` even the source under `cross` drops out of view.
The first source still lists crucifixion because the excerpt costs
no extra nodes. Hiding a branch leaves both grants in force. To see
whether the argument from crucifixion can stand alone, we have to
withhold the first grant.

## What survives if we withhold the event?

In `shorter.html` we withhold Cyril’s direct grant that the Word
suffered in the flesh but keep his grant of crucifixion. The
remaining source still shows the full [`cyril-cross` transcription](../../sources/catalog.json#L126-L139).
The header names the omitted grant, and **Withheld** marks it in
the list of other mappings. In `neither.html` we withhold both
grants to see what we owe to the crucifixion clause.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --output shorter.html
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --omit Cyril12 'crucified(word,human)' --output neither.html
```

In `shorter.html` suffering remains SUPPORTED because `cross` lets
us infer what we no longer grant directly. In `neither.html` the
rule lacks its premise. Suffering is OPEN because neither sign
follows in this fragment under these rules.
Adding `--local 'suffered(word,human)'` to the second command restores
SUPPORTED on the reader’s authority alone, even at `--limit 1` where
the branch is hidden.

In Cyril we set aside an explicit reference to suffering. In Gregory
of Nazianzus’s Letter 101 the question is whether the words we have
warrant the grant in the first place. The
[catalog’s contrast of flesh and divinity](../../sources/catalog.json#L176-L189)
describes Christ as *capable* of suffering in the flesh. The
[registered reading](../../sources/12-gregory/case.json) takes the
letter to say he *did* suffer. In `gregory.html` we suspend just
that attribution. Could we still infer that the Word suffered in
his humanity?

```sh
python3.12 -B -m casaubon.argument_map Gregory101 'suffered(word,human)' --omit Gregory101 'suffered(word,human)' --output gregory.html
```

Gregory’s selected passages supply no grant of crucifixion, so
`cross` cannot establish suffering. The rule `passion` requires
two premises, and the mapping supplies neither. It does not
identify Mary’s child with the Word or say that the child suffered
in the flesh. The denial we retain concerns suffering in the divine
nature. Since neither sign follows for suffering in the human
nature, that question is OPEN in this fragment.

What can we still cite Gregory for? In the edited record
`suffered(word,divine)` is still OPPOSED and
`theotokos(mary)`, Mary’s title Mother of God, remains SUPPORTED.
Removing the whole passage at “Ep. CI, attribution
of the passion and the Marian title” would cost us both the denial
of divine suffering and the title.

If we restore Gregory’s full record, which premise does he share
with Cyril? Only the fuller record of Cyril’s twelfth anathema
shares Gregory’s direct grant of suffering. In the shorter record
`cross` lets us infer suffering from crucifixion. Since suffering
was the only grant we withheld, the two records of Cyril yield
exactly the same conclusions.

The [pooling theorem](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
says that adding the same grants to each record preserves that
equality as long as the rules stay fixed. So even if we pool each
record with Gregory’s, the answers cannot tell us whether the two
writers supplied the same premise.

## Does the shorter confession still suffice without `cross`?

Suppose we accept only the crucifixion clause of Cyril’s twelfth
anathema and decline the inference from crucifixion to suffering.
The first map asks whether the Word suffered in the flesh. The
second checks that we still have grounds for saying he was crucified
in the flesh.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output restricted.html
python3.12 -B -m casaubon.argument_map Cyril12 'crucified(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output premise.html
```

Suffering is OPEN in both `neither.html` and `restricted.html`,
for different reasons. In `neither.html` we withheld both grants.
The **dashed branch** for `cross` shows that we may use the rule
but lack its premise. In `restricted.html` the header lists `cross`
as withheld and its branch disappears, although crucifixion remains
SUPPORTED in `premise.html`.

This [trial of rule permissions](../research/theory.md#what-if-the-inference-itself-is-in-dispute)
leaves Cyril’s wording fixed. Remove `--omit` and its two arguments
from the first command and Cyril’s first clause restores SUPPORTED
even without `cross`.

We now withhold Cyril’s direct affirmation of suffering again and
keep `cross` disabled. Can another witness supply what is missing?
On the editor’s reading, Leo’s letter to Flavian supplies only
the premise we kept from Cyril. Both witnesses give us grounds
for saying that the Word was crucified in the flesh, but without
`cross` we cannot infer that he suffered.

Cyril’s second letter (`431`) offers a different argument. It
identifies Mary’s child with the Word and says that the child
suffered in the flesh. In `letter.html` the rule `passion` lets us
put those premises together and name the Word as the sufferer.
In `both-withheld.html` we keep all three documents and withhold
`passion` as well. With neither inference available and the direct
grant still absent, the question of suffering in the flesh is OPEN.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output letter.html
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --without-rule passion --output both-withheld.html
```

## Inspect one passage with several grants

In Cyril’s twelfth anathema, once we allow the inference from
crucifixion to suffering again, either clause suffices. Do several
grants from one passage always give us several grounds for an answer?

The Latin creed known as the *Quicumque* describes the Holy Spirit
as proceeding (*sed procedens*). Does “a Patre et Filio” say that
the Spirit proceeds from the Son? The [catalog](../../sources/catalog.json)
reads “from Father and Son” distributively, taking “from” with each
name separately. On that reading the creed grants procession from
the Son directly. In the map `word` names the Son, so
`proceeds(spirit,word)` is itself the **Current ground** for SUPPORTED.

To see what else the editor takes from this clause, open `spirit.html`,
press Tab three times, then Enter. Scroll to `quicumque-spirit`.
**Other editorial mappings** lists `proceeds(spirit,father)` and
`!created(spirit)` in catalog order. The creed also says that the
Spirit proceeds from the Father and denies that the Spirit was
created. Neither claim serves as a premise for the Son’s part in
procession. The list adds no branches or nodes and disappears for
single-grant excerpts. The query uses four nodes and its opposite
three. Press Space to close the source.

Why is `jointson` blocked even though the answer is SUPPORTED?
That rule requires Father and Son to be named together as a joint
origin. A [collective reading](../../sources/13-procession/README.md)
could supply `jointorigin(spirit,father,word)` instead and enable
the inference. Neither reading alone settles the number of principles.

## Jump from Nestorius to Opposite

The reply attributed to Nestorius calls Mary Mother of Christ.
Does his choice of title rule out Mother of God? In `title.html`
we can follow the argument for calling Mary Mother of God under
Query and look for a denial under Opposite.

To jump from Nestorius’s grant to the other panel, open a fresh
`title.html` with focus at the top. Leave both rules open and avoid Home.

```text
Tab Tab Tab Tab Tab Enter Shift+Tab Shift+Tab Shift+Tab Enter
```

The first five Tabs visit Query, Opposite, `title`, `birth`, and the Nestorius
grant. Enter expands the grant. Three presses of Shift+Tab return to the
Opposite link. Enter jumps to the panel and outlines it in blue.

At 320×800 in the tested browser, pressing Home immediately before the
reverse tabs could leave the focused panel off-screen. If you use Home,
let the page finish scrolling before you press Shift+Tab. That also worked
in this browser. The test gives no fixed delay to rely on elsewhere.

## Read the map

In **title.html** the Opposite panel offers no denial of Mary’s
title Mother of God. Why can’t we establish the title either?
At “Reply on impassibility and the Marian title” the editor credits
Nestorius with `god(word)`. The rule `title` also requires the Word’s
human birth from Mary. To apply the rule `birth` we would need
evidence both that Mary bore the child in the flesh and that the
child was the Word. The selected reply supplies neither premise.
The dashed branches show where the argument stops. With neither
sign established, the question remains **OPEN**.

The identification missing from the reply matters to our question
about suffering too. In **passion.html** we pool Cyril’s twelfth
anathema, Leo’s letter to Flavian, and Cyril’s second letter with
all grants and rules available. The [mapping of Cyril’s second letter](../../sources/04-ephesus/case.json)
(`431`) supplies both premises that `passion` requires. “Cyril II,
union and birth” identifies the child with the Word, and “Cyril II,
suffering” supplies the child’s human suffering.

Under `cross` the two sources are alternatives for a single premise.
Either [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm),
Twelve Anathemas, 12, or [Leo28](https://www.newadvent.org/fathers/3604028.htm),
Letter 28 to Flavian, V, opening paragraph, supplies
`crucified(word,human)`. Cyril12 also grants suffering directly.
We can thus finish the argument with a direct grant, with `passion`,
or with `cross`. The choice of witness under `cross` explains why
these three final steps give [four complete proofs](../provenance/README.md)
in this SUPPORTED map.

When does a pooled map show that two speakers disagree? In
**conflict.html** we ask whether there was ever a time when the
Son did not exist. The query takes the negative side. The
[Nicene mapping](../../sources/01-nicaea/case.json) assigns
`!priorabsence(word)` to [325](https://www.papalencyclicals.net/councils/ecum01.htm),
Closing anathemas §2, and the affirmation to [Arius](https://www.newadvent.org/fathers/27021.htm),
Church History I.4, close of letter. **BOTH** tells us that the pool
supports both signs. We can attribute the disagreement to these
two parties because each supplies one sign directly.

How does the map label a denial when only the affirmation follows?
In **trial.html** the reader alone grants `fusion`, so the query
`!fusion` is **OPPOSED**. Each panel evaluates its own signed
formula. **Missing** means that particular sign lacks support,
even when its opposite follows. The opposite panel says TRUNCATED
because the claim itself uses the only node, hiding the reader’s
grant.

A signed denial is a claim we can argue for. Constructively ruling out
every derivation of a claim takes a separate proof. Forward closure
and backward certificate search use the same grants and rules.
[Agda](../../agda/README.md) checks the emitted contexts. The map
emits no certificates.

## Check where the reading matters

Cyril’s twelfth anathema alone gives us grounds for saying that
the Word suffered in the flesh. What entitles us to cite Leo too?
The [catalog](../../sources/catalog.json) entry
[leo-cross](https://la.wikisource.org/wiki/Epistola_ad_Flavianum) transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus”. Its local gloss reads
“And again the Son of God is said to have been crucified and buried.”

Does “is said” commit Leo to the attribution? The
[editorial reading](../../sources/04-ephesus/README.md#god-suffered)
takes it to do so, identifies the Son with the Word, and uses Leo’s
following contrast with divinity to locate the crucifixion in his
humanity. Only crucifixion is granted, leaving `cross` to infer
suffering.

Reading “is said” as mere report would leave the question of
suffering OPEN for Leo alone. Taking the following words about
suffering as a direct assertion too would add a route. The larger
pool stays SUPPORTED either way because Cyril’s first clause
already supplies the answer.

Transcriptions and glosses add no grants. Only local files were
consulted. The edition links are for reference.

To see whose evidence the dialogue cites, begin with both passages
and Cyril’s second letter in a fresh [dialogue](../dialogues/README.md)
with no grants or readings.

```text
use 431 Cyril12 Leo28
A ? God suffered
A read suffering flesh
A ? God suffered
```

“God suffered” is AMBIGUOUS until we specify in what respect.
On the flesh reading the answer is SUPPORTED directly from
Cyril12. That answer tells us nothing about the need for `cross`
in Leo’s argument. To isolate his contribution, try Leo alone
in another fresh session.

```text
use Leo28
A read suffering flesh
A ? God suffered
```

Here SUPPORTED depends on `cross`. Omit the first line and the
same question is OPEN because the reader has chosen a meaning
without supplying any evidence.

## API and bounds

To generate a map from Python, pass `render` an explicit typed
formula and ordered document keys. The first example asks about
Mary’s title with two documents and a local premise. The second
withholds the direct grant of suffering from Cyril’s twelfth anathema.

```python
from pathlib import Path
from casaubon.argument_map import render

page = render("theotokos(mary)", ["431", "1994"], {"god(word)": "trial"}, limit=32)
Path("map.html").write_text(page, encoding="utf-8")
event = "suffered(word,human)"
shorter = render(event, ["Cyril12"], omissions=[("Cyril12", event)])
```

`render` returns a string. The caller’s direct `write_text` can
truncate an existing file on failure. For safe replacement, use
the command line (`CLI`) with an ordinary file for `--output`.

The CLI validates inputs before writing and needs write access to
the output directory. It writes the complete UTF-8 page to a temporary
file there and closes it before replacing the destination. If validation,
writing, closing, or replacement fails, the CLI reports the error on
stderr, exits with status 2, and removes failed temporary output.
A saved map stays intact and a new destination stays absent.

The CLI follows directory links even before `..`. A symbolic link at
the final filename is itself replaced, leaving its target untouched.
The map inherits the temporary file’s permissions. This safeguard
covers ordinary file errors. Recovery after power loss or forced
termination cannot be guaranteed.

As in `Session.context`, you can supply one hypothetical origin
string per canonical signed local grant. The CLI also accepts
`seven` or `none` and repeatable `--local`. Repeated keys count once.
Documents are pooled before inference. For an independent comparison,
generate one file per document.

The keyword-only `omissions` accepts an iterable of
`(document, signed_grant)` tuples. Repeat `--omit DOCUMENT SIGNED_GRANT`
for multiple withdrawals. Each pair must name a selected document and
one of its exact direct grants, including any leading `!`. Repeated pairs
count once. A withdrawal leaves other documents and local grants intact.

The keyword-only `without_rules` takes an iterable of registered names,
for example `render("suffered(word,human)", ["Leo28"], without_rules=["cross"])`.
Repeat `--without-rule NAME` for several rules. Unknown names fail validation
and repeated names count once. Both panels apply all grant and rule
withdrawals together across the pool before imposing the display limit.
Only rules still available to the reader can appear as blocked.

The default limit is 64 nodes **per sign**, adjustable from 1 to 256.
Each occurrence of a claim, document grant, local grant, or rule
counts once, including blocked rules. Attached catalog text costs
no additional nodes.
Expansion is depth first, with documents in selection order, then the local
grant, enabled rules, and finally blocked rules in declaration order. Premises
follow rule order. Each panel reports TRUNCATED only when something was
omitted, possibly inside a rule. The bound applies to displayed occurrences,
leaving the full provenance graph, catalog validation, and verdict unchanged.
Alternatives share a claim without multiplying out proof combinations.
Regenerate after changing inputs.

To check the argument map examples covered by the test suite, run

```sh
python3.12 -B -m unittest tests.test_argument_map
```
