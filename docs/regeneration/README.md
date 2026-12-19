# Regenerating the Agda pair

Run `python3 -m casaubon generate` at the repository root. It validates the
corpus and catalog, replays the examples and renders both modules before
writing. Both destinations must be regular files or absent. Generation and
checking reject symlinks, including dangling links.

Use `python3 -m casaubon check` or `python3 -m casaubon.make_cases --check`
for a read-only comparison. Neither command creates staging files.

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
