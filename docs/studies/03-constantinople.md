# Constantinople · Does shared worship settle whether the Spirit is created?

Find **συμπροσκυνούμενον** in the creed from the repository root.

```sh
python3.12 -B -m casaubon catalog --case 03 'συμπροσκυνούμενον'
```

## 381 · Follow the two clauses

The [catalog record constantinople-spirit](../../sources/catalog.json#L79-L94)
attributes the creed to Constantinople I. Its locator is **381 column, Spirit clause**
in [Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/).
The [case notes](../../sources/03-constantinople/README.md#L3-L5) describe the
creed as printed from the acts of Chalcedon. The transcription and editorial
gloss below come from the local catalog. Neither external edition linked in
this guide was consulted.

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**English gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

Read up to the comma, then ask who is named in each clause. Under
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
both answers become direct grants.

- **From whom?** In `proceeds(spirit,father)` the Spirit comes first and
  the source second. Reading “from the Father” as “from the Father alone”
  would add `soleorigin(spirit,father)` and [exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
  The mapping leaves both questions open.
- **Worshipped with whom?** Father and Son appear together here. The
  [one person argument](../../casaubon/corpus.py#L24-L32) in `coworship(spirit)`
  names the Spirit. The other names belong to the meaning of this grant.
  Moving the Son into the first clause would give `proceeds(spirit,word)`,
  a claim the second clause does not supply.

Now check the subject of the denial in [Exposition of the 150, Son](../../sources/03-constantinople/case.json#L8-L14).
The grant is `!created(word)`. Changing `word` to `spirit` changes the question.

## 382 · Locate the denial

The [case notes and reading table](../../sources/03-constantinople/README.md#L3-L13)
distinguish the next synod’s letter to Damasus and the other western bishops
from the creed on the [same source page](https://www.papalencyclicals.net/councils/ecum02.htm).
Canon 1 supplies context. Naming a party there supplies no rule.

For `382` the local locator is [Letter to the western bishops, confession of the Trinity](../../sources/03-constantinople/case.json#L21-L31).
The case reads the Spirit as belonging to the uncreated Trinity. That is an
editorial paraphrase. The catalog supplies no original-language excerpt for
the letter. **The denial is explicit in the mapping** as `!created(spirit)`,
a direct signed grant independent of the counts of essences and hypostases.
The local evidence cannot establish the letter’s exact wording.

## Test each witness alone

Run `python3.12 -B dialogue.py` at the repository root. Paste the block into a
[fresh session](../dialogues/README.md) with no shared documents, commitments
or selected readings. All three speakers are hypothetical. Each `uses` line
selects just that speaker’s document. Comments give the expected judgments.

```text
Creed uses 381
Creed ? proceeds(spirit,father)    # SUPPORTED
Creed ? coworship(spirit)          # SUPPORTED
Creed ? proceeds(spirit,word)      # OPEN
Creed ? soleorigin(spirit,father)  # OPEN
Creed ? created(word)              # OPPOSED
Creed ? created(spirit)            # OPEN
Creed ? !created(spirit)           # OPEN

Letter uses 382
Letter ? coworship(spirit)         # OPEN
Letter ? created(spirit)           # OPPOSED
Letter ? !created(spirit)          # SUPPORTED

Creed&Letter ? created(spirit)     # OPPOSED
Creed ? created(spirit)            # OPEN

# Hypothetical trial with worship as the only premise
Trial + coworship(spirit)          # OPEN
Trial ? created(spirit)            # OPEN
```

**Read the signs together.** With `381` neither sign of `created(spirit)`
follows. With `382` alone the denial follows and the affirmation does not.
The letter’s own worship question stays open. Each `OPEN` concerns only
the selected fragment, commitments and rules. It tells us nothing about
whether the council tolerated belief in a created Spirit.

**Test a stronger reading.** A reader might reason that anyone worshipped
with Father and Son must be uncreated. The `+` line reports the empty
context before adding worship. If the proposed inference were available,
the last question would be `OPPOSED`. It stays `OPEN` because the
[rules](../../casaubon/corpus.py#L65-L105) supply no such inference.

**Compare the contexts.** The pooled question borrows both sets of grants
for one turn. The next question shows that Creed keeps only `381`.
By contrast, `python3.12 -B dialogue.py --common 381 382` intersects the
separate closures. Only `sameessence(word,father)` is common to both.

## Check the canonical change

Run `python3.12 -B -m casaubon run 03` for the [original nine judgments](../../sources/03-constantinople/dialogue.txt).
There `use 381` makes the creed shared and `A uses 382` adds the letter
for A. To isolate the change, keep just lines 2, 4, 9 and 10 in a fresh
session. The same question moves from `OPEN` to `OPPOSED`.

In the emitted certificates, [answer 16](../../agda/Sessions.agda#L248-L258)
rules out derivations of both signs. [Answer 20](../../agda/Sessions.agda#L321-L332)
derives the denial from `382` and separately maps any derivation of the
affirmation to the empty type. That second obligation is constructive
negation of derivability. The signed denial alone cannot discharge it.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The extended dialogue above runs in Python. The historical reading remains
an editorial choice.
