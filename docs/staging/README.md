# Preview catalog additions offline

In Letter 28 to Flavian, Leo writes that the Son of God
“is said to have been crucified and buried”. If crucifixion implies
suffering, why would the catalog reject an entry that credits Leo
with saying the Son suffered?

A historian tracing the argument needs to know where Leo’s testimony ends and
the reader’s inference begins. Casaubon records the premises the editor takes
directly from a document as **grants** in the registry. Staging compares a
proposed catalog entry with those grants.

In Leo’s case, the editor takes crucifixion as a premise and infers suffering
from it. The preview lets us see what happens if we put the conclusion in the
place reserved for a premise.

## Try a mixed batch

We use two copies of `leo-cross` from [the local catalog](../../sources/catalog.json)
to try two ways of recording the same Latin passage. The first copy,
`trial-text`, leaves the excerpt unlinked and cites no grants. The
second, `trial-inference`, keeps the link to Leo’s letter (`Leo28`)
but replaces crucifixion with the Son’s human suffering as a direct grant.

Run from the repository root with Python 3.10 or later and the standard library.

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

The staging command prints the same report that `preview(path)` returns
as a dictionary. The script expects the command to exit 1 because the
second record, `trial-inference`, fails. At `grants[0]`, its first grant,
the report says `suffered(word,human) is not a direct grant of Leo28`.
The editors grant crucifixion here and rely on the rule `cross` to infer
suffering.

Even with that error, `projected` is 25. The preview counts the 24
entries in the catalog (`current`) plus the one proposed entry that
passed (`trial-text` in `additions`). Staging leaves the draft, the
catalog, the registry, and the grants available in dialogues unchanged.

To see what the grant alone changes, replace `suffered(word,human)` with
`crucified(word,human)` in the script’s `draft` assignment. Before
rerunning the script, change the two assertions to expect
`["trial-text", "trial-inference"]` and exit 0. The projection rises to 26.
Both copies now pass, but we still have only one historical witness.

## What does the edition link establish?

Even an entry that cites the right grant can send a reader to a faulty
address. To try the edition URL check, return to the original example,
including its assertions, and replace only the two-line `draft` assignment.
The first copy now keeps Leo’s registered grant and changes the address.

```python
draft = [dict(leo, id="trial-link", url="https://a_b:0"),
         dict(leo, id="trial-text", document=None, grants=[])]
```

Both previews report `edition host contains forbidden character '_'`
and `port must be positive` on the `url` field of `trial-link`.
Again only `trial-text` passes, giving 25 projected entries and exit 1.
The errors are independent. `https://a_b` leaves only the host error
and `https://a:0` only the port error.

Staging and the [catalog loader](../../casaubon/catalog.py) apply the same
[HTTPS checks](../../casaubon/registry.py). Even `https://a` passes. For that run
expect `["trial-link", "trial-text"]` and exit 0 in the assertions,
with 26 entries projected. The check cannot establish whether the host
resolves, the page opens, or the cited edition appears there.

<details>
<summary>How to read host and port errors</summary>

As in Leo’s link, an underscore in the path is fine. `https://a/a_b`
passes and `https://a:0/a_b` has only a port error. Hosts exclude
`_`, `|`, `<`, `>`, and `^`. Links exclude user information and backslashes.

A colon after the host announces a port. Both `https://a:` and
`https://a:000001` report `port must contain 1 to 5 ASCII digits`.
One port is empty and the other spells 1 with six digits. Substituting
`a_b` adds the underscore error first. Ports from 1 through 65535 work,
as in `https://a:1` and `https://[::1]:443`.

In an IPv6 link only a colon immediately after the closing bracket
introduces a port. Thus `https://[::1]` passes and `https://[::1]:`
has only an empty port error. Even if parsing fails, the preview can
check the port’s spelling up to the path, query, or fragment.
`https://[::gg]` reports only the address error. At `https://[::gg]:`
and `https://[::gg]:000001` the port spelling error follows it.
Checking the numeric range requires a successful parse.

</details>

