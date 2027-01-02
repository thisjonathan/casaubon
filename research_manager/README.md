# Casaubon research manager

[Original implementation brief](SPECIFICATION.md) · [Synthesis and historical criticism](#synthesis-and-historical-criticism)

The research manager divides an investigation into tasks and gives each result
to an independent critic. If one task needs a decision, unrelated work can
continue. The commands below show how to follow a campaign called
`catalog-continuation`. For another campaign, substitute its ID.

| Question | Where to look |
| --- | --- |
| What is running now? | `./rmgr monitor catalog-continuation --once` shows active jobs, local checks and the remaining budget. |
| What needs a decision? | `./rmgr inbox catalog-continuation` limits the view to one campaign. `./rmgr inbox` includes earlier campaigns too. Both accept `--json`. |
| What has landed? | `./rmgr summary catalog-continuation` lists integrations, new findings and outstanding reviews from the latest run. |
| How do longer inquiries fit in? | [Open research questions](#open-research-questions) explains how new studies share the campaign budget. |

The manager runs locally on macOS and Linux in a trusted Git repository. It
requires Python 3.10+ and Git with worktree support. Only [browser
tests](#offline-browser-tests) need an extra Python package.

From the repository root, `python3 -m research_manager` and `./rmgr` run the
same program. The launcher tries versioned Python executables if the system
Python is too old. To pin an interpreter, use `export RMGR_PYTHON=python3.12`.
An incompatible override stops before verification can change any packet.

The first run also determines which worker the campaign will use on subsequent
runs. If you make no selection, the manager uses the **offline fake**. That
makes it possible to try the entire process in a disposable repository.

## Five minutes, entirely offline

The complete demo creates a throwaway Git repository, including a path with spaces.
From the Casaubon checkout, run the following in a subshell. The only commit here
belongs to the new fixture. Keep the printed directory if you want to inspect it later.

```sh
(
  set -eu
  export PYTHONPATH="$PWD"
  fixture=$(mktemp -d)
  echo "$fixture"
  export RMGR_STATE_ROOT="$fixture/state"
  mkdir "$fixture/demo repo"
  cd "$fixture/demo repo"
  git init -q
  printf 'fixture\n' > README.md
  git add README.md
  git -c user.name=Fixture -c user.email=fixture@example.invalid commit -qm baseline
  examples="$PYTHONPATH/research_manager/examples"
  python3 -m research_manager init
  python3 -m research_manager campaign add "$examples/morning.json"
  python3 -m research_manager plan morning --dry-run
  python3 -m research_manager run morning --jobs 2 --script "$examples/morning.script.json"
  python3 -m research_manager inbox
  python3 -m research_manager show T002
  python3 -m research_manager report morning
  python3 -m research_manager decide T001 defer --revision 1 --note 'Inspect this later'
  python3 -m research_manager export morning "$fixture/book"
  git status --short
)
```

A (T001) asks the owner for help. B (T002) returns a scripted bounded negative and
an independent fake critic passes it. One distinct follow-up, C (T003), runs while A
waits. These are synthetic results. The five reservations include both critiques.
The restart test kills the scheduler while C runs and resumes twice.

```sh
python3 -m unittest discover -s research_manager/tests -v
python3 -m unittest discover -s research_manager/tests -k test_morning
```

Tests use isolated temporary repositories and private Git settings. The optional desk test
needs local socket creation if tmux is installed. The Codex protocol test places a fixture
executable first on a private PATH. It needs no credentials or network.

## Prepare a checkout

The Casaubon archive intentionally excludes this manager. If starting with an extracted
ZIP, inspect the files and restore the manager and executable wrapper separately. Check
for existing Git metadata first. Only the owner should initialize and commit an inspected
new checkout, for example with `git init`, `git add -- <reviewed-paths>`, `git diff --cached`
and `git commit -m 'Inspected baseline'`. Setup requires an existing commit.

```sh
./rmgr init
./rmgr doctor
./rmgr campaign add research_manager/examples/wills.json
./rmgr plan wills --dry-run
```

Check the pinned OID and missing inputs. Dirty and untracked files stay out of the snapshot.
This checkout originally lacked the core casaubon/ Python package. Restore it from a trusted
matching source before relying on dialogue replay, generation or relational exploration.
Other pilots include [certificate coverage](examples/certificates.json) and
[the fourth witness](examples/witness.json). Guidance for workers
is in [guidance.md](guidance.md). The plan and desk never dispatch work.

Two historical investigations can run independently. Each has five questions,
two worker slots and a ceiling of fourteen calls including critiques and retries.
Neither permits patches. [Who is the “we” in Genesis?](examples/who-is-we.json)
compares accounts of speech and agency using [offline passage notes](../docs/history/divine-plurals.md)
and [a test at Babel](../docs/history/babel.md). [Same warrant](examples/same-warrant.json)
challenges the editorial decisions behind the [two triangles](../docs/research/agreement-topology.md#when-one-triangle-replaces-another).
The assignments share a fixed set of readings so that a pending review of one
answer leaves the others free to proceed.

```sh
./rmgr campaign add research_manager/examples/who-is-we.json
./rmgr plan who-is-we --dry-run
```

After checking the plan, `./rmgr run who-is-we --worker codex --jobs 2`
starts the investigation. Substituting `same-warrant` in these commands
selects the separate editorial investigation.

### From the Genesis pilot to a longer campaign

The [warrants programme](warrants.py) follows one question from the two
pilots. What licenses the move from the words of a passage to the argument
attributed to a speaker? The opening investigations include a sculptor
addressing his own reason in [a quotation preserved in *Against Marcellus*](../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L784-L791).
Both the analogy and the biblical quotation use *ποιήσωμεν*. The identity
of the speaker and the work attributed to the addressee need separate evidence.
The two occurrences can be inspected offline.

```sh
python3.12 -B -m casaubon.patristics marcellus 2.2.38
python3.12 -B -m casaubon.patristics --concordance ποιήσωμεν --width 60
```

At the current checkout the programme offers 108 independent investigations,
including the five editorial controls. The optional `--patch` adds 22 initial
implementation assignments, including five Agda problems. Both modes allow
up to two follow-ups per accepted task through four generations. The first
pass with a critic per task would use 216 or 260 calls respectively. The
2,000-call ceiling leaves room for follow-ups, retries and reviews. A campaign
can finish early when no more work is warranted.

This example **plans a new campaign** with a separate state directory. A fresh
directory keeps earlier evidence available and outside the new storage scans.
Task numbers, inboxes and scheduler locks are local to that directory. Run only
one manager on a checkout at a time. In any new terminal, repeat the export
before using the monitor, review or resume commands for this campaign. Unset
`RMGR_STATE_ROOT` to return to the default manager.

```sh
export RMGR_STATE_ROOT="$HOME/.local/state/casaubon-readers"
./rmgr init
plan=$(mktemp)
python3.12 -B -m research_manager.warrants --id readers-and-warrants \
  --hours 48 --jobs 4 --calls 2000 --patch > "$plan"
./rmgr campaign add "$plan"
./rmgr plan readers-and-warrants --dry-run
```

Omit `--patch` at generation time for investigation only. The corresponding
run command is `./rmgr run readers-and-warrants --worker codex --auto-revise`.
For the patch version, the following command **starts paid workers and authorizes
local execution and integration** under [unattended integration](#unattended-integration).
The new definition pins the current commit. The earlier pilot keeps its own
limits and review decisions.

```sh
./rmgr run readers-and-warrants --worker codex --rolling-head \
  --implementation-followups --auto-verify --auto-revise --avoid-overlap \
  --replan-minutes 60 --synthesis-every 20 --historian-every 10
```

### Campaign definitions

Definitions are strict JSON. See [wills](examples/wills.json) for an example with
explicit limits, including a fixed budget of 12 calls.
Only id and objective are mandatory. Base defaults to HEAD, autonomy to investigate,
seed priority to 50, inputs and depends_on to empty lists. A seed needs a local key,
question, role and nonempty acceptance list. Omit seeds for a single planner call.
Reimport is idempotent. Use a fresh ID for changed definitions. Inputs are reading hints.
Dependencies gate dispatch on the exact accepted revision. Withdrawing a premise with
`cancel` marks descendants stale. An explicit dependency on a patch pins the candidate commit.
Conflicting parent commits go to the inbox. Research and experiment follow-ups need a
distinct normalized question, a reason and expected evidence. State a distinguishing
hypothesis in the question. Review rejected suggestions with `show TASK --json`.

### Set a goal or revise a campaign

Write the broad goal in `objective`. Omit `seeds` to have the planner propose
investigations. For example, save this as a new JSON file and import it with
`./rmgr campaign add FILE`.

```json
{
  "id": "wills-next",
  "objective": "Can one speaker's private changes affect a second speaker who already has commitments? Try both directions and minimize any legal counterexample.",
  "limits": {"wall_minutes": 1440}
}
```

For product changes, start with [feature.json](examples/feature.json). Set
`autonomy` to `patch`, list the permitted source and test files in `paths`, and
give each `implement` seed a specific change and acceptance criteria. An optional
`paths` array on an implementation seed narrows the campaign's permissions to
that file list or those directory prefixes. Every path must fall within the
campaign's list. For example, a campaign allowing `tests` can assign one seed
`"paths": ["tests/test_catalog.py"]`. Omission keeps the campaign's full scope.
Inspect each task's `allowed_edits` with `./rmgr plan ID --dry-run --json`.
In a patch campaign, a research or experiment seed can constrain future fixes with
`"followup_paths": ["casaubon/catalog.py", "tests/test_catalog_fix.py"]`.
The investigation itself keeps an empty edit list. With `--implementation-followups`,
the scheduler intersects these paths with every applicable grant on the prerequisite
chain, even across intermediate investigations. An empty intersection prevents an
automatic implementation proposal. The plan displays explicit seed restrictions.
The manager checks candidate changes against this list. Workers still have a
writable worktree during implementation. The planner
cannot grant editing authority. A `regression-test` promotion restricts each
worker to one test file. `--fast-n-loose` changes how patches land and grants
no additional edit permissions.

The manager saves the imported JSON in its database. To revise an existing
campaign, save a copy, change its `id` and edit its goal. Review any existing
`seeds`, `base`, `paths` and explicit budgets before importing. The saved
definition excludes run-time adjustments. Use `plan` for the effective limits.

```sh
./rmgr campaign show wills > "$HOME/wills-next.json"
# Edit the copy and set its id to wills-next.
./rmgr campaign add "$HOME/wills-next.json"
./rmgr plan wills-next --dry-run
```

Changing the file leaves the imported campaign and its history intact. For
promotions, the database separately tracks evidence dependencies and each
task's file permissions. Use `promote` again with a fresh ID to preserve those
links. Reimporting a JSON copy alone gives all implementation seeds the
campaign's full set of paths unless a seed explicitly narrows its own scope.

## Historical catalog campaign

[historical-catalog.json](examples/historical-catalog.json) starts with 28
implementation tasks. Each has a separate file list and can start on the same
commit. All have the same priority, putting the initial work ahead of proposed
children. The first four cover a bilingual reader, the proof atlas, two Latin
comparisons and registry validation. Later tasks cover search and export,
alternative proofs, dialogue debugging, typed inputs, Agda and finite models.

The campaign needs the commit containing [the catalog](../sources/catalog.json)
and [case 13](../sources/13-procession/README.md). Use a clean local branch.
On a fresh clone run `./rmgr init` first. Reimporting an identical definition
keeps its original commit and budget.

```sh
./rmgr doctor
./rmgr browser --check
./rmgr campaign add research_manager/examples/historical-catalog.json
./rmgr plan historical-catalog --dry-run --json
```

The following command **starts paid workers**. The ceiling is four concurrent
jobs, 72 hours from first start, 384 calls and 176 total tasks, including
follow-ups. Calls include critics and retries. Credit consumption varies by
call. A first pass with one author and critic per task would use 56 calls.
The queue can stop much earlier than the deadline for review. On macOS,
prefix the command with `caffeinate -i` to prevent idle sleep while it runs.

```sh
./rmgr run historical-catalog --worker codex --browser --rolling-head --implementation-followups
```

This keeps patches for [review and local verification](#review-and-integrate-a-batch-in-one-command).
To authorize local checks and integration during a run instead, read
[unattended integration](#unattended-integration) before adding `--auto-verify`.
Add [`--auto-revise`](#automatic-revisions) to return eligible patches and incomplete
investigations for correction and accept reproduced computations from mixed reports.
Check progress in a second terminal. After the runner stops, preview the batch
and inspect any skipped tasks. Use smaller selections for unrelated changes.

```sh
./rmgr monitor historical-catalog --once
./rmgr summary historical-catalog
./rmgr integrate --campaign historical-catalog --dry-run
```

Run the integration command without `--dry-run` in a terminal for the two
review prompts. After integration, repeat the paid command with the same flags
to pick up admitted follow-ups. Keep the original deadline in mind. Inspect
the intervening changes before using `--onto-head` for older patches. Use
`./rmgr pause historical-catalog` to stop dispatch and
`./rmgr resume historical-catalog` to clear the pause.

### A longer catalog campaign

The [continuation planner](catalog_program.py) reads the [work list](catalog_work.json),
the cases and the catalog on disk. Generate from a clean checkout on the local
campaign branch after the previous manager stops. The following example plans a
36-hour run with two slots. Generating and inspecting the plan uses no paid calls.

```sh
plan=$(mktemp)
python3.12 -B -m research_manager.catalog_program --id catalog-continuation \
  --hours 36 --jobs 2 --calls 1000 > "$plan"
./rmgr campaign add "$plan"
./rmgr plan catalog-continuation --dry-run --json
```

The first assignments include [five short readings from John](examples/john-passages.md),
a collection browser, collation and proof support. The work list also includes studies
of each case, proof development and regression tests. Later experiments can propose a
fix for an independently reproduced gap. Each task has room for one child, up to three
generations. Critiques and revisions share the call limit. A 1,000-call definition
starts with 500 assignments. A revision or follow-up may displace a lower priority
assignment. The planner uses only available questions, so a larger cap may go unused.

The following command **starts paid workers and authorizes local execution of candidate
code during verification**. Read [unattended integration](#unattended-integration).
Use the same options on restart. Keep the branch checked out for the duration.
The campaign stops at the first applicable limit or when no work can advance.
There is no automatic budget renewal or remote push.

```sh
./rmgr run catalog-continuation --worker codex --browser --rolling-head \
  --implementation-followups --auto-verify --auto-revise --avoid-overlap \
  --replan-minutes 90 --editorial-minutes 60
```

Use `./rmgr monitor catalog-continuation --once` for progress and
`./rmgr pause catalog-continuation --wait` to stop dispatch and wait for active jobs.

### Dedicated writing passes

A reader who follows a link to the middle of a study may know the history
well and still have no idea which of two speakers a paragraph calls
“the reader”. An editor who has read the entire study can easily miss
that difficulty. The [worker guide](guidance.md) calls for two readings
because a repair that helps someone arriving midway can sound repetitive
to someone reading from the beginning.

For each dedicated pass the manager [locates incoming links](reading.py)
in the pinned Markdown files, including jumps within the same page. The
editor and the independent critic each read the opening and the linked
sections on their own. They then read the page in order, checking what
the reader knows before each example, change of speaker, or inference.
Both reports identify one entry and a separate transition in the body.

The critic receives the page and its list of destinations first. The
manager looks up the headings again in the candidate so the critic can
find them even after paragraphs have moved. The critic then opens the full
brief, compares drafts, and checks the local sources and relevant tests.

This sequence relies on the critic following the instructions. The full
brief is available from the start in the attempt’s private scratch
directory. The manager retains a copy as `editorial-review.txt` alongside
the initial prompt. Both readings take place within one critic call.

The [writing programme](writing.py) offers two plans. Its original plan
pairs an argument edit with a later prose pass on selected articles.
For a collection that has already been reorganized, `--context` instead
plans one local pass per eligible page, giving priority to pages linked
from the root README. From the repository root, the following command
prints that plan without starting a worker.

```sh
python3.12 -B -m research_manager.writing --context
```

The context plan covers articles and guides in `docs/`, the Python and
Agda introductions, and the guides to sources, editions, and local texts.
The front page, changelog, numbered case notes with line citations, and
the manager’s own documents remain with the project editor. The plan
recognizes the collection’s inline Markdown links, heading fragments,
explicit anchors, and line references. It cannot anticipate every external
link. A heading that receives no links still deserves a check in sequence.

The original two-pass plan can be previewed and appended to an existing
campaign whose permitted paths include the articles.

```sh
python3.12 -B -m research_manager.writing > /tmp/casaubon-writing.json
./rmgr enqueue texts-and-proofs /tmp/casaubon-writing.json
./rmgr enqueue texts-and-proofs /tmp/casaubon-writing.json --apply
```

An editor can work on one article (`edit_argument_` or `edit_prose_`) or
one reader’s guide (`edit_guide_`). A contextual edit (`edit_context_`)
also has a single file as its scope. A guide might condense a repeated
explanation into a sentence that tells a newcomer why to follow an existing
link. The linked paper remains responsible for the argument and its evidence.
The guide prefix covers the indexes under `docs/`, the theology glossary,
the atlas guide and the six proof essays. Each editorial implementation seed
must name exactly one [eligible file](prose.py) as its scope and change only
that file to qualify for the editorial check. The check compares
headings, explicit anchors, tables, block quotations, fenced examples,
display equations, and link destinations with the original file. New and deleted files fail.
This comparison takes the place of a new failing software regression test.
Replay, verdict comparisons, the full existing tests and combined checkout
checks still apply. Critics assess the reasoning, accuracy of quotations
in the prose and readability. Sentence lengths and stylistic choices have
no numerical threshold.

### Adding work and adjusting parallelism

The [research writing batch](examples/research-writing.json) assigns the
thirteen registered studies, the exploratory study of restoration, the
collection index, a repository map and seven method guides to separate
file scopes. This second edition is for fresh campaigns. A campaign
that already imported the first edition retains its assignments. The
[theory batch](examples/unifying-theory.json) covers restoration without
reissuing the original studies. The [organization batch](examples/code-organization.json)
separates command discovery and text matching from their callers and maps the
verification workflows. Both assume the studies and tools already exist.

`enqueue` previews assignments and the proposed number of worker slots.
`--apply` commits the batch to the local queue. An active runner can pick
up new assignments immediately and spend its existing calls. A paused campaign
stays paused. No additional runner starts.

```sh
./rmgr enqueue catalog-continuation research_manager/examples/research-writing.json --jobs 4
./rmgr enqueue catalog-continuation research_manager/examples/research-writing.json --jobs 4 --apply
./rmgr enqueue catalog-continuation research_manager/examples/code-organization.json --apply
```

A batch has a unique `name`, a list of `implement` seeds with explicit
`paths` within the imported patch permissions, and optional shared `criteria`
appended to each acceptance list. Dependencies refer to keys in the same
batch. The manager checks the whole batch for duplicate assignments and
the remaining task limit before adding anything. The event log records the
batch digest, assigned task IDs and slot change. Repeating an applied batch
returns the same IDs. Reusing its name with different content or settings
fails. The original campaign definition, call cap and deadline stay intact.

### Open research questions

The [patristic reception batch](examples/patristic-reception.json)
asks which competing reconstructions of a published historical claim
fit the available evidence. Its first case is [Maximus reading
Cyril](../docs/history/command-and-touch.md). Each assignment calls for
a textual objection and a result a specialist can assess independently
of the program. The five tasks share the campaign’s existing limits.

```sh
./rmgr enqueue grounds-and-conclusions research_manager/examples/patristic-reception.json
./rmgr enqueue grounds-and-conclusions research_manager/examples/patristic-reception.json --apply
```

The current campaign needs the study and its reception records on the
tip used for fresh work. The [operator checkpoint](#bring-a-reviewed-local-commit-into-a-paused-campaign)
procedure covers importing them into a running campaign. Repeating
the same batch leaves the original assignments in place.

The [research series](examples/research-series.json) interleaves longer
investigations with ordinary work. Each assignment produces an article and
an independent, executable test of its central result. A counterexample or
a bounded negative finding can settle the assigned question. The articles
distinguish observations about the local corpus from claims about the literature.

```sh
./rmgr enqueue catalog-continuation research_manager/examples/research-series.json
./rmgr enqueue catalog-continuation research_manager/examples/research-series.json --apply
```

The [guide assignments](examples/question-guides.json) use the same review
process for work on exposition and navigation across the existing tools.

A batch can specify `spacing_calls` to spread first attempts over the remaining
budget. With 8, the first seed competes immediately, the second after 8 more
reservations, the third after 16, and so on. The preview lists cumulative
`release_calls`. Applying the batch records those targets once. Restarts keep
them. Critics and retries retain their usual priority. If every worker is idle
and no other work is ready, one later assignment may start early. Ordinary
priority, edit scopes, prerequisites, review budget and deadlines still apply.

`run --avoid-overlap` keeps file and directory scopes reserved while an
implementation runs and awaits or undergoes critique. If a higher priority
assignment overlaps, the scheduler selects another available task. Independent
critics still have priority. The flag lasts for that invocation. Verification
and branch updates remain serial. File separation cannot rule out interactions
between different modules, so combined checks on the current branch still matter.

### Periodic planning

Use `--replan-minutes 90` on a patch run with `--rolling-head`,
`--implementation-followups` and `--auto-verify` to give a read-only planner
a worker slot. This uses the same adapter, scheduler, absolute deadline and
call budget as the authors and critics. The option applies to this invocation.
Include it again on restart to keep planning. Each planning round costs one
reservation, even when it returns nothing.

The first round starts when a verified integration has room for a follow-up.
Critics take precedence. Subsequent rounds require a new integration and the
requested interval since the last round. An otherwise drained queue can
trigger an early round after a new integration. Pausing and restarting preserves
the last planning time. No new integration means no repeated polling calls.

The planner inspects the current checkout, up to 20 eligible integrated tasks and
related work. It can propose up to four new implementations, one per parent.
The manager rejects duplicate questions and stale or unlisted parents, rechecks
the parent's edit permissions and enforces depth, child, task and call limits.
A proposed change must fit the parent's scope. Every admitted task goes through
the usual author, critic and verification process. No branch or budget changes
are available to the planner. Use `./rmgr log ID` for planning rounds and
`./rmgr show TASK --json` for the planner's recorded proposals and decisions.

### Editorial review across studies

The optional `--editorial-minutes 60` setting gives a read-only reviewer one
worker slot and one call from the campaign budget per round. It requires
`--rolling-head` and `--auto-verify`. Critics keep priority, and the planner
and editorial reviewer take turns. The setting applies to one invocation.

The first comparison needs two numbered articles in `docs/studies/` whose
current text came from verified integrations in this campaign. The reading
list includes older studies even when the planner can no longer propose work
for them. Each round compares the whole list at one commit. A subsequent
round needs both the elapsed interval since the last start and a new or
revised verified article. Restarts preserve the clock and file versions.
An idle campaign can finish without waiting for another interval.

```sh
./rmgr editorial catalog-continuation
./rmgr editorial catalog-continuation --history --json
```

The first command shows the latest round, including one still in progress.
The second includes past rounds, their commits, article versions and changes.
The reviewer can flag shifts in terminology, apparent conflicts of interpretation
and opportunities for synthesis. A report contains at most four recommendations.
The manager compares the reported reading list with the assignment and checks
that quotations identify unique lines in at least two distinct assigned studies.
It displays excluded findings by number and reason. The line numbers refer to
the recorded commit. These checks establish where the passages occur. Their
historical interpretation remains open to review.

Reports stay in local campaign history. They create no edits, follow-up
assignments, research premises or approval requests.

### Synthesis and historical criticism

The options `--synthesis-every 40 --historian-every 20` reserve one call
per review, after each specified number of verified integrations in the
campaign. Each option works independently with `--rolling-head` and
`--auto-verify`. The interval can range from 1 to 100. Critics have
priority. These rounds take turns with editorial review and planning.
Their cursors survive a restart. A missed interval triggers one review
of the most recent window. A failed report stays visible and consumes
its slot in the sequence. A timed-out synthesis or historian assignment
can be retried with `./rmgr retry TASK --reason 'interrupted by sleep'`
within the campaign's retry limit. It waits for the corresponding review
option, uses its original checkout and evidence, and costs one call.
It retains its read-only role.

The historian sees a Greek or Latin excerpt and its language without the
catalog ID, gloss, attribution, rule choices, campaign objective or the
ordinary worker guide. Shell and unified execution are disabled for this
role. The first choice is the Augustine excerpt if available, followed
by the other linked records in catalog order. A report must quote the
supplied text exactly. This exercise tests what the words alone warrant.
It cannot establish authorship, recover missing context or exclude
familiarity with a passage from prior training.

A synthesis compares the recent verified integrations with the two
previous recorded syntheses and the two latest historian reports. It can
retain up to five results, identify redundant definitions and modeling
assumptions, and suggest work to retire. The manager checks task
references individually against the supplied work and earlier shortlists.
A finding may cite several complete IDs separated by commas. A missing,
unknown or repeated ID invalidates the report. With `--auto-revise` and
a retry available, the latest synthesis gets one fresh read-only attempt
after a first citation failure. This costs one call and preserves the
original assignment and failed receipt. A second failure stays visible.
The historian's quotation check has no such retry.

Both reviewers are read-only. Reports are advisory. They do not approve
results, grant paths or add tasks. A later planner sees the most recent
synthesis when assessing eligible follow-ups.

```sh
./rmgr historian texts-and-proofs --history
./rmgr synthesis texts-and-proofs --history --json
```

The [foundations batch](examples/foundations.json) focuses on alternative
mappings, formal results and synthesis using the current corpus. Its
assignments require the `texts-and-proofs` campaign's file permissions.
The batch can be inspected with
`./rmgr enqueue texts-and-proofs research_manager/examples/foundations.json`
before applying it with `--apply`.

The [unifying theory batch](examples/unifying-theory.json) asks for
general statements and historical counterexamples within existing studies.
The worker and planner guides ask for the nearest result, a potential
generalization and the difference it makes to a passage before proposing
a new investigation. The critic evaluates this rationale. It is a research
instruction, with no automatic judgment of mathematical novelty.

### What would change an earlier answer?

Trusted verification compares a [semantic inventory](semantics.py)
between the two disposable checkouts for changes to Casaubon Python
modules, case mappings or `agda/Councils.agda`. It checks all declared
sorts, predicates, rule premises and conclusions, rule order, council
defaults, phrase readings and signed document grants. The `passages`
entry for each document records every occurrence with its locator,
role, grant decision, speaker and grammatical description. Moving a
title to another paragraph or recording a second use can change a
shared proof even when the verdicts stay fixed. The probe also records
the closure and both query orientations of every ground atom for each
document in isolation. The absence of an answer row means OPEN on
both orientations. Each changed entry appears in the verification
delta. A difference fails verification even if the example dialogues
are unchanged. An integration onto a newer tip repeats the check there.

This protects the declared fragment during a campaign. It does not
prove conservative extension for every possible combination of
hypothetical premises or test every possible user program. Explicit
modes that bypass local verification also bypass this check.

### Bring a reviewed local commit into a paused campaign

Ordinary runs stop when another process moves the branch. If you intentionally
need to supply new local sources or tooling, first run `./rmgr pause ID --wait`.
Review and test the complete change, then create one local commit on top of the
last campaign tip. Inspect its full ID and contents with `git show`.

`./rmgr resume ID --checkpoint FULL_COMMIT_ID` explicitly trusts that exact
operator commit. **This authorizes its code to run in subsequent local checks.**
The manager checks the branch, clean checkout, exact parent, absence of active
jobs and the recorded operator pause. It records a checkpoint event separately
from reviewed worker integrations. The command preserves the original deadline,
call count, pinned attempts, pending reviews and file grants. Start the same
run command again to dispatch work. Fresh independent assignments with
`--rolling-head` will use the new commit.

## How a search advances

A critic can raise a serious question about the limits of a finding and still
confirm the finding itself. The critic always records the strongest plausible
objection. Together with `qualifications`, this explains where the finding
might cease to apply. For instance, a change to global turn numbers may matter
to a reader even when the finding concerns only one speaker’s verdicts.

An untested sequence **inside** the declared search belongs in `unresolved` and
blocks acceptance even on a pass. A `challenge` or `inconclusive` verdict also
blocks acceptance. A critic uses `refuted` for a counterexample to the finding
within its scope. An author who refutes a hypothesis, on the other hand, may
have produced a reproducible finding.

Automatic acceptance requires a research or experiment task, a pass, independent
reproduction over the stated scope, observations covering the criteria, and no
unresolved issues, pending or failed checks, edits or authority requests. The critic
must report `reproduction_status` as `reproduced`. By default the critic must also
report `criteria_basis` as `computation`. [Automatic revisions](#automatic-revisions)
can scope a mixed report to its reproduced computations.
A bounded negative needs a domain, enumeration strategy and stopping condition.
For supported results, refuted hypotheses and bounded negatives on an unchanged
tree, reading a source file does not trigger the change verification profiles
previewed by `plan`. Only the independently reproduced computational claims
are accepted. Other claims remain visible as context in the packet. Criteria that
depend on interpreting a source or accepting a proof require human judgment.

After acceptance the running scheduler considers author proposals first, then critic
proposals. With `--implementation-followups`, it considers implementation
proposals from both first, keeping author order within each group. An ineligible
proposal consumes no slot. Either role can supply a follow-up. Research
and experiment children use the usual duplicate, budget, depth and fan-out checks.
They inherit the accepted evidence and its limitations at the exact parent revision.
With no proposals the manager creates no extra work. Patch campaigns can also
opt into [implementation follow-ups](#building-on-integrated-work).

Existing packets retain their decisions and evidence. Earlier critics could put both
limitations and blocking issues in `unresolved`. The manager does not guess which
they meant from free text. For scripted runs with custom critic responses, use the
[current critic schema](schemas/critic.json) and [worker guidance](guidance.md).

## Weekend operation and cost

For an offline rehearsal use `./rmgr run demo` after importing [demo.json](examples/demo.json).
For a real weekend run, first review the isolation requirements below. These commands
**can spend money**. Use a new campaign if you rehearsed with a fake worker.

```sh
./rmgr run wills --worker codex --jobs 2 --max-calls 12 --until +8h
./rmgr status
./rmgr inbox
./rmgr monitor wills
./rmgr log wills --follow
./rmgr pause wills
./rmgr resume wills
./rmgr run wills
```

The runner occupies its terminal. Use another for queries. Resume only clears pause.
Running a previously live campaign resumes live calls. A scheduler lock protects each
repository in its state root. Keep the same root across terminals. The `run` flags
only tighten limits. An explicit [batch import](#adding-work-and-adjusting-parallelism)
can change worker slots in either direction. Running jobs finish if the new slot
count is lower. Use relative seconds, minutes or hours. Deadline
and spend survive reboot, pause and retry. Each reservation charges a call, including
planning, critiques, retries, failed and uncertain launches. Inspect usage in the packet
when the provider reports it. Unknown usage is null. Calls and time never guarantee
a dollar ceiling. The process monitor caps each stream at 10 MiB and the evidence
bundle at 25 MiB excluding streams. It samples managed disk use with a default 2 GiB
ceiling excluding Git objects and stops dispatch below 25 MiB free. Set
`limits.state_mib` in a new campaign to specify a positive integer up to 32768 MiB.
This covers all retained campaigns in the same repository state directory. The
continuation planner budgets 2048 MiB plus 8 MiB per call. With a ceiling above
2 GiB and more than 250 MiB of headroom, a process reuses its state size sample
for up to 15 seconds. Free space is still checked at every poll. A fast writer
can overshoot between samples. Use a local disk with headroom.

### Automatic call budgets

Omit `limits.calls` in a new definition or `--calls` on promotion to budget one
author and critic pair per half hour, rounded up. The default covers at least
one pair per initial task, up to 48 pairs. A campaign without seeds gets one
additional planner call. The number of concurrent jobs does not change the budget.

| Wall limit | Calls for a campaign with two seeds | Total task limit |
| --- | ---: | ---: |
| 2 hours | 8 | 8 |
| 8 hours (default) | 32 | 16 |
| 24 hours | 96 | 48 |

The automatic task limit allows one task per pair, with room for at least eight
tasks and all seeds. Beyond 48 pairs, set `max_tasks` explicitly for more follow-ups.
The task limit counts both experiments and implementations, including completed
tasks. A blocked author can leave calls unused because no critique ran. Revising
an inbox task reuses its slot and spends fresh calls. For a larger campaign, set
both `calls` and `max_tasks` in a new definition with a new ID. Editing an
example file has no effect on an imported campaign.
Each parent can have two children by default. The default `max_depth` allows
one generation per four hours, rounded up, with a minimum of two and a maximum
of eight. A new 24-hour campaign allows six generations. Set `max_depth` in
`limits` to choose a fixed value. Existing campaigns keep their stored depth
until you [explicitly extend it](#bulk-approval).

For a **24-hour ceiling**, use `"limits": {"wall_minutes": 1440}` in a fresh
definition or `--wall-minutes 1440` on promotion. Check the limits with
`./rmgr plan ID --dry-run`. On the first run, a shorter `--until` also reduces
the automatic budget. An explicit `--max-calls` takes precedence over this
calculation and cannot exceed the imported cap. Later runs keep the cumulative
budget unless you lower it. Reimporting a campaign never refills it.

**The entire budget can be spent quickly.** The manager does not pace calls.
`--until +24h` cannot extend an eight-hour campaign. Runs end early when work
drains, awaits decisions or hits another limit. The absolute campaign
deadline includes sleep. Each running worker uses a monotonic timer.
On macOS system sleep suspends this timer, so waking after an hour
does not by itself terminate a worker. The next heartbeat updates the
displayed deadline, bounded by the campaign end. Keeping the machine
awake allows the campaign to make progress during that time.
An investigate campaign produces findings. To get patches during the run,
use explicit implement seeds and paths in a patch campaign. To choose which findings
need durable tests afterwards, use [promotion](#promote-findings-to-patches).

A bad schema gets at most one automatic repair within the retry limit. Transient failures
back off. A Codex reconnect notice followed by a successful turn keeps the result
on the normal validation path. Only error diagnostics and stderr inform the
provider failure classification. Text in a study or a worker’s command output
cannot trigger a quota pause. Authentication, quota and repeated transport failures
pause dispatch. Inspect
`./rmgr show T001 --json` and `./rmgr log T001`. After resolving the cause, use
`./rmgr retry T001 --reason 'cause resolved'` if retries remain, resume and run.
`./rmgr cancel T001` stops an active group or withdraws a premise. Accepted evidence
and old revisions stay in history. Exit codes are 0 for normal stops, 2 for invalid input,
3 for prerequisites or conflicts and 1 for internal failures. Times are stored in UTC.
Queries also support `--json`.

### End of a run

When the runner stops, it prints the elapsed time, stop reason, calls by purpose,
retries, new findings with critic verdicts, follow-ups and remaining work. A live
text log also shows the summary when it receives a new stop. To revisit the most
recent completed run without dispatching anything, use the following commands.

```sh
./rmgr summary wills
./rmgr summary wills --json
```

Each summary covers one invocation of `run`. The call budget is cumulative.
Outstanding tasks reflect the queue at that stop, even after later decisions.
The text view previews up to six findings and five tasks needing attention.
`run --json` and `summary --json` return the structured summary with all tasks.
Use `./rmgr report wills` for the campaign's current review packets.

### Monitor work across terminals

Open a second terminal in the checkout. These commands only observe work. Replace
`wills` with your campaign ID. Press Ctrl+C to close a viewer without stopping the runner.

| Command | What you see |
| --- | --- |
| `./rmgr monitor wills` | Active roles, elapsed time, deadlines, calls, review commands, pending work and recent activity. Refreshes every two seconds. The tmux dashboard uses the same view. |
| `./rmgr monitor wills --once` | One snapshot. Redirection and `--json` also select one snapshot. |
| `./rmgr log --all --follow` | Manager history across this repository's campaigns in event order, followed by new events and supervisor heartbeats every 30 seconds. |
| `./rmgr log --all --workers --follow` | Adds short previews of worker commands, exit codes, file activity, messages and errors. |
| `./rmgr log --all --full --follow` | Adds unabridged manager payloads and captured worker stdout and stderr, labeled by task and attempt. |
| `./rmgr log --all --json` | Recorded manager events only, one JSON object per line. Add `--follow` to keep reading. |

Replace `--all` with a campaign or task ID to narrow a log. Omit `--follow` for history
through the current snapshot. Terminal colors mark active work in cyan, critics in
magenta, acceptance in green, attention in yellow and failures in red. Use `--no-color`
or set `NO_COLOR` to disable color. Pipes and files always receive plain output.

Workers and critics share the job slots. Waiting critiques take priority, and calls
can be held for reviews even when a slot is free. The heartbeat tracks the supervisor.
The output counter tracks the worker's stdout separately. Silence alone cannot establish
that a worker is stuck. Workers launched before this update may only publish output on exit.

**Treat detailed logs as private.** The manager publishes complete lines from the
captured CLI streams about once a second, subject to stream limits and filtering of
known environment secrets. Commands, messages and output can still contain sensitive
data. Streams are separate, so replay groups worker output by attempt before its
receipt. The full view shows captured records, including raw JSON lines. It does
not read prompts, environment variables or unreported model activity.

For patch campaigns the monitor also counts distinct integrated commits, active
and queued implementation tasks, patches awaiting review, and task slots used.
Several tasks can share one commit. Experiments use task slots and produce
evidence. Only implementations can produce patches. When automatic integration
fails, the monitor shows the last merge error for that inbox revision.

### Trust boundary

Live Codex uses local configured authentication. **Model inference can transmit repository
context to the configured provider.** The manager requests no web search, MCP servers,
apps, plugins, hooks, interactive approvals or worker shell networking. Campaign
workers use [Codex permission profiles](https://developers.openai.com/codex/permissions/).
The connectivity smoke test stays read-only.
The adapter checks local flags, login, binary identity and configuration sources, ignores
user configuration and rules, and requests strict CLI configuration. Managed policy,
plugins and sandbox support vary by CLI and platform. Review local policy, effective
settings and isolation before authorizing unattended use. No live capability test is
part of installation. `./rmgr smoke --live` is a separate opt-in connectivity test with
one read-only call and no critique or acceptance.

Each attempt gets a separate writable directory outside Git, given in the
prompt as `scratch_dir` and to commands as `RMGR_SCRATCH` and `TMPDIR`.
Use this space for temporary data, generated modules and compiler caches.
It counts toward the disk limit. The supervisor discards the directory after
the attempt, including failures. Recovery cleans up abandoned attempts.

The profile denies reads of other attempts' scratch directories and worktrees
in this state directory. It permits reads of the current checkout. An experiment
author can write declared evidence under `.rmgr-scratch/` there. The manager
preserves that evidence and supplies a read-only copy to the critic. A critic
can independently generate and compile code in private scratch. Only an
implementation author can edit source files. The manager checks those changes
against the task's allowed paths before creating a candidate.

Use trusted repositories and trusted tool installations only. Worktrees share Git metadata.
OS sandboxing, prompt separation and path checks cannot protect against every hostile
repository or compromised binary. Repository code can run during checks. By default
checks wait until the operator explicitly trusts an exact packet revision. The
`--auto-verify` run flag grants advance trust to eligible campaign patches. The manager
never runs reproduction strings. Logs and prompts are private. Known environment secrets
are filtered from streams, but arbitrary sensitive content may remain. Inspect all exports.

## Offline browser tests

Use `./rmgr browser` to exercise a self-contained HTML page with a keyboard in
headless Chrome. The command works without a campaign and spends no model calls.
With Google Chrome installed, set up the optional helper once.

```sh
python3.12 -m venv "$HOME/.venvs/casaubon-browser"
"$HOME/.venvs/casaubon-browser/bin/python" -m pip install 'playwright>=1.48'
./rmgr browser --check
```

The probe presses Tab and Enter and checks that JavaScript updated a button.
The helper uses that virtual environment if present, otherwise the manager's
interpreter. Set `RMGR_BROWSER_PYTHON` to an absolute interpreter path to
override it. To use Playwright's Chromium, run the helper interpreter with
`-m playwright install chromium` and set `RMGR_BROWSER_CHANNEL=chromium`.

Try the [Atlas keyboard plan](examples/atlas-browser.json) with a fresh output
directory. Change the plan's width to 1280 to repeat at desktop size.

```sh
work=$(mktemp -d)
python3.12 -B -m casaubon.atlas --output "$work/atlas.html"
./rmgr browser "$work/atlas.html" --plan research_manager/examples/atlas-browser.json \
  --output "$work/narrow"
```

The output contains `report.json` and viewport screenshots numbered by step.
Use `--json` to print the full report. A failed assertion, page exception,
horizontal overflow, intercepted external request or popup fails the check.
Inspect screenshots separately for legibility and focus styling.

Each JSON plan specifies `width` and `height` in CSS pixels (100–2048) and
1–24 `steps`. A step has a `keys` list. Use an empty list for an initial
snapshot, or press keys such as `Tab`, `Shift+Tab`, `Enter`, `Space`,
`ArrowDown` or individual printable ASCII characters. Up to 128 keys are
allowed across the plan. Optional step fields include the following.

| Field | Meaning |
| --- | --- |
| `focus` | Expected active element ID |
| `contains` | Substrings to find in the first 12,000 characters of rendered body text, excluding select options |
| `expect` | CSS selectors mapped to ordered lists of exact visible text values |
| `wait_ms` | Delay after the keys, from 0 to 1000 ms, default 80 |
| `screenshot` | Set to `true` to save a PNG |

### Give agents browser access

Add `--browser` to each invocation that needs it, for example
`./rmgr run wills --worker codex --browser`. The manager probes Chrome before
reserving calls. Authors and critics get separate instructions and read-only
results. Each writes `browser-1.html` in its private scratch directory and
atomically renames a completed plan to `browser-1.json` there. The supervisor
publishes `1/report.json` under the task's `browser_results` directory after
the screenshots are ready. Use consecutive numbers for up to eight requests
per attempt. Each request allows 4 MiB of UTF-8 HTML, a 32 KiB plan and 45
seconds. Results share an 8 MiB allowance per attempt. Find the files in
`attempts[].browser_reports` with `./rmgr show TASK --json` or in an export.
Keep them private. Reports and screenshots can contain sensitive page data.
The existing critique and acceptance rules still apply.

The supervisor runs a fixed Playwright helper outside the worker sandbox.
Page JavaScript runs in sandboxed Chrome with a fresh temporary profile.
The helper serves the supplied bytes in memory at `https://rmgr.invalid/`.
This tests the rendered document and leaves `file://` navigation untested.
The browser context runs offline, blocks service workers and downloads, and
intercepts other requests and WebSockets. The plan cannot specify a URL,
shell command or driver script. Worker network permissions stay unchanged.
These browser controls provide no OS-level network isolation.

## Morning review

The first question in a morning review is which tasks need your judgment. The
human-readable `./rmgr inbox` groups patches awaiting their initial checks by
campaign. Each group lists the task IDs and a read-only preview command. The
monitor counts these patches separately so objections remain visible.

A deferral, failed check, or blocked merge keeps the individual task in view.
Grouping changes no packets or decisions. For the full task list, use `./rmgr
inbox --json` or `./rmgr status`.

```sh
./rmgr report wills
./rmgr show T003
./rmgr review T003
./rmgr diff T003
./rmgr decide T003 accept --revision 1 --note 'Keep the counterexample'
```

Use the actual IDs and revision from the inbox. The digest ranks decisions by downstream
count and links packet files. Decisions are accept, revise, reject and defer. Defer
retains the packet. Revision includes prior evidence and the owner's note. Accepting
evidence is local to its scope. Claims of historical interpretation or proof require
substantive human judgment. A passed critic cannot clear failed or unavailable checks.

VISUAL, EDITOR, nvim and vim are tried in that order. Override with an argv string
such as `--editor '["vim","-N"]'`. Vim opens the editable decision first, then read-only
packet and diff splits with modelines disabled. Enter an action on the Action line
and a rationale below Rationale. Save and quit, inspect the printed command and type
`yes`. An empty action or editor failure leaves the queue intact. The optional quickfix
file in the printed private directory accepts validated path#line findings. Open it
from the repository root with `:cfile /path/to/quickfix`. Alternate editors receive
decision, packet and diff filenames as separate arguments. Use trusted editors with
modelines disabled. Only the decision file is parsed.

### Bulk approval

With the runner stopped, preview the current inbox and previously blocked
follow-ups. The first command lists what would change. The second records the
decisions and attempts the merges without further prompts.

```sh
./rmgr approve-all typed-explorer --extend-depth 6 --merge
./rmgr approve-all typed-explorer --extend-depth 6 --merge --reckless
```

**`--reckless` can accept partial implementations and missing or incomplete
independent assessments.** Each invocation selects the current inbox afresh.
The manager records each approved revision and packet digest. It first applies
the [automatic revision rules](#automatic-revisions), including computation-only
acceptance. Incomplete investigations, owner questions on findings, failed checks,
unresolved objections, stale tasks and missing author results cannot receive
bulk approval. Repeat `--exclude TASK` to omit specific tasks.
Without `--reckless`, the command previews both approvals and revisions.
The JSON output separates `reviews` from `revisions`. A revision reuses the
same task ID. Only newly created tasks appear in `queued`.

* Omit `--merge` to record approvals without touching Git. With this option,
  the manager also tries to land any outstanding patches approved this way on
  the checked-out branch, one local commit per patch. It skips local tests.
  Path, evidence, checkout and conflict checks still apply. Decisions persist
  even if a merge fails. Resolve the cause and rerun to retry unmerged patches.
* `--extend-depth 6` raises the stored depth limit to six and reconsiders
  proposals previously blocked by depth on current accepted revisions.
  Duplicate, scope, child, task and budget limits still apply. Omit this
  option to keep the original depth.

No workers start, no calls are spent and the deadline stays fixed. Use
[`run` with `--rolling-head`](#building-on-integrated-work) to let new
work build on the integrated changes.

### Candidate changes

An investigate campaign can authorize a specific implementation child when accepting
a proposal. For example, add `--path casaubon/dialogue.py --path tests/test_scope.py
--behavior 'Preserve speaker-local grants across rollback'` to the accept command.
Patch campaigns require `"autonomy":"patch"` and an explicit `"paths"` list.
Only implement seeds get those prefixes. Never authorize policy edits. Workers leave
uncommitted edits. The manager builds an independent index and retains the commit
under refs/rmgr/CAMPAIGN/ATTEMPT. Binary files, links, mode changes, submodules,
unexpected outputs and edits outside authority are quarantined. To keep experiments,
declare the evidence files under .rmgr-scratch/ as artifacts. Workers are asked to
disable Python bytecode writes. New regular, non-executable bytecode files with
Python cache names under `__pycache__/` are excluded from patches. Tracked files,
links, arbitrary binary files and other ignored outputs still undergo the usual checks.

Inspect the full diff, test changes, readings, grants, public semantics, proof obligations
and baseline before running **trusted code**. `./rmgr verify T003 --revision 1 --trusted`
executes fixed checks on separate local checkouts without a model sandbox. It records
both sides, regeneration drift, changed verdicts, proof warnings and regression evidence
as applicable. Missing tools or a skipped check leave incomplete verification. Read
the new revision before deciding. `decide accept` and `review` leave Git untouched.
You can still inspect and cherry-pick an approved candidate manually.

### Promote findings to patches

Use one task, several task IDs, or a source campaign. For example, preview and
then queue regression coverage for all eligible findings from an exhausted search.

```sh
export RMGR_PYTHON=python3.12
./rmgr promote --campaign wills-retest --as regression-test --id wills-tests --dry-run
./rmgr promote --campaign wills-retest --as regression-test --id wills-tests
./rmgr plan wills-tests --dry-run
./rmgr run wills-tests --worker codex
```

Only the last command starts workers and can spend money. For a subset, replace
`--campaign wills-retest` with `T007 T009`. Without `--id`, a single source like
`T009` gets a campaign named `promote-T009`. Repeating an identical import reuses
the same tasks. A changed selection, budget or HEAD needs a fresh campaign ID.

Each accepted research or experiment packet supplies a pinned revision and digest.
Withdrawing the finding invalidates its dependents. Workers get the accepted evidence,
limits and up to 64 KiB of hash-checked artifact excerpts as untrusted data. They
recheck the observation on the new campaign's HEAD. Commit any baseline changes
first. The original run keeps its budget, deadline, history and findings. Promotion
uses the same [automatic budget](#automatic-call-budgets) as a new campaign.
The preview shows initial tasks, total task capacity, calls and time. Use
`--calls N` for a fixed call cap. To run only the promoted tasks, set
`--max-tasks` to the number of initial tasks. Follow-up investigations have
no permission to edit the checkout. An authorized implementation descendant
of a promotion inherits its restricted file scope.

Each regression task may add one dedicated file, such as `tests/test_rmgr_t009.py`.
New standalone coverage must pass on both the original code and the candidate.
For test-only edits to existing `tests/test_*.py` files, the same rule applies
when each file keeps its original named test methods and gains explicit assertions.
This structural check cannot measure assertion quality. Independent review and
the full suite still apply. Skips and expected failures fail the focused check.
A behavior change still requires a focused assertion failure on the original code
and a pass on the candidate. For a fix, select one source and specify the intended
behavior and every authorized path, including a focused test.

```sh
./rmgr promote T009 --as implementation --id scope-fix \
  --behavior 'Preserve speaker-local grants across rollback' \
  --path casaubon/dialogue.py --path tests/test_scope.py
```

### Review and integrate a batch in one command

Finish the run and check out the intended local branch. Clear staged changes and
commit or stash any local work outside the manager. Unstaged modifications and
new files in `research_manager/` or `rmgr` are preserved. Those paths are protected
from candidate edits. Use a supported Python for `rmgr`. The checks use the same interpreter.
Git needs a configured author name and email. A preview reads the frozen diffs and
runs no candidate code.

```sh
./rmgr integrate --campaign wills-tests
```

In a terminal this command shows the diffs and asks two questions for the entire
batch. Both default to **no**. There are no IDs to copy between steps.

1. Review the selected tasks, exclusions and critic comments. If you trust **all**
   selected code, answer `y` to run fixed checks on each patch and the combination.
   Checks run locally outside the model sandbox in disposable worktrees. Each checked
   inbox packet gets a new revision. Existing approvals stay intact.
2. Inspect the combined diff. Answer `y` to approve those revisions and advance
   the displayed branch by **one local commit**. No push occurs. If you decline,
   the manager prints a command you can use to finish later. The selection and
   target are checked again after each prompt. Changes during review require a
   fresh preview.

Use `--dry-run` to inspect without prompts. For a subset use `./rmgr integrate T015 T017`
or leave out a conflict with `./rmgr integrate --campaign wills-tests --exclude T016`.
Both `integrate` and `promote` accept repeated `--exclude` flags with `--campaign`.
Campaign selection lists skipped tasks. Naming an ineligible task stops the selection.

If the branch has advanced, inspect the intervening changes. Use `--onto-head` for
patches based on an ancestor. In the verified workflow the manager also checks the
result on the current HEAD. Otherwise include required parent patches or prepare
the work again on the intended base. Avoid other Git operations during confirmation.

**Verification incomplete** means at least one required check failed, was skipped
or was unavailable. Leave the review open or defer it. Use `./rmgr show T015` to
see the failed check, its log location and current revision. Fix any environment
problem, then rerun the same batch command. If the patch itself is faulty, revise
or reject it. A conflict or failed check leaves the branch and approvals unchanged.

For scripts, `--json` and redirected input or output default to a read-only preview.
Use the printed `--trusted PREVIEW_ID` and `--confirm BATCH_ID` commands for the
exact selection. Confirmation binds the branch, starting HEAD, revisions, evidence
digests, candidates and results. Repeating confirmation after a successful
fast-forward is safe. The log and `show TASK --json` record the landed commit.

### Building on integrated work

`run` flags control when to advance the snapshot, what work
agents can propose and when to land it. For example, on a dedicated branch
with an imported patch campaign, this command starts paid workers and can
change that branch without confirmation.

```sh
./rmgr run typed-explorer --worker codex --fast-n-loose \
  --rolling-head --implementation-followups
```

**`--rolling-head`** picks the latest commit integrated by this campaign when
fresh work takes a slot. A task already marked ready can pick up a merge that
happened while it waited. Before the first integration it uses the campaign
base. Only an explicit [operator checkpoint](#bring-a-reviewed-local-commit-into-a-paused-campaign) can introduce an outside commit. If the checked-out branch or tip
has changed when the manager needs to advance a snapshot, dispatch pauses.

Ordinary investigation follow-ups can recheck earlier findings on newer code.
Explicit prerequisites, promotions and investigations of a particular patch
keep their pinned inputs. An implementation follow-up can build on the combined
tree once its parent patch has landed. Active workers, retries, revisions and
critics keep the original work or candidate snapshot. The log records base
changes and `show TASK --json` includes each attempt's `base_oid`.

**`--implementation-followups`** requires a patch campaign. It lets authors
and critics propose a specific implementation with acceptance criteria.
Admission requires an accepted parent and a passing, independently reproduced
assessment without unresolved objections. Normal duplicate, task, depth,
fan-out and call limits apply. The manager intersects the original campaign
paths with any narrower implementation scopes along the dependency chain.
Worker text cannot expand those permissions. A file assignment written only
in the question is guidance. Use seed `paths` to enforce a narrower boundary.

The permission is recorded for work dispatched with the flag. It survives
later critique or approval of that work. It does not authorize earlier
packets or reopen a stopped queue. A child is a normal implementation task
with its own critique and integration checks. By default, patches await review.
Repeat the flags on subsequent runs to enable
them for newly dispatched work. Existing budgets and deadlines still apply.

### Automatic revisions

`approve-all --reckless` queues eligible corrections in the selected inbox
without starting workers. For continuous correction, add `--auto-revise` to
`run`. The runner checks at startup and as workers finish. It can **spend
additional paid calls** within the existing deadline and budget. The flag alone
grants no permission to run local checks, approve patches or merge.

* A frozen patch can return to the author after an explicit `refuted` or
  `challenge` verdict. After unattended verification, a passing baseline and
  an isolated candidate test failure, missing authorized regression test or
  regression that passes on the original product can trigger a correction.
  Manual verification, conflicts, combined failures, inconclusive critiques
  and unavailable tools remain in review.
* Partial research and experiments without an owner question can retry.
  An experiment quarantined for whitespace around a declared artifact citation
  can start over. It receives no quarantined receipt or files. Other quarantines,
  blocked reports, deferrals and already consumed premises stay in review.
* Each task can receive **two automatic revisions** in total across both
  commands and all restarts. Manual revisions and infrastructure retries have
  separate accounting. A third rejection remains in the inbox. The manager
  skips automatic revision while paused or expired, or if the remaining call
  budget cannot cover an author and critic.
* The decision records the superseded revision and digest under `rmgr --auto-revise`.
  The author receives correction instructions, completed receipts and the prior
  diff if present and within 64 KiB. The base, allowed files and acceptance criteria
  stay fixed. Unstarted dependents wait for the replacement. A task already
  used as evidence needs individual review.
* The replacement requires a fresh, passing independent review, including
  when subsequently selected by `approve-all --reckless`. No rejected version
  is merged. Use `./rmgr log TASK` to inspect the revision history.

Both modes can also accept **only the reproduced computations** in a mixed
investigation marked `human_judgment`. This requires a complete independent
pass, observations covering all criteria, no objections left open, no edits,
no pending checks and no owner question. A new packet records the scope and
links to the original digest. Later tasks receive only the computational
claims, limitations, reproduction notes and qualifications. Interpretations,
proofs and design preferences remain unapproved. Follow-up proposals still
need the original path grants, budget and their own review.

### Unattended integration

**`--auto-verify` authorizes local execution of candidate code outside the
worker sandbox and local commits without further confirmation.** Use only on
a trusted patch campaign and a dedicated branch. The flag covers both existing
untouched patches awaiting their first checks and newly completed ones for this
campaign. It lasts for this invocation. No push occurs.

While auto-verify is active the runner owns `scheduler.lock`. Leave it running.
The monitor and inbox group work in progress, including checks on the combined
tree. New workers may wait while the existing queue is checked. Read progress
with `./rmgr monitor historical-catalog --once`. A second integration command
is unnecessary.

```sh
./rmgr run historical-catalog --worker codex --browser --rolling-head \
  --implementation-followups --auto-verify --auto-revise
```

To verify a batch or change modes during a run, use
`./rmgr pause historical-catalog --wait`. Active workers can finish. This
waits for the repository scheduler lock to become free. Leave the lock file
in place. To verify without landing, run `./rmgr integrate --campaign historical-catalog`
in a terminal, review the selection and answer yes to trusted checks and no
to the commit prompt. To restart dispatch, use
`./rmgr resume historical-catalog` and run the command above. The existing
deadline and call cap still apply. Local checks consume wall time and no
model calls. Workers and critics can use the remaining calls.

Start on the branch recorded at import, at the original base, the latest
campaign integration or an explicitly trusted checkpoint. Keep the index clear. The manager
requires a passing independent reproduction, checks the frozen diff and scope,
and runs the same local checks as verified batch integration. It checks the
combined result again when the branch has advanced relative to the candidate.
Each success lands separately. The decision and integration event record
`rmgr --auto-verify` and `auto-verified`. The runner also rechecks an untouched
patch once if the previous unattended verifier only objected to test-only
coverage on the base or Agda reachability. Prose questions in Agda line
comments no longer count as proof holes. All required checks run again.
With `--auto-revise`, eligible failures return to the author. Use `./rmgr show TASK` and
`./rmgr monitor historical-catalog --once` to investigate them.

Git must resolve the author and committer before an unattended integration run
begins. If a change of hostname interrupts a run, check `git var GIT_AUTHOR_IDENT`
and `git var GIT_COMMITTER_IDENT` in the repository. Setting `user.name` and
`user.email` with `git config --local` makes them independent of the hostname.
On restart, `--auto-verify` gives each eligible patch blocked by a failed
`git commit-tree` one fresh attempt in task priority order, interleaved with new work. The
original review must remain current. A deferral, a patch conflict or a second
failed attempt leaves the patch for individual review. All local checks still
apply.

The two integration flags `--auto-verify` and `--fast-n-loose` are mutually
exclusive. Either can be paired with `--auto-revise`.

**`--fast-n-loose` changes the checked-out branch immediately.** Start from a clean
branch dedicated to the run. For example, after creating a patch campaign, run

```sh
./rmgr run wills-tests --worker codex --fast-n-loose
```

The manager lands each newly completed implementation patch as one local commit
after independent critique. It skips the local verification suite, combined tests
and human approval. Untested code can break the branch. The manager runs no
candidate verification commands in this mode and never pushes. A research-only
result has no patch to land. The flag applies to this invocation only. Repeat it
when resuming if you want automatic integration to continue.

The manager checks the frozen diff, allowed paths, accepted dependencies and critic
report. Missing reproduction, unresolved objections, quarantines, failed prior
verification and conflicts leave work for review. A changed branch, unexpected
HEAD or local edits outside the protected manager paths stop further automatic merges.
Other work can continue. Automatic fast-forwards also preserve staged additions
and modifications in `research_manager/` or `rmgr`. The commit is built from
HEAD and the candidate diff using a separate index. Deletions, renames, conflicts
and unrelated staged work still block integration. The verified batch workflow
still requires a clear index.
Use `./rmgr summary wills-tests` for the starting HEAD, landed commit IDs and
blocked tasks. To undo a patch, run `git revert COMMIT_ID` using the landed commit
ID. For several patches, revert the newest first.

To apply the same policy to **existing** candidates, explicitly select them with
`./rmgr integrate --campaign wills-tests --fast-n-loose` or name task IDs. This
command can land part of the selection. Review the integrated, skipped and blocked
lists. Use `--onto-head` to permit a newer descendant as the target. For one
verified batch with a single trust step, omit `--fast-n-loose`.

## Desk, recovery and retention

`./rmgr desk wills` creates a named tmux session or reattaches. Inside tmux it switches
clients. Windows contain a runner shell, refreshing queue, review shell and live log.
Launch the runner yourself. Detach with the configured tmux prefix and d. Closing a log
window has no effect on a job. tmux cannot prevent sleep or survive a reboot. After
restart, use the same checkout and state root, run `./rmgr recover`, inspect status,
recreate the desk and run the campaign again within the remaining limits.

A supervisor holds a per-attempt lock and publishes a hashed receipt. Recovery observes
that lock, fences incomplete launches and imports receipts once. An old heartbeat or
PID is insufficient evidence of death. A missing receipt after launch is quarantined.
Use `show TASK --json`, the event log, `git worktree list --porcelain` and the private
evidence directory. Confirm process ownership independently and inspect the detached
HEAD and changes. Never signal a PID from a stale record. After reconciliation reject
or revise the orphan packet. A provider might have received an interrupted call.
A fresh attempt is another charge.

For an old implementation quarantine caused by Python bytecode, inspect the saved
worktree and use `./rmgr recover --bytecode T018` with the actual task ID. This
checks the original receipt and files, freezes the current authorized edits and
queues a fresh critique. The original quarantine stays in history. Recovery uses
no provider calls. The next `run` spends one call on the critic if budget remains.
Ordinary `./rmgr recover` can also finish recording a fast-mode commit after an
interruption if that commit is already at HEAD.

State lives in `$XDG_STATE_HOME/casaubon-rmgr/<hash>`, defaulting to
`~/.local/state/casaubon-rmgr/<hash>`, keyed by the canonical Git common directory.
Override with RMGR_STATE_ROOT or `--state-root DIR` before the command. Keep it private,
local, outside tracked trees and backed up. SQLite WAL is authoritative. Migrations
back up an existing database. Stop supervisors before copying the entire directory.

`./rmgr export wills /new/private/path` writes and validates a SHA-256 casebook.
Raw worker streams are excluded. Recheck offline from the manager checkout with
`python3 -c 'from pathlib import Path; from research_manager.casebook import validate; print(validate(Path("/new/private/path")))' `.
`./rmgr clean --dry-run` lists removable clean attempt IDs. Only
`./rmgr clean 1 2 --confirm` removes the selected inactive worktrees. Evidence and
candidate refs remain. Before uninstalling, export campaigns, back up state and retain
the Git repository with its private refs. Remove only the wrapper and manager package.
