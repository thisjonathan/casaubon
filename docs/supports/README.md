# On what grounds do Cyril and Leo say that the Word suffered in the flesh?

In Leo’s letter the Son of God “is said to have been crucified and
buried.” Can we cite Leo for the claim that the Son suffered? On
the reading adopted here, we take *is said* to express Leo’s own
view and infer suffering from crucifixion. In his twelfth anathema,
Cyril of Alexandria asks his readers to confess that the Word of God
suffered in the flesh and was crucified in the flesh. We take Cyril’s
Word and Leo’s Son to name the same person. Even a reader who disputes
the inference can cite Cyril for suffering.

How much evidence should we cite before we know which inference a
reader will dispute? A third text, Cyril’s second letter to Nestorius,
gives us an argument for suffering that turns on the identity of
Mary’s child. Together Cyril’s letter and Leo’s can meet objections
that neither can answer alone. Once we see why, we can ask how much
of each text we need to keep, down to the choice between two verbs
in a single passage.

In [Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
the qualification σαρκὶ occurs twice, once with παθόντα and again with
ἐσταυρωμένον. The local Greek record glosses the object of the confession
as “The Word of God having suffered in flesh and been crucified in
flesh.” The editor takes the confession as given and reads both
events as things the Word underwent in his humanity. That gives us
two starting claims, called **grants**.
In the formulas below, `word` names the Son and `human` specifies
in what respect the claim holds.

The [Latin text](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
of Leo’s *Letter 28 to Flavian*, V, opening paragraph, appears in the
catalog as “Et rursum Filius Dei crucifixus dicitur ac sepultus”.
The local gloss reads “And again the Son of God is said to have been
crucified and buried.” The [case notes](../../sources/04-ephesus/README.md#god-suffered)
take *dicitur* to authorize the attribution to the Son. The Latin
quoted here leaves unstated what Cyril specifies twice. To locate
the crucifixion in the flesh, the editor relies on Leo’s contrast
with divinity as described in the notes.
On this reading Leo’s language of suffering tells us in what respect
the Son was crucified. We do not count it as a separate assertion
that he suffered. Burial has no predicate in this vocabulary.

| Passage | Direct grants in the [mapping](../../sources/04-ephesus/case.json) | Did the Word suffer in the flesh? |
| --- | --- | --- |
| [cyril-cross](../../sources/catalog.json#L125-L140) · [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve Anathemas, 12 | `suffered(word,human)` and `crucified(word,human)` | SUPPORTED directly and by `cross` |
| [leo-cross](../../sources/catalog.json#L141-L155) · [Leo28](https://www.newadvent.org/fathers/3604028.htm), Letter 28 to Flavian, V, opening paragraph | `crucified(word,human)` | SUPPORTED only by `cross` |

The [rule `cross`](../../casaubon/corpus.py#L70-L73)
takes crucifixion in the flesh to entail suffering in that same respect.
We could strike Cyril’s first grant and still argue exactly as we do
from Leo. But [withholding the rule](../sensitivity/README.md) leaves
Cyril’s direct testimony intact and Leo’s answer `OPEN`. We still have
Leo’s testimony to crucifixion, but in this fragment we can establish
neither suffering in the flesh nor its denial. These are the two
**signs** we track separately.

If we read *dicitur* as a report of what others say, Leo loses his
only grant even with `cross` available. We could miss the effect of
that choice if we pooled the two texts, since Cyril would still
settle the question. When we ask what each establishes independently,
we see that we can no longer cite both for suffering. Counting
Leo’s language of suffering as a direct assertion instead would give
him a second proof without adding another document.

Leo’s letter is a later comparison, separate from the proceedings at
Ephesus. Only the local catalog, mappings, and notes were consulted.
The linked editions and translations are references.

## Which documents suffice for each sign?

In Cyril’s [second letter](../studies/04-ephesus.md) we need two
passages to establish that the Word suffered. In the mapping for
[`431`](https://www.papalencyclicals.net/councils/ecum03.htm),
“Cyril II, suffering” grants the human suffering of Mary’s child,
`suffered(child,human)`. “Cyril II, union
and birth” identifies that child with the Word, `sameperson(child,word)`.
Together they allow the rule `passion` to change the name of the sufferer
while preserving the human respect. Neither premise depends on a
claim about crucifixion.

With both rules available, we have four proofs of `suffered(word,human)`
but only three documents to cite. Two proofs cite the same anathema
(`Cyril12`), while Cyril’s second letter (`431`) and Leo’s letter
(`Leo28`) supply one proof apiece. Of the eight subsets of these
documents, only the empty set fails to establish the affirmation.

A **minimal support** for a sign is a set of documents that establishes
it and would cease to do so if we removed any member. Here each
document by itself is a minimal support for the affirmation.

Even all three together yield no denial of suffering in the flesh.
Cyril’s second letter denies that the Word suffered in his divinity,
which answers a different question.

The [theorem on pooling whole documents](../research/theory.md#one-theorem-about-all-selections)
explains why we can stop at individual witnesses here. With the
registered grants and rules, every sign established by a pool already
follows from one of its members. The only document that supplies
the child’s suffering supplies the other premise of `passion` too.
The theorem assumes a fixed reading and fixed rules. It cannot tell
us which proof would survive a change in the reading of *dicitur*.

## When do two letters suffice where neither alone will do?

A reader accepts the grants but may reject either `cross` or
`passion`, one at a time. As in the [Ephesus study](../studies/04-ephesus.md),
we vary which inferences the reader permits. Each choice of rules
defines a trial. We have to choose our texts before we hear the
objection, so **the documents stay fixed while the proof may change.**

If we want the **smallest** selection that succeeds in both trials,
we need only the twelfth anathema. Cyril’s direct confession would
stand even if the reader rejected both rules.

Suppose instead that we cite the two letters. A reader who rejects `cross`
can still follow Cyril from the suffering of Mary’s child to the
suffering of the Word by `passion`. A reader who rejects `passion` can
follow Leo from crucifixion to suffering by `cross`. Each letter
answers the objection that defeats the other.

That makes the pair **minimal**. We cannot drop either letter and
still answer both readers. We could reduce the number of documents
only by replacing the letters with the anathema. *Smallest* asks how
few documents we need if we can choose freely. *Minimal* asks whether
we can spare anything in the set we have chosen.

The pair protects against one objection at a time. If the reader rejects
both rules, the letters leave the question `OPEN` in this fragment. Even a
single objection to `passion` defeats the pair if *dicitur* merely
reports what others say. On that reading the anathema is the only
minimal support among the three that survives either objection.

To find both minimal sets on the original reading, we can choose a
witness for each trial and put the choices together. Choosing the
anathema twice gives us one document. Choosing a letter each time
gives us the pair. Any mixed choice leaves the letter dispensable.

The same method works for any finite number of trials on a finite
collection. We choose one minimal support for the same sign in each
trial and take their union. It succeeds throughout because adding
documents preserves proofs under each fixed set of rules. Conversely,
every successful pool contains a minimal support for each trial,
hence one such union. Discarding unions that strictly contain another
leaves exactly the minimal supports for all trials together.

## How many witnesses can be indispensable?

Could a third witness become indispensable if we had the whole
collection to choose from? Two more documents bear on the question.
The [mapping of Constantinople II](../../sources/06-one-nature/case.json)
credits `553` with crucifixion in the flesh at Anathema 10. Like Leo,
the council can supply an argument from crucifixion when a reader
rejects `passion`.

The [mapping of Gregory’s Letter 101](../../sources/12-gregory/case.json)
at “Ep. CI, attribution of the passion and the Marian title” puts
Gregory alongside Cyril’s anathema. He supplies suffering directly,
though he offers no second proof from crucifixion. Much depends here
on the wider argument. The [catalog excerpt](../../sources/catalog.json#L175-L190)
speaks only of capacity. [Withholding the attribution of an event](../studies/12-gregory.md#who-suffered)
would remove Gregory from both lists below.

Call a document that proves a sign on its own a *supplier* of that sign.
The [all-selections theorem](../research/theory.md#one-theorem-about-all-selections)
lets us use the lists of individual suppliers if the remaining rules
pass a test in each trial. For every rule there must be a premise
whose suppliers all establish the conclusion. Both trials pass, so
a pool succeeds exactly when it includes at least one supplier for
each trial.

Without `cross`, the suppliers are `431`, `Cyril12`, and `Gregory101`.
Without `passion`, they are `553`, `Cyril12`, `Gregory101`, and `Leo28`.
The two witnesses on both lists suffice individually. Of the three
pairs among the remaining witnesses, only the two containing `431`
cover both trials. Putting Leo beside the council duplicates the
very inference that the first objection removes. Neither trial has
a supplier of the denial.

In any minimal pool each document must be its **only** supplier for
some trial. Otherwise we could drop that document. Since two documents
cannot both be the sole supplier for the same trial, the number of
distinct trials bounds the size of every minimal support under this
test. Losing a passage gives us a reason to consider more trials.

## What if the passage itself is lost?

Suppose we trust both inferences but want to know whether our
selection will still suffice if we lose any one passage. We can
see the difficulty in the three texts by Cyril and Leo. Both clauses of the
anathema belong to “Twelve Anathemas, 12”, so losing that passage
takes the direct testimony and the premise of `cross` together.
In `431` the two premises of `passion` come from different passages,
but losing either breaks the argument. Leo depends on a single passage.
Each of the three documents can therefore lose its proof, yet no one
passage loss affects two documents. With the rules fixed, **every pair
suffices** and no single document does.

If a reader can also withhold one inference, all three documents become
indispensable. When the anathema is lost, only Leo can answer a reader
who withholds `passion`, and only the second letter can answer one who
withholds `cross`. When the anathema survives, its direct assertion
settles the question even if another passage and one inference are lost.
The two letters alone fail if Leo’s passage and the use of `passion`
are lost together. Reading *dicitur* as mere report would defeat even
the full pool in the trial that removes the anathema and `passion`.

Each trial now specifies up to one lost passage and up to one disputed
rule. A loss outside a chosen pool has no effect, so the same trials
apply to every subset and adding documents still preserves proofs.
The earlier bound of two counted only the two rule trials.

## What if an editor keeps only one of Cyril’s two claims?

Losing the anathema costs us both clauses. An editor who accepts the
text may still dispute what we draw from just one of them. Suppose
we keep both rules and allow the editor to withdraw any one grant
from any one of the three documents.

In these three texts the mapping records each grant just once in
its document. Omitting Cyril’s first clause therefore removes his
direct testimony to suffering in the anathema. If two passages in
a document supplied the same grant, omitting one passage would leave
the other available. Withdrawing the grant would remove both occurrences.

An editor who keeps only crucifixion can still infer suffering by
`cross`, while one who keeps only suffering needs no inference.
So against the loss of any one grant **the anathema alone suffices**.
The two letters together also suffice because a change to one leaves
the other intact. We have the same two minimal supports as when a
reader could dispute either rule.

If the reader can also reject one rule in the same trial,
**Cyril’s two texts form the unique minimal pair**. If the editor drops
the anathema’s direct grant of suffering and the reader rejects
`cross`, only the second letter can help. If the editor drops Leo’s
attribution and the reader rejects `passion`, only the anathema
can help.

Why do Cyril’s texts cover every trial? Whenever the anathema loses
its direct assertion, its crucifixion clause remains. Either `cross`
completes that proof or the reader still accepts `passion` and the
second letter supplies both premises. Losing the whole anathema would
make Leo indispensable again without `passion`. Reading *dicitur* as
mere report would defeat that argument while leaving Cyril’s pair
sufficient under individual grant withdrawal.

## What would it take to lose every proof?

So far we have chosen documents to withstand a limited loss. If we
cite all three, which combinations of objections would defeat every
argument for the Word’s suffering in the flesh?

Suppose we read Leo’s *dicitur* as mere report, withhold the inference
`passion`, and omit Cyril’s direct assertion of suffering from our account
of Anathema 12. The Word’s suffering still follows. Cyril’s own
crucifixion clause supplies exactly what we declined to take from Leo.
If instead the whole anathema drops out, that last proof disappears too.
Neither sign then follows in these fragments. Losing support gives us
no evidence for a denial.

There are **six minimal withdrawals at either scale** in the original
pool of `431`, `Cyril12`, and `Leo28`. The count conceals a difference.
At passage scale we must lose the anathema. We can then block Leo’s
argument in two ways, by losing his passage or withholding `cross`.
Each combines with three ways of blocking the second letter, since we
can lose either of its two premises or withhold `passion`. Each of the
six combinations therefore costs three withdrawals.

At grant scale we must give up Cyril’s direct assertion of suffering.
Withholding `cross` still blocks both crucifixion arguments in one move.
Keeping it requires withdrawing **both** attributions of crucifixion.
Combining these alternatives with the same three choices for the
second letter gives three sets of size three and three of size four.
The larger withdrawals are minimal too. Restore either attribution
of crucifixion and the rule we kept can use it. Restoring any other
member likewise restores a proof.

A **cut** removes at least one piece of evidence or one permission
from every proof. The [antichain argument](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
explains how to find all minimal cuts. Each proof contains a minimal
set of requirements, and any such set left intact still suffices.
Choose one loss from each set and combine them, discarding unions
that strictly contain another. We can do this after each step because
further unions preserve inclusion. We must start with all alternatives,
including proofs that draw on different documents.

## When would a reader notice the shorter confession?

Suppose one editor records both clauses of Anathema 12 and another
keeps only crucifixion. Every cut we found at passage scale removes
the whole anathema, leaving the two accounts identical. To see when
the first clause matters, we need to defeat every proof in the shorter
account while sparing a proof in the fuller one. The same withdrawals
must apply to **both**.

With the rules fixed, keeping the anathema also gives the same answer
in both accounts. Its crucifixion clause suffices by `cross`.
An editor who can withdraw individual grants has more freedom. Both
Cyril’s and Leo’s crucifixion grants must go, leaving Cyril’s direct
affirmation of suffering intact. To block the remaining argument in
`431`, the editor can withhold either the identity of the child with
the Word or the child’s suffering. These are the **two minimal ways**
to distinguish the accounts with the rules fixed.

If the reader can also withhold inferences, even whole passages suffice
as units of evidence. Withholding `cross` leaves the anathema in place
while disabling both arguments from crucifixion. The reader can then
withhold `passion` or withdraw either “Cyril II, union and birth” or
“Cyril II, suffering”. Each pair leaves the fuller account `SUPPORTED`
and the shorter one `OPEN`. Withdrawing the anathema as well makes
both answers `OPEN`. A further loss can erase the very difference
that the first two exposed.

### Can the denial of divine suffering survive the comparison?

One of those three pairs costs the reader a qualification central to
Cyril’s argument. In [Cyril’s second letter, §2](../../sources/04-ephesus/README.md),
the child suffers, yet the Word does not suffer in the divine respect.
The [mapping for `431`](../../sources/04-ephesus/case.json#L16-L19)
places both claims in “Cyril II, suffering”. Withdrawing that passage
along with `cross` exposes the difference between the two readings of
Anathema 12 at the price of the only explicit denial of divine suffering
in this pool. Leo’s contrast with divinity could supply a second denial
on a stronger reading. Here it serves only to locate the crucifixion
in the human respect.

To keep the denial in both accounts, we have **two choices** at
passage scale. Withhold `cross` and either withhold `passion` or
withdraw the passage identifying the child with the Word. At grant
scale we can also withdraw the child’s suffering alone. Each of
these three ways to block `passion` combines with withholding `cross`
or removing both crucifixion grants. All **six** minimal withdrawals
therefore spare the denial.

### What if the editors shorten different witnesses?

In [Letter 101, the contrast of flesh and divinity](../../sources/catalog.json#L175),
Gregory’s adjective describes a capacity. Does the letter warrant
attributing an event as well? The left account withholds that stronger
grant from `Gregory101` but keeps both of [Cyril’s participles](../../sources/catalog.json#L125)
in `Cyril12`, Anathema 12. The right accepts Gregory’s attribution and
records only crucifixion from Cyril. Each account pools the two witnesses
and establishes suffering. Yet either account can lose its proof first.

Withdrawing the anathema leaves **only the right** with a proof,
since Cyril’s direct testimony and his crucifixion clause disappear
together. Withdrawing Gregory’s passion passage leaves both accounts
able to infer suffering from Cyril. For **only the left** to succeed,
the reader must also withhold `cross`. If individual grants can go,
the asymmetry disappears. In either direction the reader can remove
the other account’s direct testimony and then withdraw either Cyril’s
crucifixion grant or permission to use `cross`. Neither account supplies
a denial of suffering in the human respect. Here the loss of the last
proof leaves the question `OPEN` within the selected fragment.

The [rule cut criterion](../sensitivity/README.md) applies to evidence
and permissions together. For either sign, look for **a minimal cut
of the right that spares at least one left proof**. Every withdrawal
that leaves only the left with a proof contains such a cut, possibly
empty if the right already lacked a proof. Restoring everything
outside the cut preserves the left proof. Restore any more and a
right proof returns. Exchanging the accounts gives the other direction.
In the shorter confession example every proof in the shorter account
also works in the fuller one, so only the fuller one can succeed alone.

The same reasoning lets us filter the cuts for any further claims
that must survive in both accounts. Each needs one surviving proof
on each side, though the proofs may differ. Restoring inputs down to
a minimal cut preserves them all. This follows from [upward closure under addition](../research/theory.md#constructing-the-classes-without-a-table-of-partners).

### Can the inference outlast the testimony?

Suppose two editors divide [Anathema 12](../../sources/catalog.json#L125-L140)
between them. The left records only suffering in the flesh, the right
only crucifixion in the flesh. Both establish suffering while the reader
accepts `cross`. At passage scale the right needs everything the left
needs **and** permission to infer suffering. Withholding that permission
leaves only the left with a proof. No withdrawal can leave only the right,
since losing the passage would take the premise of the inference with it.

The [two derivations in Agda](../../agda/GrantSupports.agda#L187-L203)
share a document leaf. What happens if the editor can withdraw the grants
separately? The reader can now retract the direct attribution of suffering
without disturbing the argument from crucifixion. In the other direction,
withdrawing the crucifixion grant works just as well as withholding
`cross`. The [registered reading](../../sources/04-ephesus/case.json#L51-L60)
still grants both clauses. The difference lies in what can be lost together.

This is the directional form of the [minimal support criterion](../research/theory.md#constructing-the-classes-without-a-table-of-partners).
For a given sign, **the right can never succeed alone exactly when each
minimal right requirement contains some minimal left requirement**, counting
both evidence and permissions. Keeping any right proof then keeps a left
proof. Conversely, if a right requirement contains no left one, retaining
just those optional inputs alongside the fixed premises witnesses a
right-only proof. This converse assumes independent withdrawals. Requiring
other signs to survive or disappear can rule out that witness, but cannot
make an impossible direction possible.

### When must the other account fall silent?

The [opening clause of §4 in Arius’s letter](../../sources/catalog.json#L18-L31)
and the [second proposition quoted at Nicaea](../../sources/catalog.json#L65-L78)
both speak of the Son’s nonexistence before generation. Whose assertion
is it? The reading of `Arius` isolates the first alternative in his list.
The short excerpt from `325` omits the frame in which the council condemns
the proposition. Treating the quotation as an affirmation would let the
council supply the very claim we are trying to isolate in the letter.

With the condemnation recorded as a denial, omitting Arius’s affirmation
on the right already distinguishes the accounts. The left has evidence
for both signs and the right has only the denial. For the left to give
unopposed support and the right to fall silent, **the closing anathemas
must go**. Withdrawing that passage alone changes `BOTH` and `OPPOSED`
to `SUPPORTED` and `OPEN`. The latter records what the remaining
fragment leaves undecided.

Here filtering the earlier cuts would fail. The empty withdrawal
already distinguished the affirmations, but it left the denial intact.
We must cut **every proof of the selected sign on the right and every
proof of each forbidden sign on either side**. Every successful withdrawal
contains a minimal such cut. Restoring everything outside it preserves
the distinguishing proof and all required proofs. Restoring any more
revives at least one blocked proof.

Whether such a cut leaves a witness standing depends on what can be
withdrawn separately. In `Cyril12` alone, suppose the shorter account
omits suffering and neither account may establish crucifixion. Withholding
`cross` would leave the crucifixion clause intact. Losing the whole
anathema would also cost the fuller account its testimony to suffering.
Only at grant scale can the editor withdraw crucifixion alone and leave
the first clause to speak for itself.

### When does keeping two claims settle the comparison?

Suppose the editors now allow crucifixion to remain in both accounts
and add Cyril’s second letter to each. They agree to retain the identity
of Mary’s child with the Word and the denial of suffering in the divine
nature. Can withdrawing whole passages or withholding `cross` still
expose the difference over Anathema 12?

In [the mapping of the letter](../../sources/04-ephesus/case.json#L4-L23),
retaining the identity commits both editors to keeping “Cyril II, union
and birth”. The denial commits them to §2, “Cyril II, suffering”, which
also attributes human suffering to the child. Together the passages supply both
premises of `passion`. As long as that rule stays fixed, even the
shorter account must conclude that the Word suffered in the flesh.

The result depends on who may speak for the denial. If both editors
also admit [Nestorius’s reply](../../sources/04-ephesus/README.md),
they can keep the denial while withdrawing Cyril’s suffering passage.
They must also withhold `cross`, since the shorter account still
records crucifixion. Those two losses suffice to leave only the fuller
account with a proof. Nestorius supplies no new attribution of human
suffering. His testimony changes which of Cyril’s passages the editors
can afford to lose.

This gives a sufficient test for impossibility. For each sign that
must survive in an account, including the one that distinguishes it,
find the inputs common to all its proofs. All these inputs must stay.
If together they supply an entire proof we need to block, no withdrawal
can work. The converse fails. Two alternative proofs might each need
a different forbidden grant, leaving neither in their intersection.
The bounded search must still decide whether a cut can spare all
the required signs.

## Can Chalcedon supply what Cyril’s letter has lost?

Without “Cyril II, union and birth”, Cyril’s second letter (`431`)
still tells us that Mary’s child suffered. The
[final confession at Chalcedon](../../sources/05-chalcedon/case.json)
(`451`, “Definition, final confession”) identifies that child with the
Word. Together the fragments let us infer by `passion` that the Word
suffered in the flesh. Neither alone now suffices.

Suppose we must choose from the whole collection **before the loss**.
Each trial can cost us at most one passage and at most one inference
(`cross` or `passion`). If we lose the passage on the child’s suffering
and the reader rejects `cross`, knowing who the child is no longer
helps. We need direct testimony to the Word’s suffering. Cyril’s
twelfth anathema and Gregory’s letter form a minimal pair. Either
assertion can be lost, but never both at once.

With just one direct witness we need help only if its passage goes.
**That loss leaves Cyril’s second letter intact.** If the reader
rejects `cross`, the letter supplies both premises of `passion` without
help from Chalcedon. If the reader rejects `passion`, we need the
crucifixion attested by Constantinople II (`553`) or Leo (`Leo28`).
That gives four minimal triples. Each combines Cyril’s second
letter with one direct witness and either the council or Leo.
Reading Leo’s *dicitur* as mere report would remove the two triples
that rely on him while leaving the pair intact.

Chalcedon thus appears in **none of the five minimal sets**. Yet
reducing proofs to document lists too soon would hide how Chalcedon
helps, since `431` alone suffices before the loss. We can keep just
the [minimal passage and rule requirements](../provenance/README.md#which-of-the-four-proofs-can-decide-the-verdict)
because a proof needing a subset of another’s inputs survives whenever
the other does. **Discard proofs that use a withdrawn input before
listing the documents each surviving proof needs.** A pool succeeds
in that trial exactly when it contains one such list. As before,
combine trials by taking unions and discarding strict supersets.

## Reproducing the comparison

The examples use Python from the repository root. The command line
finds minimal sets with all the registered rules in force. The Python
functions also let us ask which sets survive objections and compare
two readings under the same losses.

### Test individual withdrawals in Python

With all three texts by Cyril and Leo available, which should we cite
before we know the reader’s objection? The formula `q` asks whether
the Word suffered in the flesh. By default, `analyze` finds the minimal
sets for `q` and its denial separately with both inferences available.
Here `survive_rules` requires each set to succeed once without `cross`
and once without `passion`. All other rules remain available in each
trial.

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=["431", "Cyril12", "Leo28"], max_checks=8,
            survive_rules=["cross", "passion"])
assert [s["documents"] for s in r["supports"][q]] == [["Cyril12"], ["431", "Leo28"]]
assert r["supports"]["!" + q] == []
assert r["full_status"] == "supported"
```

Each row of `r["supports"][q]` is a separate choice of evidence.
The first gives the shortest citation list. The second tells us what
we need if we cannot cite the anathema. To see why the letters belong
together, follow the two alternatives for `q` in the second row’s
`graph`. Without `cross`, the proof uses both premises from `431`.
Without `passion`, it uses Leo’s grant of crucifixion. Neither proof
has to work in both trials.

The graphs retain all original proofs. The [sensitivity calculation](../../casaubon/sensitivity.py)
checks each graph once. An established sign survives unless some
selected rule occurs in every proof, including steps needed to prove
premises. On completion, `full_status` counts only signs the pool
establishes in every trial. Leo alone goes from `SUPPORTED` to `OPEN`
by this test because every proof needs `cross` and he supplies no denial.

`survive_rules` accepts an iterable of registered rule keys and reports
distinct keys in sorted order. An empty iterable gives the ordinary
report. A bare string or unknown key raises `ValueError`.

Each subset costs one graph build. Four checks find only the anathema
and leave `full_status` null with `truncated` true. Eight exhaust the
search. With withdrawals, `supplier_inclusion=True` alone leaves
`certified` false because stopping at individual documents would miss
the pair.

### Combine a passage loss with an individual rule withdrawal

Can we still rely on the anathema alone if a whole passage can drop
out? Both grants in the anathema share one locator. `survive_passage_loss`
tests the intact selection and the loss of all grants at any one
`(document, locator)`, even where the mapping has no linked catalog
excerpt. The first call keeps all rules. The second also repeats
those trials without each named rule in turn.

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
docs = ["431", "Cyril12", "Leo28"]
options = dict(docs=docs, max_checks=8, survive_passage_loss=True)
alone = analyze(q, **options)
joint = analyze(q, survive_rules=["cross", "passion"], **options)
assert [r["documents"] for r in alone["supports"][q]] == [
    ["431", "Cyril12"], ["431", "Leo28"], ["Cyril12", "Leo28"]
]
assert [r["documents"] for r in joint["supports"][q]] == [docs]
for result in (alone, joint):
    assert result["supports"]["!" + q] == []
    assert result["checked"] == 8 and result["full_status"] == "supported"
```

The report records the switch when enabled (default `False`). Each
subset costs one baseline graph build. In each rule trial
a passage needed for any premise is needed for that inference, but
only a passage needed by every alternative can defeat the conclusion
on its own. The graphs retain all original routes.

Neither supplier audit covers passage loss, so `certified` stays false
when requested. The default search takes 2^k checks for *k* searched
documents, including the empty set. Seven checks here find all three
pairs in the first search and nothing in the second. Both reports
remain truncated with `full_status` null until the eighth check tests
the three documents together.

### Withdraw one editorial grant

Can the second clause of the anathema still do its work if an editor
drops the first? `survive_grant_loss` changes the unit of loss to one
`(document, signed claim)`. The loss covers every direct occurrence
of that claim in the document. Other claims at the same locator, the
same claim in other documents, and independent inferences remain available.

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
options = dict(docs=["431", "Cyril12", "Leo28"], survive_grant_loss=True)
alone = analyze(q, max_checks=3, **options)
joint = analyze(q, survive_rules=["cross", "passion"], max_checks=2,
                max_requirements=11, max_unions=52, **options)
assert [r["documents"] for r in alone["supports"][q]] == [["Cyril12"], ["431", "Leo28"]]
assert [r["documents"] for r in joint["supports"][q]] == [["431", "Cyril12"]]
for result in (alone, joint):
    assert not result["truncated"] and result["full_status"] == "supported"
    assert result["supports"]["!" + q] == []
```

This keyword-only option defaults to `False`. With `survive_grant_loss=True`
the report records the choice and tests zero or one loss with all
rules and again without each named rule separately.
Selecting `survive_passage_loss` too raises `ValueError`.

Grant loss always uses `minimal_requirements` with `unit="grant"`.
Neither supplier audit certifies it. The joint example needs two
baseline graphs (the full pool and the pair), 11 requirement checks,
and 52 candidate unions. Lowering any limit by one gives
`truncated=True` and `full_status=None`.

### Find minimal simultaneous withdrawals

So far we have fixed the possible losses and asked which documents
to keep. `minimal_withdrawals` fixes the documents and asks what we
would have to lose to defeat every proof. Any combination of evidence
losses and named rule omissions is allowed. These trials leave the
registered grants, rules, and dialogue readings unchanged.

```python
from casaubon.supports import minimal_withdrawals

q = "suffered(word,human)"
for unit, budget in [("passage", 9), ("grant", 13)]:
    report = minimal_withdrawals(
        q, docs=["431", "Cyril12", "Leo28"], rules=["cross", "passion"],
        unit=unit, max_requirements=11, max_combinations=budget)
    assert not report["truncated"]
    assert report["families"]["!" + q] is None
    for evidence, rules in report["families"][q]:
        print(unit, len(evidence) + len(rules), evidence, rules)
```

Each sign’s family is ordered by total size, then lexically by the
two sorted tuples. Evidence keys are `(document, locator)` by default
or `(document, signed claim)` for grants. Rule labels occupy the second
tuple. Unlisted rules and any `local` mapping of signed claims to origins
remain fixed. A family of `None` means the sign was absent at baseline.
An empty tuple means it was established and no allowed withdrawal can
defeat it, as when a local grant supplies the sign directly.

Both limits default to 4096 and apply across both signs. After one
graph build, `requirement_checks` counts seeds and premise products
for the two signs and their dependencies. Then `combination_checks`
counts each pairing of a candidate withdrawal with one member of the
next requirement, before removing duplicates and supersets. A product
that would exceed its limit is skipped in full. Lowering either limit
in the example by one gives `truncated=True` and `families=None` for the
whole report. The limits exclude graph construction and comparisons
during minimization. Time and space can grow exponentially.

### Compare two accounts under the same withdrawals

Why didn’t the previous search list the withdrawal of `cross` and
`passion` alone? With both rules gone, Cyril’s direct assertion of
suffering still stands. In an account that omits just that assertion,
the same two losses defeat every proof. The pair distinguishes the
accounts, and we need both losses. Restoring either rule gives the
shorter account a proof from one of the letters.

`distinguishing_withdrawals` first omits one direct grant, a
`(document, signed claim)` in the pool, from the shorter account
alone. At passage scale the order matters. In the fuller account the
anathema alone suffices, so a list of minimal requirements drops the
proof that also needs `cross`. By making the omission before grouping
grants by passage, we retain that proof in the shorter account.
Leo’s reading stays fixed and every subsequent withdrawal applies to
both accounts.

```python
from casaubon.supports import distinguishing_withdrawals

q = "suffered(word,human)"
for unit in ("passage", "grant"):
    for labels in ((), ("cross", "passion")):
        report = distinguishing_withdrawals(
            q, docs=["431", "Cyril12", "Leo28"], omit=("Cyril12", q),
            unit=unit, rules=labels, max_requirements=21, max_combinations=12)
        assert not report["truncated"]
        assert report["families"]["!" + q] == ()
        print(unit, labels, len(report["families"][q]))
        for evidence, rules in report["families"][q]:
            print(evidence, rules)
```

The distinction depends on keeping the anathema while blocking the
inference from crucifixion. With whole passages as our unit, only
permission to withhold `cross` makes that possible. We can then
block the second letter in three ways. At grant scale we can already
remove both crucifixion grants and either premise from the second
letter. Allowing rule withdrawals gives us two ways to block the
crucifixion arguments and three to block the letter, raising the
number of minimal cuts from two to six.

In these comparisons each sign’s family follows the same ordering
as above. `()` means agreement throughout, even if neither side ever
proves the sign. `(((), ()),)` means the accounts already differ
before any common withdrawal. Local premises and unlisted rules stay
fixed. Both limits default to 4096 across both signs and accounts.
Equal requirement families need no cut calculation. The combination
budget counts cut products, excluding tests for surviving proofs.
Either cutoff gives `truncated=True` and `families=None`, leaving
agreement undecided.

### Compare two sets of editorial omissions

If one editor shortens Gregory and the other shortens Cyril, which
account can keep a proof after the other loses it? `compare_withdrawals`
allows each editor a list of direct grants to omit. The lists may
overlap or be empty. Omissions precede minimization so that removing
Cyril’s direct testimony can expose the inference from the same passage.

```python
from casaubon.supports import compare_withdrawals

q = "suffered(word,human)"
for unit in ("passage", "grant"):
    report = compare_withdrawals(
        q, docs=["Cyril12", "Gregory101"], rules=["cross"], unit=unit,
        left_omit=[("Gregory101", q)], right_omit=[("Cyril12", q)],
        max_requirements=8, max_combinations=6)
    assert not report["truncated"]
    for side in ("left_only", "right_only"):
        signs = report["families"][side]
        assert signs["!" + q] == ()
        print(unit, side, len(signs[q]), signs[q])
```

`left_only` names the account that **keeps** the sign. Each direction
has one minimal cut at passage scale and two at grant scale because
the latter lets us separate Cyril’s clauses. Each listed rule and each
evidence key can be withdrawn independently, always from both accounts.

Adding `Leo28` and including `("Leo28", "crucified(word,human)")` in
both omission lists reproduces these families. Keeping Leo’s grant in
both accounts raises the cost of a cut using grants alone to three
losses in each direction, since Leo too supplies the premise of `cross`.
Withholding the rule blocks both suppliers at once. For this last trial
with Leo retained, `max_requirements=12` and `max_combinations=14`
suffice for either scale.

The report sorts and deduplicates each omission list. Both directions
share the same limits and family ordering described above. Identical
relevant omissions share one requirement calculation. The search tries
`left_only` first, query before opposite sign in each direction.
Both limits exclude graph construction, minimization comparisons, and
survivor tests. Growth can be exponential.

### Skip an impossible direction

When the editors divide Cyril’s clauses, every proof by `cross` needs
the passage that supplies the direct testimony. At passage scale this
rules out a right-only proof before we try any withdrawals.

```python
from casaubon.supports import compare_withdrawals

q = "suffered(word,human)"
direct = ("Cyril12", q)
crucified = ("Cyril12", "crucified(word,human)")
for unit, budget in (("passage", 2), ("grant", 3)):
    report = compare_withdrawals(
        q, docs=["Cyril12"], rules=["cross"], unit=unit,
        left_omit=[crucified], right_omit=[direct],
        max_requirements=5, max_combinations=budget)
    assert not report["truncated"]
    assert report["requirement_checks"] == 5
    assert report["combination_checks"] == budget
    print(unit, report["families"])
```

At passage scale the two checks try losing the passage and withholding
`cross`. Only the latter leaves a left proof. Inclusion settles the reverse
direction before any cut products are formed. At grant scale the third
check finds the right-only withdrawal of `direct`. A budget of two there
suppresses **all** families, including both left-only cuts.

The inclusion test uses completed requirements for each sign. With
*m* and *n* minimal requirements it can take up to *m* × *n* subset
comparisons per direction, each examining up to the size of the smaller
set. Neither budget charges for these comparisons or for building the
sets. A saving in cut products therefore need not shorten the run.

### Keep a signed denial in both accounts

To protect the denial of divine suffering, `preserve` requires both
accounts to keep a proof of each listed signed claim. If either lacks
one at the outset, a completed search returns empty families in both
directions.

An empty collection changes nothing. The report records nonempty
requirements as a sorted tuple of distinct typed claims. Their proofs
share the query’s requirement budget and common premises. With
`preserve` alone, only the two query signs generate cuts.

```python
from casaubon.supports import compare_withdrawals

q = "suffered(word,human)"
denial = "!suffered(word,divine)"
for unit in ("passage", "grant"):
    for keep in ((), (denial,)):
        report = compare_withdrawals(
            q, docs=["431", "Cyril12", "Leo28"], right_omit=[("Cyril12", q)],
            rules=["cross", "passion"], unit=unit, preserve=keep,
            max_requirements=23, max_combinations=25)
        assert not report["truncated"]
        print(unit, keep, len(report["families"]["left_only"][q]))

p = "priorabsence(word)"
report = compare_withdrawals(
    p, docs=["325", "Arius"], right_omit=[("Arius", p)], preserve=["!" + p])
assert not report["truncated"]
assert report["families"]["left_only"][p] == (((), ()),)
```

Protecting the denial rules out one of three passage cuts but leaves
all six grant cuts available, since the editor can separate the child’s
suffering from the denial. The Nicene example shows why preserving a
sign leaves the verdict free to vary. Both accounts retain Nicaea’s
denial, yet Arius’s affirmation makes the left answer `BOTH` where the
right answers `OPPOSED` even before a withdrawal.

### Require a sign to be absent from both accounts

What would leave Arius’s affirmation unopposed on the left and the
question open on the right? `absent` requires every proof of the
specified denial to disappear on both sides.

```python
from casaubon.supports import compare_withdrawals

p = "priorabsence(word)"
report = compare_withdrawals(
    p, docs=["Arius", "325"], right_omit=[("Arius", p)], absent=["!" + p],
    max_requirements=3, max_combinations=3)
assert not report["truncated"]
loss = ("325", "Closing anathemas §2")
assert report["families"]["left_only"][p] == (((loss,), ()),)
```

The keyword `absent` accepts an iterable of typed signed claims. A bare
string or an ill-typed claim raises `ValueError`. The report lists distinct
signs in sorted order under `absent` only when the collection is nonempty.
Each constraint concerns just the sign named. A fixed local proof of a
forbidden sign or a request to preserve that same sign leaves no solution.
An empty family then means no distinction meets all the constraints.

The extra claims share the requirement budget. Each cut calculation
counts identical routes only once across losing and forbidden proofs.
The same limits and cutoff conditions apply.

### Keep the identity and the denial together

Does protecting two claims force the very conclusion we hope to
distinguish? Adding Nestorius tests whether the answer depends on
Cyril being the only source of the denial.

```python
from casaubon.supports import compare_withdrawals

q = "suffered(word,human)"
options = dict(right_omit=[("Cyril12", q)], rules=["cross"], unit="passage",
               preserve=["sameperson(child,word)", "!suffered(word,divine)"])
docs = ["431", "Cyril12"]
report = compare_withdrawals(q, docs=docs, max_requirements=19,
                             max_combinations=0, **options)
empty = {q: (), "!" + q: ()}
assert not report["truncated"] and report["combination_checks"] == 0
assert report["families"] == {"left_only": empty, "right_only": empty}

reply = compare_withdrawals(q, docs=docs + ["Nestorius"], **options)
loss = (("431", "Cyril II, suffering"),)
assert reply["families"]["left_only"][q] == ((loss, ("cross",)),)
```

The [mandatory labels](#when-does-keeping-two-claims-settle-the-comparison)
are computed only after both accounts’ requirements are complete.
Their intersections and subset tests cost no cut combinations. With
18 requirement checks the first comparison still truncates. With
Nestorius the denial has two suppliers, so zero combinations no longer
suffice. Even without the reply, changing `unit` to `"grant"` lets the
reader withdraw the child’s suffering separately from the denial.
Making `passion` withdrawable instead lets both passages stand while
the reader withholds both inferences.

### Combine passage requirements across all 22 documents

Can we find the surviving sets without examining every pool?
`passage_requirements` starts with the proofs in the full collection,
filters them for each trial, and combines the surviving document sets.

```python
from casaubon.corpus import DOCS
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=DOCS, survive_passage_loss=True, survive_rules=["cross", "passion"],
            passage_requirements=True, max_checks=6, max_requirements=20, max_unions=442)
assert not r["truncated"] and r["full_status"] == "supported"
assert (r["checked"], r["requirement_checks"], r["union_checks"]) == (6, 20, 442)
assert not r["supports"]["!" + q]
assert [s["documents"] for s in r["supports"][q]] == [
    ["Cyril12", "Gregory101"],
    ["431", "553", "Cyril12"], ["431", "553", "Gregory101"],
    ["431", "Cyril12", "Leo28"], ["431", "Gregory101", "Leo28"],
]
```

The Python switch `passage_requirements` defaults to `False` and takes
effect only with `survive_passage_loss=True`. Three limits cover both
signs together.

* `max_checks` pays for the full searched pool first, then one graph per
  distinct minimal support in size and key order. A support equal to
  the pool reuses its graph, as do supports shared by the signs. The graphs retain
  all baseline proofs, even those redundant for survival.
* `max_requirements` pays for one seed per step and one union per pair
  in each premise product of [`minimal_requirements`](../../casaubon/provenance.py)
  on the graph below the two signs. Here seven positive alternatives
  involve eight passages. Losing any other passage leaves them intact.
* `max_unions` pays for every pair of sets combined across trials,
  starting with the empty set. Here each of three rule settings has
  nine passage settings including no loss. The 442 unions count
  candidates before duplicates and supersets are removed.

The last two bounds each default to 4096 and accept nonnegative integers.
Neither counts the comparisons needed to minimize a family, which can
grow exponentially. If a seed or a whole product exceeds the remaining
budget, the search stops before charging it and returns no rows. If the
graph limit interrupts the final listing, earlier rows remain available.
Either cutoff gives `truncated=True` and `full_status=None`. For example,
441 unions leave the answer unsettled, while five graph builds with
both other limits as shown return the first four supports.

### Bound the search across all 22 documents

With all passages available, the number of rule trials can bound the
size of a minimal support. `trial_inclusion` checks whether individual
suppliers settle each trial separately.

```python
from casaubon.corpus import DOCS
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=DOCS, max_checks=26, survive_rules=["cross", "passion"],
            trial_inclusion=True)
assert r["certified"] and not r["truncated"] and r["checked"] == 26
assert r["full_status"] == "supported" and not r["supports"]["!" + q]
assert [s["documents"] for s in r["supports"][q]] == [
    ["Cyril12"], ["Gregory101"], ["431", "553"], ["431", "Leo28"]
]
```

The switch defaults to `False` and applies only to rule withdrawals
without evidence loss. Each single-document graph supplies all the
trial indexes. For each claim the graph proves, the document
enters a trial’s index unless every proof requires the omitted rule. Each audit
checks [supplier inclusion](#when-do-the-individual-witnesses-settle-the-pool)
using its own index and only the rules still available. If any audit
fails, ordinary enumeration resumes at pairs under the same budget.
For instance, splitting the identity and the child’s suffering between
two documents can make `passion` work only when they are pooled.

When all audits pass, a sign missing suppliers in any trial needs no
further search. For each other sign the search keeps documents supplying
some but not all trials. With *k* searched documents, *t* distinct trials,
and *m* such remaining suppliers for a sign, the empty set and singletons
cost *k* + 1 builds in total. Each sign adds at most the sum of the
binomial coefficients C(*m*, *i*) for sizes 2 through min(*m*, *t*).
Each term counts the ways to choose *i* of those *m* suppliers.
Candidates shared by the signs cost one build. This can still grow
exponentially as the number of trials grows, and fallback can require
all 2^k builds. The indexes can store each singleton consequence up to
*t* times.

Only completion under the audit sets `certified` true. At 24 checks
the first pair has appeared but the search is truncated and
`full_status` remains null. At 26 the last candidate has been checked,
so the verdict covers the whole pool.

### Follow direct grants to excerpts

Can we cite Leo’s phrase itself for suffering? For each match,
`--question` first checks the direct grants linked to the excerpt.
It then asks what follows from all the grants of the mapped document
with the rules available.

```sh
python3.12 -B -m casaubon catalog --phrase 'παθόντα σαρκὶ' --question 'suffered(word,human)'
python3.12 -B -m casaubon catalog --phrase 'crucifixus dicitur' --question 'suffered(word,human)'
```

For Cyril the direct grants already include suffering. For Leo the
change from `OPEN` under `Direct excerpt grants` to `SUPPORTED` under
`Document` might suggest that the proof draws on a second grant.
It uses only the crucifixion grant linked to the phrase we found.
The editor relies on Leo’s subsequent contrast with divinity to place
the crucifixion in the flesh. The rule `cross` supplies the step from
crucifixion to suffering.

The next search uses just the Latin word. The identifiers retrieve
the transcription, local gloss, and editorial reading for each record.

```sh
python3.12 -B -m casaubon catalog 'crucifixus'
python3.12 -B -m casaubon catalog leo-cross
python3.12 -B -m casaubon catalog cyril-cross
```

To trace that premise back to the catalog, add `--excerpts` to the
support search. It adds identifiers and languages to document steps.
Both commands below keep all rules available, so each of the three
documents suffices on its own.

```sh
python3.12 -B -m casaubon.supports 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --max-checks 8
python3.12 -B -m casaubon.supports 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --max-checks 8 --excerpts
```

The Greek record (`grc`) appears twice, once for each grant. The Latin
record (`la`) appears only at the premise of `cross`. Neither inference
carries an excerpt of its own. Both premises of `passion` display
`no linked excerpt` because [catalog coverage](../coverage/README.md)
measures explicit links. The grants still suffice for the inference.

The same links are available with `--excerpts --json` or in Python.

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=["431", "Cyril12", "Leo28"], max_checks=8, excerpts=True)
leo = r["supports"][q][2]["graph"]
assert leo["crucified(word,human)"][0]["excerpts"][0]["id"] == "leo-cross"
assert "excerpts" not in leo[q][0]
```

Each document step gains an `excerpts` list in catalog order, matched by
document key and exact signed grant. Each reference gives `id`, `language`,
`work`, and the catalog `locator`. The step keeps its own document locator and
URL. An empty list means no link. Rule steps omit the field. The option
validates the full local catalog once and leaves the subset budget unchanged.
Without it the original report requires no catalog lookup.

### Check the reading in a dialogue

Each transcript begins in a fresh `python3.12 -B dialogue.py` session
with no documents, local grants, or readings.

```text
use 431 Cyril12 Leo28
A ? God suffered
A read suffering flesh
A ? God suffered
```

Until A specifies the flesh, “God suffered” is `AMBIGUOUS`. The
interpreter keeps one proof per sign, so the `SUPPORTED` answer shows
only the direct grant from `Cyril12`. The reduced transcript isolates
Leo’s proof.

```text
use Leo28
A read suffering flesh
A ? God suffered
```

The answer stays `SUPPORTED` through `cross`. Removing the document leaves
the resolved question `OPEN` within this fragment.

A joint question pools the speakers’ premises before inference.
The support search likewise pools the grants of each subset of
documents. The [`--common` comparison](../dialogues/README.md#choosing-the-documents)
keeps only the signs that each document establishes on its own.

### Opposing evidence and JSON

On our reading of his letter, Arius affirms that the Son did not
exist before he was begotten. Nicaea condemns that claim. Neither
sign is common to both documents. Do we need both witnesses to
establish either sign, or only to show the disagreement?

```sh
python3.12 -B -m casaubon.supports '!priorabsence(word)' \
  --doc Arius --doc 325 --max-checks 4 --json
```

Under `supports`, the queried sign comes first. Here the denial
`!priorabsence(word)` needs only [325](https://www.papalencyclicals.net/councils/ecum01.htm),
Closing anathemas §2. The affirmation needs only
[Arius](https://www.newadvent.org/fathers/27021.htm), Church History I.4,
close of letter. On this reading, **only the verdict BOTH requires
the pair.**

Arius also places the Son before the ages. The [Nicene mapping](../../sources/01-nicaea/case.json)
leaves open how that priority relates to generation. If we took
existence before the ages to deny prior absence, Arius alone would
yield BOTH.

A signed denial is evidence against a claim. It gives no constructive
proof that the claim cannot be derived. Forward closure and backward
certificate search share grants and rules. [Agda](../../agda/README.md#what-the-check-establishes)
checks proofs in the emitted contexts. The support searches emit no
certificates.

The Python API returns the same report as the JSON output. We can
follow the first row for the denial to its locator.

```python
from casaubon.supports import analyze

q = "!priorabsence(word)"
r = analyze(q, docs=["Arius", "325"], max_checks=4)
assert r["full_status"] == "both"
assert [s["documents"] for s in r["supports"][q]] == [["325"]]
assert r["supports"][q][0]["graph"][q][0]["locator"] == "Closing anathemas §2"
```

Each row under a signed formula gives one minimal document set and
its [provenance graph](../provenance/README.md). The steps under a
sign are alternatives. A document step ends at its locator and URL
in the mapping. A [rule](../../casaubon/corpus.py) requires a proof
of every premise in order. The graph stores the alternatives for a
shared premise once, without expanding every combination into a tree.
The text report prints premises first.

### Bounds and completeness

The command takes a typed formula, one or more `--doc` options, and a
positive integer `--max-checks`. Each case-sensitive key selects one
whole document. The search sorts the distinct keys and accepts no
aliases, local grants, or implicit readings. Invalid command-line input
exits with code 2. The Python API also accepts `docs=[]` for the empty
baseline alone.

In Python, `relevant_only`, `excerpts`, `supplier_inclusion`, and `trial_inclusion` default
to `False` and accept only booleans. A string such as `"false"` or an integer
such as `0` raises `ValueError` before the search or catalog lookup begins.
The API validates the switches in the order listed.
On the command line, omitting a switch leaves that option off.

Ordinary enumeration visits subsets by size, then lexicographically.
For each sign the search skips any result containing an earlier support.
Every successful proper subset contains a minimal support already
visited, so even at cutoff each reported set has nothing dispensable.

Completeness costs one check per subset, 2^n for n distinct keys.
Time and output can grow exponentially. At limit 2 the Nicene search
has checked only the empty set and `325`, so `truncated` is true and
`full_status` null. The third check finds Arius’s affirmation. Only
the fourth completes the search and reports the verdict for the pool.

### Which documents can a proof use?

Leo’s case shows why searching only for direct answers would lose
evidence. His grant of crucifixion matters because it supplies a premise
of `cross`. Conversely, a shared numeral can conceal a change of subject.
In the [Florence mapping](../../sources/09-florence/case.json), `1439`
(*Laetentur caeli*, procession) counts one principle of the Spirit’s
procession. The [Cairo mapping](../../sources/07-wills/case.json) of
`2014` (§8) counts one personal will. Only a different exact count
**of personal wills** could yield a denial by the count rules.
Neither of Florence’s grants bears on either sign of this question.

The default search spends its first two checks on the empty set and
Florence, leaving the verdict unknown. `--relevant-only` asks which
documents could contribute to a proof. It can spend the second check
on Cairo and finish.

```sh
python3.12 -B -m casaubon.supports 'count(personalwills,one)' \
  --doc 1439 --doc 2014 --max-checks 2 --relevant-only
python3.12 -B -m casaubon.supports 'count(personalwills,one)' \
  --doc 1439 --doc 2014 --max-checks 2 --relevant-only --json
```

The requested `Pool` still determines the verdict. The text separates
`Searched` from `Excluded`. JSON and Python keep `documents` and add
the two lists below only when filtering.

```python
from casaubon.supports import analyze

q = "count(personalwills,one)"
r = analyze(q, docs=["1439", "2014"], max_checks=2, relevant_only=True)
assert r["documents"] == ["1439", "2014"]
assert r["searched_documents"] == ["2014"]
assert r["excluded_documents"] == ["1439"]
assert r["checked"] == 2 and not r["truncated"]
assert r["full_status"] == "supported"
assert [row["documents"] for row in r["supports"][q]] == [["2014"]]
```

Starting from both signs, the search follows every rule backwards
through all its premises, recursively. It keeps a document if any
direct grant occurs among the signs reached, even if a companion
premise is missing. Every document leaf of every proof must occur
along such a path. Removing excluded documents from any subset therefore
preserves every proof of either sign, so no minimal support can contain
an excluded key. This argument also covers proofs whose premises come
from different documents, independently of the pooling theorem above.

With *k* retained keys the filter alone takes 2^k checks to finish,
including one if all keys drop out. Both Nicene witnesses survive the filter, as do
Cyril and Leo for suffering. When every key survives, the exponential
bound and the cutoff are unchanged.

### When do the individual witnesses settle the pool?

Cyril and Nestorius both supply a premise of the argument for Mary’s
title, the divinity of the Word. Does their combination add anything?
In the [Ephesus mapping](../../sources/04-ephesus/case.json), Cyril’s
“union and birth” also supplies the identity of Mary’s child with the
Word and the child’s human birth. Through `birth` and `title`, Cyril
alone therefore establishes `theotokos(mary)`. The reply’s preference
for *Christotokos* supplies no denial of the other title. Reading that
preference as an explicit denial would change the pooled verdict from
`SUPPORTED` to `BOTH`. The search keeps the mapping fixed.

```sh
python3.12 -B -m casaubon.supports 'theotokos(mary)' \
  --doc 431 --doc Nestorius --max-checks 3 --relevant-only --supplier-inclusion
```

Both letters are relevant. Three checks cover the empty set and each
letter alone. Can a pair prove something new? `--supplier-inclusion`
tests whether those three graphs already settle that question for
every sign. Without it the verdict remains unknown at this limit.

The [all-selections theorem](../research/theory.md#one-theorem-about-all-selections)
assumes fixed grants and positive Horn rules. Each rule lets us add a
conclusion once we have all its premises. An explicit denial counts
as a sign in its own right. After checking that the empty set proves
nothing, the search lists the documents that supply each sign on
their own, directly or by inference.

For every rule we need one premise whose suppliers all prove the
conclusion. A premise with no suppliers qualifies too. To see why
this works, combine the lists of consequences of any selection of
documents. If all the premises of a rule appear, the document that
supplied the chosen premise already supplied the conclusion. No rule
can add anything. And since pooling preserves each individual proof,
the combined list gives exactly the pooled conclusions, even when
the pool offers further proofs.

With `supplier_inclusion=True` in Python or `--supplier-inclusion --json`,
`certified` is true when the argument saves checking larger sets.
The text says “Completeness certified by supplier inclusion.”
For *k* searched documents that takes *k* + 1 graphs, here 3, so
`truncated` is false and `full_status` is `"supported"`. With zero or
one document there are no pairs to skip and `certified` stays false.
Omitting the option leaves the field out.

Only graph builds count toward the limit. The audit stores one entry
per document and signed consequence in the individual graphs. It tests
at most one inclusion per premise occurrence, inspecting up to *k*
suppliers each time. For the two letters that means 18 entries and
at most 68 comparisons across 61 rules, with no additional graphs.
The search skips the index when there are no pairs to save or the
budget cannot reach every singleton. It releases the index if the audit fails.

How much work does the audit save for the whole collection? Of the
22 documents, these nine survive the filter for Mary’s title.

```sh
python3.12 -B -m casaubon.supports 'theotokos(mary)' \
  --doc 1994 --doc 325 --doc 381 --doc 431 --doc 451 --doc 553 \
  --doc 681 --doc Gregory101 --doc Nestorius \
  --relevant-only --supplier-inclusion --max-checks 10 --json
```

With 107 supplier entries, ten checks settle what exhaustive search
settles in 512. Each of `1994`, `431`, `451`, `553`, `681`, and `Gregory101`
establishes the title alone and no selection establishes its denial.
The six supports differ in their grounds. Where `431` depends on
`title`, `1994` and `553` each supply the title directly as well.
The graphs retain both routes within each of those two documents.

At nine checks the same six supports have already appeared, but the
search has yet to visit Nestorius. Until it does, the list could grow
on either side, so `truncated` is true and `full_status` is null.

Even a complete list of individual verdicts can leave a pooled
question unsettled. If the audit fails, enumeration continues with pairs under
the original limit, reusing all earlier work. For example, suppose
one hypothetical document supplies only the child’s birth and another
supplies identity and divinity. Neither alone proves the Word’s birth,
so neither premise of `birth` passes the inclusion test. Three checks
leave the verdict unknown. The fourth finds the pair as a minimal
support for the title. In general the fallback can still take 2^k checks.

The tests in `python3.12 -B -m unittest tests.test_supports` compare
the results with independent forward closure. They include a hypothetical
split of the two premises of `passion` across documents.