## Prepare and review a draft

From the repository root, run `python3.12 -B -m casaubon.staging draft.json`
on a separate UTF-8 JSON file containing only additions. To review an edit
to an existing ID, compare two snapshots with `casaubon.edition_diff`.
Comparing the full catalog with an additions file would make every
omitted entry look like a removal.

Use a nonempty array of objects with exactly the [catalog fields](../../casaubon/catalog.py).
Drop `case` from search results. Start each fresh ID with a lowercase
ASCII letter and use lowercase ASCII letters, digits, and single hyphens
between groups. Give the language (`grc` or `la`), work, edition, HTTPS
URL, and locator. Keep the NFC excerpt, English gloss, and editorial
reading separate.

Use `"document": null, "grants": []` for unlinked text. A registered
document permits any subset of its direct grants, including none.
Preserve argument sorts, canonical spelling, and sign. A leading `!`
records a denial. Proving that the opposite cannot be derived takes
a separate argument.

<details>
<summary>How to locate a problem in the report</summary>

Exit 0 means every row passed. On exit 1, inspect `records` in input
order. Each has a one-based `record`, an `id` (null if missing, repeated
as a key, or non-string), and an `errors` list. Each error gives a field
and message. Array indexes start at zero, dots indicate nesting, and
`$` marks a whole row.

* **Duplicates.** Every occurrence of a duplicate key is inspected.
  An existing ID blocks even an identical copy. All rows sharing a
  proposed ID fail, regardless of other errors. Distinct IDs may share
  a document, excerpt, or grant.
* **Multiple errors.** A decomposed `nicaea-son` excerpt with a trailing
  newline yields both `invalid excerpt` and `expected NFC excerpt`.
  The text stays unchanged. For a well-typed formula with noncanonical
  spelling, staging checks the suggested spelling for repetition and
  direct membership. Ill-typed formulas need repair before that check.
* **Numbers in text fields.** `"locator": 123` yields `invalid locator`.
  Even a 4,301-digit unquoted integer stays numeric without changing
  Python’s integer conversion limit or preventing review of later rows.

Exit 2 with an `error` signals a read or decoding failure, including
an empty array, malformed JSON, or bare `NaN` or infinity tokens.
The API raises `OSError` or `ValueError`. Staging assumes a valid local
catalog and registry, reads the file into memory, and cannot recover
later rows after a syntax error.

</details>

## Why the grant in `trial-inference` fails

[The local transcription](../../sources/catalog.json) for `Leo28`,
[Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
reads “Et rursum Filius Dei crucifixus dicitur ac sepultus”.
Leo pairs crucifixion with burial. Where does the qualification
`human` come from? The editors identify the Son with the Word and
draw on a contrast with divinity that they describe in their note
on the passage. That contrast comes after the words transcribed here.
They take it to place the crucifixion in the Son’s human nature.
The [local mapping](../../sources/04-ephesus/case.json)
grants only `crucified(word,human)`.

We can now ask what follows from that grant. Run
`python3.12 -B -m casaubon source Leo28 'suffered(word,human)'`.
The answer is SUPPORTED. The line for suffering cites `cross`, and
the line for crucifixion cites `Leo28` and the opening paragraph of V.
That second line gives us the premise we can cite in the catalog.

The [case guide](../../sources/04-ephesus/README.md) considers two other
readings. An editor who takes the reference to suffering in the surrounding
passage as a separate assertion could grant suffering directly. The answer
would still be SUPPORTED, but the proof could cite Leo for suffering itself.
An editor who takes *dicitur* (“is said”) as mere report would withhold
the crucifixion grant. Suffering would then be OPEN because neither it
nor its denial follows in this fragment. Either change would require
revisiting the registered reading. A catalog draft cannot make that choice.

No external edition was consulted. Staging checks that a locator is
present and the link well formed. It generates no proofs.
[Agda checks emitted contexts](../../agda/README.md). Deciding whether
the locator, wording, and translation are accurate, and whether Leo
endorses what he reports, still requires a reader.
