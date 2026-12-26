# Regenerating the Agda pair

In the closing anathemas of Nicaea the council quotes a claim about
the Son, πρὶν γεννηθῆναι οὐκ ἦν.
The [catalog entry for the second reported proposition](../../sources/catalog.json#L64-L78)
glosses it as “Before he was begotten he was not.” We learn that the
council condemns the claim only from the accompanying note, since the
excerpt omits the frame. **If an editor mistook the quoted
voice for the council’s own, could both generated files still pass
their checks?**

They could, if the catalog and the case mapping agreed on the mistake.
The regenerated proofs would then show agreement between Arius and
the council on the very point at issue.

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
council’s rejection of the quoted assertion. The [catalog check](../../casaubon/catalog.py#L55-L70)
would catch a change to an affirmation in the Nicene entry alone,
since the document must grant the listed sign directly. It cannot
decide which sign the framing warrants. The [study of the two voices](../studies/01-nicaea.md#the-voice-in-the-anathema)
considers what we could say if we knew only that the council was quoting.

## What survives regeneration?

In the [exchange between two invented readers](../../sources/01-nicaea/dialogue.txt#L3-L11),
Reader accepts only the letter and Defender only the creed. Asked about
prior absence, Reader gets `SUPPORTED` and Defender `OPPOSED`. When they
pool their grants, the answer is `BOTH`. Each contributes a different
sign. A comparison confined to conclusions they share would retain
neither sign. In fact, [exchanging the two attributions](../research/attribution.md)
would leave both the comparison and the pooled answer unchanged.
To see who denies the claim we need an answer tied to a name.

The [interpreter](../../casaubon/dialogue.py#L112-L146) starts with the
grants and applies rules until no new signed claims follow. The
[certificate generator](../../casaubon/certify.py#L240-L321) works
backwards from each sign and rejects a verdict that disagrees with
its search. Both searches use the same premises and rules. Here the
[constructors in Councils.agda](../../agda/Councils.agda#L95-L100)
supply the two signs directly. Given the corresponding book,
`from-Arius-2` proves the affirmation and `from-325-5` the denial.

Why does [Defender’s certificate](../../agda/Sessions.agda#L57-L66)
need more than the council’s denial? To establish `OPPOSED`, it must
also show that any derivation of the affirmation would lead to the
empty type `⊥`. Defender has neither a local grant nor Arius’s letter.
In `Sessions.agda` the [pooled certificate for line 11](../../agda/Sessions.agda#L78-L91)
uses the letter to supply precisely that missing proof. The denial
survives alongside it.

Agda checks these proofs against the grants and questions **as emitted**.
Within the same calculus, [verdict uniqueness](../../agda/StatusLaws.agda#L13-L29)
rules out two different certified verdicts for the same grants and
question. Reading the quotation as assent would change the Nicene
constructor itself. With the denial replaced by an affirmation,
Defender and the pool would both yield `SUPPORTED`.

The distinction between checking the pair and checking the whole
collection matters here. In a separate handwritten example,
[`quotedAnswer`](../../agda/Attribution.agda#L399-L420) uses
`from-325-5` to prove the denial. An affirmation in its place would
break that proof even if the regenerated pair matched the generator
byte for byte and type-checked. This gives us a way to detect a
departure from an earlier reading. Whether that reading does justice
to the passage, and whether the software captured the intended speaker,
grants and question, still require review.

## Checking and regenerating the pair

From the repository root with Python 3.10 or later, replay the case
and compare the checked-in files with a fresh rendering.

```sh
python3 -m casaubon run 01
python3 -m casaubon check
```

The [generator](../../casaubon/make_cases.py#L109-L135) validates the
corpus and catalog, replays all examples and renders both modules before
writing. The read-only comparison (`python3 -m casaubon check` or
`python3 -m casaubon.make_cases --check`) checks both files byte for
byte without staging files or invoking Agda.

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
