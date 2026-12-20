# Casaubon

**When a theologian says “one,” what is being counted?** At Alexandria
in 362, speakers could defend both one and three *hypostases*. In one
usage the word named an essence. In the other it named a personal
subsistence. The [Alexandrian exchange](docs/studies/02-hypostasis.md)
turns on the speakers explaining what they mean.

Casaubon uses a **type system for reading theological arguments**. When a
writer uses a term without defining it, what would each reading commit
them to? An executable dialogue makes those readings explicit. The type
system checks what kind of thing each predicate can describe. A proof
shows what follows from the chosen premises. Which reading the passage
warrants remains a historical question.

The same dispute raises three questions. **A typed language** separates
what “one” could count. **A calculus of disagreement** distinguishes
[what two speakers share from what they can prove together](docs/studies/10-premises.md).
**The mathematics of historical evidence** asks [which witnesses would
still distinguish the readings if an editor withheld a premise](docs/research/observations.md).

| A way in | Where it leads |
| --- | --- |
| [The type system](docs/language.md) | Hypostasis, nature, will and suffering. Why does “one nature” have three readings? |
| [A history of the questions](docs/history.md) | Thirteen studies from Nicaea to Cairo, with two constructed dialogues outside the chronology. |
| [The research guides](docs/README.md) | A directory by question, from finding a Greek phrase to tracing its proof. |
| [The Python package](casaubon/README.md) | The objects and modules behind the examples, starting with a typed claim. |

[Studies by question](docs/studies/README.md) · [Source index](sources/README.md) · [Agda proofs](agda/README.md) · [Changelog](CHANGELOG.md)

## Selected studies

[When is a verdict enough to share?](docs/research/theory.md) connects
closure, observation and interpretation. The same theorem explains
why pooling whole documents adds no new signs and why the result can
fail after adding a rule invisible on every document in isolation.

[What is restored in the universal return?](docs/studies/14-restoration.md)
is an exploratory fourteenth study. It compares three translated
passages with a constructed position outside the registered dialogues.

Across all 22 fragments, [which witnesses distinguish the readings?](docs/research/witnesses.md)
Two documents suffice to distinguish every pair of meanings of the same
phrase. Five are needed if the selection must survive a single loss.
The [research series](docs/research/README.md) examines how such results
depend on the choice of evidence.

