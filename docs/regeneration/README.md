# Regenerating the Agda pair

In the closing anathemas of Nicaea we read a claim about the Son,
πρὶν γεννηθῆναι οὐκ ἦν. The
[catalog entry for the second reported proposition](../../sources/catalog.json#L64-L78)
glosses it as “Before he was begotten he was not.” Only the accompanying
note tells us that the council condemns the claim. The excerpt omits
the words that frame the quotation.

**Could both generated files pass their checks if an editor mistook
the quoted voice for the council’s own?** Yes. If the catalog and case
mapping agreed on that reading, the proofs would faithfully reproduce
a mistaken agreement between the council and Arius.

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

Change only the Nicene catalog entry to an affirmation and the
[catalog check](../../casaubon/catalog.py#L55-L70) fails because the
document mapping must grant that sign directly. Change both and the
discrepancy disappears.

## What survives regeneration?

In the [exchange between two invented readers](../../sources/01-nicaea/dialogue.txt#L3-L11),
Reader accepts only the letter and Defender only the creed. Asked about
prior absence, Reader gets `SUPPORTED` and Defender `OPPOSED`. Pooling
their evidence gives `BOTH`, while a comparison of conclusions they
share retains neither sign. [Exchanging the two attributions](../research/attribution.md)
would leave both results unchanged. To see who denies the claim,
follow Defender’s answer across the two files.

[Councils.agda](../../agda/Councils.agda#L95-L100) defines the steps
a proof may use. Accepting the creed lets Defender use `from-325-5`
to prove the denial. In `Sessions.agda`, [Defender’s certificate](../../agda/Sessions.agda#L57-L66)
uses that step. To establish `OPPOSED` it must also rule out every
proof of the affirmation. Defender has neither Arius’s letter nor a
local assumption of the claim, so any such proof would lead to an
impossibility (the empty type `⊥`). In the [pooled certificate for line 11](../../agda/Sessions.agda#L78-L91),
the letter supplies the affirmation through `from-Arius-2` alongside
the council’s denial.

**Regenerate the files together** because changing what a passage
supplies can change both the available steps and the answers that
depend on them. The [interpreter](../../casaubon/dialogue.py#L112-L146)
works forward from the grants until nothing new follows. The
[certificate generator](../../casaubon/certify.py#L240-L321) works
backward from both signs and rejects a conflicting verdict. Both
use the same premises and rules.

Agda checks the proofs against the grants and questions **as emitted**.
Within a fixed calculus, [verdict uniqueness](../../agda/StatusLaws.agda#L13-L29)
rules out different certified verdicts for the same question under the
same grants. Reading the quotation as assent changes the calculus
itself. If `from-325-5` supplied an affirmation instead, Defender
and the pool would both get `SUPPORTED`.

The handwritten proof [`quotedAnswer`](../../agda/Attribution.agda#L399-L420)
still needs `from-325-5` to prove a denial. Checking the whole collection
would catch that broken step even if the regenerated pair matched the
generator byte for byte and passed Agda on its own. To judge the earlier
reading, return to the words framing the quotation. Check the speaker,
grants and question against the transcript as well.

## Checking and regenerating the pair

From the repository root with Python 3.10 or later, replay the case
and check the pair for the whole collection.

```sh
python3 -m casaubon run 01
python3 -m casaubon check
```

The [generator](../../casaubon/make_cases.py#L109-L135) validates the
corpus and catalog, replays all examples and renders both modules before
writing. The read-only comparison (`python3 -m casaubon check` or
`python3 -m casaubon.make_cases --check`) compares each file byte for byte
with its fresh rendering. It stops at the first mismatch and names the
file and line, without staging files or invoking Agda.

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
