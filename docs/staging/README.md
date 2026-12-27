# Preview catalog additions offline

From the repository root, run `python3.12 -B -m casaubon.staging draft.json`.
The checker uses the standard library on Python 3.10 or later. It reads a
separate UTF-8 JSON file and prints a proposed merge. It never writes to
the draft, registry or catalog.

## Try a mixed batch

This example copies [the local catalog](../../sources/catalog.json) entry
`leo-cross` twice into a temporary draft. Both submissions are hypothetical.
They add no historical witnesses.

```sh
python3.12 -B - <<'PY'
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from casaubon.registry import SOURCES
from casaubon.staging import preview

rows = json.loads((SOURCES / "catalog.json").read_text(encoding="utf-8"))
leo = next(row for row in rows if row["id"] == "leo-cross")
draft = [dict(leo, id="trial-text", document=None, grants=[]),
         dict(leo, id="trial-inference", grants=["suffered(word,human)"])]
with TemporaryDirectory() as folder:
    path = Path(folder) / "draft.json"
    path.write_text(json.dumps(draft, ensure_ascii=False), encoding="utf-8")
    assert preview(path)["additions"] == ["trial-text"]
    result = subprocess.run([sys.executable, "-B", "-m", "casaubon.staging", str(path)])
    assert result.returncode == 1
PY
```

The Python function `preview(path)` returns the same report as a dictionary.
With the checked-in 24 entries, `current` is 24 and `projected` is 25.
Only `trial-text` appears in `additions`. Record 2 has a direct grant
mismatch at `grants[0]`. Replace its grant with `crucified(word,human)`
and rerun to see both entries accepted and 26 projected.

## What does the edition link establish?

Even a copy with the correct grant can fail review. To isolate the link
in the hypothetical example above, replace the two-line `draft` assignment
with this one, leaving the rest of the example unchanged.

```python
draft = [dict(leo, id="trial-link", url="https://a_b:0"),
         dict(leo, id="trial-text", document=None, grants=[])]
```

Although `trial-link` retains Leo’s direct grant, its edition link fails
two independent checks. Both the Python preview and the command report
`edition host contains forbidden character '_'` and `port must be positive`
on the `url` field. Only the unlinked `trial-text` passes, so the preview
projects 25 entries and the command exits 1.

Removing the port leaves only the hostname error at `https://a_b`, while
changing the link to `https://a:0` leaves only the port error. With
`https://a` both records pass. For that run, the example’s two assertions
should expect `["trial-link", "trial-text"]` and exit 0. The projected
count rises to 26.

The colon after the host matters even when no number follows it.
Both `https://a:` and `https://a:000001` report
`port must contain 1 to 5 ASCII digits`. The first leaves the port
empty, while the second spells the number 1 with six digits. Changing
the host to `a_b` in either link adds the underscore error before the
port error. Both `https://a:1` and `https://[::1]:443` supply ports in
the permitted range of 1 through 65535. In the second link, only the
colon after the closing bracket introduces the port.

That boundary remains visible even when the address is invalid.
`https://[::gg]` reports only the address error. With `https://[::gg]:`
or `https://[::gg]:000001`, the same error comes first, followed by
`port must contain 1 to 5 ASCII digits`. If the URL parser rejects the
address, the preview can still check the spelling of a port immediately
after the bracket, up to the path, query or fragment. It checks the
numeric range only if parsing succeeds. Both `https://[::1]` and `https://[::1]:443`
pass, while `https://[::1]:` reports only the empty port.

The preview and [catalog loader](../../casaubon/catalog.py) use the same
[HTTPS checks](../../casaubon/registry.py) for the host and optional port.
They reject user information, host characters such as `_`, `|`, `<`, `>`
and `^`, and backslashes anywhere in the link. An underscore in the path
is fine, as Leo’s own link illustrates. For example, `https://a/a_b`
passes and `https://a:0/a_b` raises only the port error. Offline
validation cannot establish whether the host resolves, whether the page
is reachable or whether it contains the cited edition.

## Prepare and review a draft

Use a nonempty array of objects with exactly the [catalog fields](../../casaubon/catalog.py).
Omit the extra `case` field from search results. Supply a fresh ID starting
with a lowercase ASCII letter, using lowercase letters, digits and single
hyphens between groups. Include language (`grc` or `la`), work, edition,
HTTPS URL, edition locator, NFC excerpt, gloss, reading, document and grants.
Keep transcription, English gloss and editorial reading separate.

Use `"document": null, "grants": []` for unlinked text. A registered
document permits any subset of its direct grants, including none. Preserve
argument sorts, canonical spelling and sign. A leading `!` marks a signed
denial. It supplies no constructive proof that the opposite is underivable.

* Read `records` in input order. Each has a one-based `record`, an `id`
  (null if missing, repeated as a key or non-string) and an `errors` list.
  Each error gives a field and message. Array indexes start at zero, dots
  indicate nesting and `$` denotes a whole row.
* A field can have several errors. For example, a decomposed copy of
  `nicaea-son` with a trailing newline reports both `invalid excerpt` and
  `expected NFC excerpt`. The checker leaves the text unchanged. When a
  typed formula has noncanonical spelling, the checker also tests the
  suggested spelling for repetition and direct membership. Ill-typed
  formulas need repair before that membership check is possible.
* Exit 0 means all rows passed. Exit 1 means at least one row failed.
  Every occurrence of a duplicate key is inspected. An existing ID blocks
  insertion even for an identical row. All rows sharing a proposed ID
  are excluded, even when one already has other errors. Distinct IDs
  may share a document, excerpt or grant.
* JSON numbers cannot fill text fields. For example, `"locator": 123`
  reports `invalid locator` on that record. Even an unquoted integer
  with 4,301 digits leaves later records available for review. The checker
  keeps the value numeric and leaves Python's integer conversion limit unchanged.
* Exit 2 with an `error` means the file could not be read or decoded as a
  batch. Examples include an empty array, malformed JSON and bare `NaN`
  or infinity tokens. The API raises `OSError` or `ValueError`. The checker
  assumes a valid local catalog and registry, reads the file into memory
  and cannot recover later records after a syntax error.

## Why the grant in `trial-inference` fails

[The local transcription](../../sources/catalog.json) for `Leo28`,
[Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
reads “Et rursum Filius Dei crucifixus dicitur ac sepultus”.
The [local mapping](../../sources/04-ephesus/case.json) grants
`crucified(word,human)`. Run `python3.12 -B -m casaubon source Leo28 'suffered(word,human)'`
to see the inference by `cross`. The [case guide](../../sources/04-ephesus/README.md)
considers taking suffering as a separate assertion, which would change
the proof trace. Reading the wording as a report alone could leave the
question OPEN in this fragment. Staging uses the registered mapping.

No external edition was consulted. The preview checks locator presence
and link structure. It cannot verify wording, translation, locator accuracy
or interpretation. It neither changes dialogue grants nor generates proofs.
[Agda checks emitted contexts](../../agda/README.md).