| Study | Finding | From text to proof |
| --- | --- | --- |
| [Nicaea and Arius](docs/studies/01-nicaea.md) | A proposition in Arius’s letter reappears under condemnation. A word search alone cannot establish who endorses it. | [What does οὐ ποιηθέντα deny?](docs/studies/README.md#route-1-from-greek-to-a-certificate) |
| [Ephesus](docs/studies/04-ephesus.md) | Cyril can deny that Mary gave divinity its beginning while calling her *Theotokos*. The inference depends on whom she bore. | [Who can prove the title?](docs/studies/README.md#route-2-who-can-prove-the-title) |
| [John, the Quicumque and Augustine](docs/studies/13-procession.md) | Two accounts support procession from Father and Son. Only one of the two readings rules out two principles. | [What does *unum principium* count?](docs/studies/README.md#route-3-what-does-the-latin-count) |

## One question, four answers

In the [study of Constantinople III and Cairo](docs/studies/07-wills.md),
“one will” can count natural faculties or the will of the acting subject.
In the [wills dialogue](sources/07-wills/dialogue.txt), A and B begin with
the same [council clauses](sources/07-wills/README.md). A changes the
meaning of the question. B then holds a different meaning fixed while
adding a second document. The two moves have different effects.

| Evidence and reading | Response to “one will” | Reason |
| --- | --- | --- |
| Constantinople III, sense unspecified | `AMBIGUOUS` | The question admits more than one count. |
| A counts natural wills | `OPPOSED` | The text supplies a count of two. |
| B counts personal wills | `OPEN` | The selected clauses supply no such count. |
| B also accepts the 2014 agreement | `SUPPORTED` | The additional text supplies a count of one on B’s axis. |

The distinction matters for historical attribution. A finding of `OPEN`
concerns the selected passages, vocabulary and rules. It leaves the
writer’s views outside that fragment undecided.

The first command compares the two meanings against the documents
separately. The second replays how the speakers choose a reading and add evidence.
Both run offline with Python 3.10 or later.

```sh
python3 -m casaubon.readings 'one will' 681 2014
python3 -m casaubon run 07
```

## Agreement and its grounds

The [Ephesus study](docs/studies/04-ephesus.md) illustrates a different
difficulty. In the reading of Cyril’s second letter, the child Mary bore
is identified with the Word. The model can therefore attribute human birth
to the Word and derive the title *Theotokos*. In the reply attributed to
Nestorius, the inference stops at the premise `born(word,mary,human)`.

Agreement can also conceal a difference in reasoning. For the claim that
the Word suffered in the flesh, [Cyril’s twelfth anathema and Leo’s letter](sources/04-ephesus/README.md#god-suffered)
give the same answer. The Cyril mapping supplies the claim directly. The
Leo mapping supplies crucifixion in the flesh, from which the rule named
`cross` derives suffering.

## Three ways to compare

* **Common consequences.** A comparison of two documents retains the signed
  conclusions that each supports independently.
* **Pooled premises.** In the [constructed dialogue on the title](docs/studies/10-premises.md),
  the speakers supply different parts of an argument. Together they can
  derive a conclusion that neither reaches alone.
* **Shared patterns.** A relation can hold in two models with different
  witnesses. The [fork and chain experiment](docs/patterns/README.md) studies
  how far a product can be compressed while preserving the existence of
  solutions. In one alignment, three names require four vertices.

The last operation supplies one precise sense of “universal.” For fixed
sorts, relations, names and allowed maps, maps into a product correspond
to pairs of maps into its factors. Passing to the core preserves common
existential conjunctions but can lose uniqueness of the maps.

## Evidence and reproducibility

The [historical catalog](sources/README.md#historical-catalog) links Greek
and Latin excerpts to editorial glosses and signed premises.
[Gregory, Athanasius and Eusebius](sources/_texts/first1k/README.md)
can be read alongside the [Greek and Latin texts of John](sources/_texts/README.md)
offline. The Westcott–Hort text and the Clementine Vulgate have
their own provenance, distinct from the editions cited by individual
catalog entries.

The following commands run offline from the repository root with Python
3.10 or newer and the standard library. The [tested inventory](tests/test_passion_sources.py)
covers 13 cases and 22 document keys.

### The wills dialogue and the two letters

```sh
python3 -m casaubon list
python3 -m casaubon run 07
python3 -m casaubon source 431 'theotokos(mary)'
python3 -m casaubon source Nestorius 'theotokos(mary)'
python3 dialogue.py --common 431 Nestorius
python3 -m casaubon source Cyril12 'suffered(word,human)'
python3 -m casaubon source Leo28 'suffered(word,human)'
```

### Greek and Latin witnesses

```sh
python3 -m casaubon.library 15:26
python3 -m casaubon catalog ομοουσιον
python3 -m casaubon catalog --document 325 --language la
python3 -m casaubon catalog --case 13
python3 -m casaubon source Quicumque 'proceeds(spirit,word)'
python3 -m casaubon source Augustine5 'proceeds(spirit,word)'
```

### Further investigations

| Question | Evidence or tool |
| --- | --- |
| Which premise is responsible for a conflict? | [Counterpositions](docs/studies/11-counterpositions.md) · `python3 -m casaubon run 11` |
| What can a signed denial establish? | [Gregory on healing](docs/studies/12-gregory.md) · `python3 -m casaubon run 12` |
| How do different readings of procession compare? | [Case 13 source notes](sources/13-procession/README.md) · `python3 -m casaubon run 13` |
| How can two proofs be inspected together? | [Offline atlas](docs/atlas/README.md) |
| How does an objection change the available premises? | [Dialogue language](docs/dialogues/README.md) · `python3 dialogue.py` |
| Which patterns survive a change of witnesses? | [Casaubon’s fourth witness](docs/patterns/README.md) · `python3 -m casaubon explore` |
| Where are sources and interpretations defined? | [Case format and workflow](sources/README.md#add-a-case) |

### Verification

```sh
python3 -m casaubon run all --quiet
python3 -m casaubon check
python3 -m unittest -v
(cd agda && agda --no-libraries All.agda)
```

The first command replays the dialogues and reports the judgment count.
The second validates catalog links to direct grants and checks generated
Agda text against its inputs. The final command type-checks the proofs
using Agda built-ins. The [proof boundary](agda/README.md#what-the-check-establishes)
describes which claims the certificates cover.

With Make installed, `make test` runs the Python checks and `make verify`
adds Agda. The `make dist` target builds `dist/Casaubon.zip` with the
studies, proof notes, sources and executable examples.
