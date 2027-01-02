# Regenerating the Agda pair

In the closing anathemas of Nicaea we read a claim about the Son,
πρὶν γεννηθῆναι οὐκ ἦν. The
[catalog entry for the second reported proposition](../../sources/catalog.json#L64-L78)
glosses it as “Before he was begotten he was not.” Only the accompanying
note tells us that the council condemns the claim. The excerpt omits
the words that frame the quotation.

**Could the two generated Agda files agree with each other and with the
editor’s records even if the editor mistook the quoted voice for the council’s
own?** They could, because both files start from the editor’s account of who
endorses the claim.

We can see where that decision enters by following the council’s denial from
the catalog into a dialogue about Arius’s letter. One file tells us what a
reader may infer from accepting the creed. The other shows how those inferences
justify the answer to a particular question.

## Where does the denial enter?

At the [opening of §4 of Arius’s letter to Eusebius](../../sources/catalog.json#L17-L31),
the editor takes the first of several alternatives, begetting, as the
point of comparison. The [case notes](../../sources/01-nicaea/README.md)
identify Arius as speaking for himself here, at the close of the letter
preserved in Theodoret’s *Church History* I.4. Arius **affirms** an
absence. The negative force of οὐκ already belongs to the proposition
`priorabsence(word)`.

The [mapping of the two passages](../../sources/01-nicaea/case.json#L14-L28)
therefore gives `Arius` that proposition and `325`, Closing anathemas §2,
its denial, `!priorabsence(word)`. The exclamation mark records the
council’s rejection of the claim. As the [study of the two voices](../studies/01-nicaea.md#the-voice-in-the-anathema)
explains, knowing that the bishops quoted it would still leave open
whether they approved.

The [catalog check](../../casaubon/catalog.py#L55-L70) requires the
document mapping to grant each signed claim in the catalog directly.
If we change only the Nicene catalog entry to an affirmation, the check
fails. If we also change the mapping, the check passes. How would we
recognize the resulting agreement with Arius in the dialogue?

## What survives regeneration?

In the [exchange between two invented readers](../../sources/01-nicaea/dialogue.txt#L3-L11),
Reader accepts only the letter and Defender only the creed. With the
original mapping, Reader gets `SUPPORTED` on the question of prior
absence at line 8 and Defender gets `OPPOSED` at line 9. When they pool
their evidence at line 11, the answer is `BOTH`. If we keep only the
conclusions each can reach independently, neither sign survives.
[Exchanging the two attributions](../research/attribution.md) would
leave the pooled verdict and the shared conclusions unchanged. The
individual verdict at line 9 tells us something more. Since Defender
accepts only the creed, we can trace the denial back to Nicaea.

[Councils.agda](../../agda/Councils.agda#L95-L100) gives anyone who
accepts the creed a step called `from-325-5` to prove the denial.
In `Sessions.agda`, [Defender’s certificate for line 9](../../agda/Sessions.agda#L57-L66)
uses that step in `proof-4`. The other half of the answer, `absent-3`,
explains why the verdict is `OPPOSED` rather than `BOTH`. Defender has
neither Arius’s letter nor a local assumption of the claim. Those are
the only two ways to establish the affirmation here, so a proof of it
under Defender’s grants would lead to an impossibility (the empty type
`⊥`). In the [pooled certificate for line 11](../../agda/Sessions.agda#L78-L91),
the letter supplies the affirmation through `from-Arius-2` alongside
the council’s denial.

Suppose now that we record the quotation as assent in both the catalog
and the mapping. In `Councils.agda`, `from-325-5` would supply an
affirmation. In `Sessions.agda`, Defender and the pool would both get
`SUPPORTED`. This is why we **regenerate the files together**. The
old certificate for line 9 would still use that very step to prove
the denial.

The [interpreter](../../casaubon/dialogue.py#L112-L146) works forward
from the grants until nothing new follows. The
[certificate generator](../../casaubon/certify.py#L240-L321) works
backward from both signs and rejects a verdict that disagrees with the
interpreter’s. Both use the same premises and rules, so both would
inherit the same mistake about who speaks in the creed.

Agda checks the proofs against the grants and questions **as emitted**.
Within a fixed calculus, [verdict uniqueness](../../agda/StatusLaws.agda#L13-L29)
rules out different certified verdicts for the same question under the
same grants. Changing what `from-325-5` proves changes the calculus
itself.

The handwritten proof [`quotedAnswer`](../../agda/Attribution.agda#L399-L420)
still needs `from-325-5` to prove a denial. Checking the whole collection
would catch that broken step even if the regenerated pair matched the
generator byte for byte and passed Agda on its own. To judge whether
the bishops meant to deny the claim, we still need the words framing
the quotation.

## Checking and regenerating the pair

From the repository root with Python 3.10 or later, replay the case
and check the pair for the whole collection.

```sh
python3 -m casaubon run 01
python3 -m casaubon check
```

In the first command’s output, look for `OPPOSED  priorabsence(word)`
at line 9. The line beneath it names `325 · Closing anathemas §2` as
the source of `!priorabsence(word)`. Check the speaker, grants, and
question against the transcript. At line 11 the same denial appears
under `BOTH` because the letter now supplies the other sign.

The second command reports `150 judgments from the example dialogues.`
on a successful check of the reference edition. The count covers the
whole collection because the [generator](../../casaubon/make_cases.py#L109-L135)
validates the corpus and catalog, replays all examples, and renders both
modules before it compares or writes either file.

The read-only comparison (`python3 -m casaubon check` or
`python3 -m casaubon.make_cases --check`) succeeds only if both files
match their fresh renderings byte for byte. Even if `Councils.agda`
matches, a truncated `Sessions.agda` will fail the check. The comparison
stops at the first mismatch and names the file and line, without staging
files or invoking Agda.

After an intentional input change, regenerate both modules together.
Review the changes against the passages and transcript, then repeat
the comparison and run the separate proof check.

```sh
python3 -m casaubon generate
python3 -m casaubon check
(cd agda && agda --no-libraries All.agda)
```

Generation accepts regular files or absent destinations. Comparison
requires both files. Both commands reject symlinks, including dangling
links.

## What happens on failure

Generation leaves byte-identical files alone. It prepares changed files in
a temporary directory under `agda/`, copying existing permission bits where
supported. Replacing a file can change its owner, timestamps and other
metadata. If both files change, the generator also prepares a backup of
the first file when it exists.

A preparation error leaves both destinations untouched. If replacement of
`Sessions.agda` fails after publishing `Councils.agda`, the generator restores
the old first file or removes the newly created one. If restoration fails,
the error names both failures and warns that the pair may be inconsistent.
Cleanup runs even after a failed restoration. A cleanup error reports the
staging directory alongside any earlier failures. Files may remain there.
Cleanup alone can fail even when both new modules are in place.

Each rename is atomic individually. A reader or a hard interruption between
renames can see or leave a mixed pair. An interruption can also leave staging
files. Use a stable directory with one writer. After an interruption or
recovery failure, correct any filesystem problem, regenerate the pair and
run the read-only check before relying on it. Inspect any remaining staging
directory before removing it. See the [Agda guide](../../agda/README.md)
for the separate proof check and its scope.

Use the [verification map](../verification.md) to choose a focused test
and see when to replay, compare generated files or type-check proofs.
