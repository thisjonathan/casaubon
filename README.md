# Casaubon

**Can two speakers agree on a sentence and disagree on what it says?** Try asking whether Christ has one will. The checker first asks what we are counting. The answer then depends on which passages each speaker accepts.

Casaubon is an experiment in typed comparison. The dialogue interpreter tracks a speaker’s sources, readings and commitments. A second experiment looks for the smallest relational structure preserving the patterns shared by several models. The Agda modules give precise statements and proofs for both experiments.

## Choose a reading route

Open the [study and tool directory](docs/studies/README.md) for the full
index, or follow one question from a local transcription to a verdict.

* [What does οὐ ποιηθέντα deny?](docs/studies/README.md#route-1-from-greek-to-a-certificate) Follow a Greek clause through a signed grant to an Agda certificate.
* [Who can prove the title Theotokos?](docs/studies/README.md#route-2-who-can-prove-the-title) Compare two letters, then split the premises between speakers.
* [What does unum principium count?](docs/studies/README.md#route-3-what-does-the-latin-count) Find the different grounds for two matching answers.

## Start with a disagreement

Extract the repo, change into `Casaubon/` and run these commands with Python 3.10 or newer. They need only the standard library. The program runs offline.

```sh
python3 -m casaubon list
python3 -m casaubon run 07
```

In [case 07](sources/07-wills/README.md), the same words receive four different responses.

| Move | Response to “one will” | Reason |
| --- | --- | --- |
| Load Constantinople III | `AMBIGUOUS` | The speaker has yet to choose a sense. |
| A counts natural wills | `OPPOSED` | The text supplies a count of two. |
| B counts personal wills | `OPEN` | The selected clauses supply no such count. |
| B also accepts the 2014 agreement | `SUPPORTED` | This text supplies a count of one on B’s axis. |

To trace an inference back to a passage, compare the two letters in [case 04](sources/04-ephesus/README.md).

```sh
python3 -m casaubon source 431 'theotokos(mary)'
python3 -m casaubon source Nestorius 'theotokos(mary)'
```

Cyril’s premises give a proof in two steps. For the reply the checker identifies a missing premise. A finding of `OPEN` concerns this extract, vocabulary and rule set. It leaves the writer’s views outside that fragment undecided.

For “God suffered,” [compare four readings](sources/04-ephesus/README.md#god-suffered). Try the same claim with Cyril’s twelfth anathema and Leo’s letter. Look for the passage that supplies the claim directly and the proof that goes through crucifixion.

```sh
python3 -m casaubon source Cyril12 'suffered(word,human)'
python3 -m casaubon source Leo28 'suffered(word,human)'
```

## Search the historical catalog

Read the [complete Greek and Latin texts of John](sources/_texts/README.md)
offline with `python3 -m casaubon.library 15:26`. Compare the Westcott–Hort
text and the Clementine Vulgate with the separately attributed catalog excerpts.

Search the [Greek and Latin excerpts](sources/README.md#historical-catalog)
offline, with or without accents. Follow a passage to the signed premises
it helps interpret. Compare the last two commands to see how a premise
in one reading becomes a conclusion in another.

```sh
python3 -m casaubon catalog ομοουσιον
python3 -m casaubon catalog --document 325 --language la
python3 -m casaubon catalog --case 13
python3 -m casaubon source Quicumque 'proceeds(spirit,word)'
python3 -m casaubon source Augustine5 'proceeds(spirit,word)'
```

## Where to go next

| Goal | Start here |
| --- | --- |
| Find a case or document key | [Source index](sources/README.md) · [tested inventory](tests/test_passion_sources.py) of 13 cases and 22 document keys. Run `python3 -m casaubon list` for your checkout. |
| Compare the Latin readings of procession | [John, the Quicumque and Augustine](sources/13-procession/README.md) · run `python3 -m casaubon run 13` |
| Inspect two proofs side by side in a browser | [Offline atlas](docs/atlas/README.md) |
| Try an objection or temporarily adopt someone else’s assumptions | [Dialogue language](docs/dialogues/README.md) · run `python3 dialogue.py` |
| Find which claim in a disputed position actually clashes | [Counterpositions](sources/11-counterpositions/README.md) · run `python3 -m casaubon run 11` |
| Distinguish signed denial from constructive negation | [Gregory on healing](sources/12-gregory/README.md) · run `python3 -m casaubon run 12` |
| Compute the shared patterns of two triads | [Casaubon’s fourth witness](docs/patterns/README.md) · run `python3 -m casaubon explore` |
| Inspect the proof terms and the scope of the checks | [Agda modules](agda/README.md) |
| Add a new source or change an interpretation | [Case format and workflow](sources/README.md#add-a-case) |

## Three operations worth keeping separate

1. **Compare** what two texts already establish. `python3 dialogue.py --common 431 Nestorius` intersects their signed consequences.
2. **Pool** what speakers grant, then draw inferences. [Case 10](sources/10-premises/README.md) produces a proof neither speaker can give alone.
3. **Abstract** over witnesses. A pattern may hold in each system with different witnesses. The relational product retains those choices. A core compresses the result while preserving existence of solutions. In the named fork and chain example, three names require four vertices.

The last operation supplies one precise sense of “universal.” First fix the sorts, relations, names and allowed maps. Within that category, maps into a product correspond to pairs of maps into its factors. Passing to the core retains the common existential conjunctions, generally losing the uniqueness of those maps.

## Verify the checkout

```sh
python3 -m casaubon run all --quiet
python3 -m casaubon check
python3 -m unittest -v
(cd agda && agda --no-libraries All.agda)
```

The first command replays the dialogues and reports the judgment count. The second validates catalog links to direct grants and checks the generated Agda text against the inputs. The final command type-checks the proofs with Agda using built-ins only. Read the [proof boundary](agda/README.md#what-the-check-establishes) before drawing historical conclusions.

With Make installed, `make test` runs the Python checks and `make verify` adds Agda. Run `make dist` to build `dist/Casaubon.zip` from the project files. The archive omits compiler caches and build outputs.
