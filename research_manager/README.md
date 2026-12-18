# Casaubon research manager

A local review queue for trusted Git repositories on macOS and Linux. Use Python 3.10+
and Git with worktree support. No Python dependencies. Run from the repository root with
`python3 -m research_manager` or `./rmgr`. Set `RMGR_PYTHON=python3.12` if the system
Python is older. Starting a new campaign without selecting a worker uses the **offline
fake**. The selected worker stays pinned on subsequent runs.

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
The other pilots are [certificate coverage](examples/certificates.json) and
[the fourth witness](examples/witness.json). All three are questions. Guidance for workers
is in [guidance.md](guidance.md). The plan and desk never dispatch work.

Definitions are strict JSON. See [wills](examples/wills.json) for every default limit.
Only id and objective are mandatory. Base defaults to HEAD, autonomy to investigate,
seed priority to 50, inputs and depends_on to empty lists. A seed needs a local key,
question, role and nonempty acceptance list. Omit seeds for a single planner call.
Reimport is idempotent. Use a fresh ID for changed definitions. Inputs are reading hints.
Dependencies gate dispatch on the exact accepted revision. Withdrawing a premise with
`cancel` marks descendants stale. A dependency on a patch pins the candidate commit.
Conflicting parent commits go to the inbox. Research and experiment follow-ups need a
distinct normalized question, a reason and expected evidence. State a distinguishing
hypothesis in the question. Review rejected suggestions with `show TASK --json`.

## How a search advances

The critic always records the strongest plausible objection. That commentary and
`qualifications` describe the limits of a finding. For example, a change to global
turn numbers can qualify a finding about solo verdicts without contradicting it.
An untested sequence **inside** the declared search goes in `unresolved` and blocks
acceptance even on a pass. A `challenge` or `inconclusive` verdict also needs review.
Use `refuted` for a counterexample to the finding within its scope. This differs from
an author refuting a hypothesis, which can itself be a reproducible finding.

Automatic acceptance requires a research or experiment task, a pass, independent
reproduction over the stated scope, observations covering the criteria, and no
unresolved issues, pending or failed checks, edits or authority requests. The critic
must report `reproduction_status` as `reproduced` and `criteria_basis` as `computation`.
A bounded negative needs a domain, enumeration strategy and stopping condition.
For these searches on an unchanged tree, reading a source file does not trigger
the change verification profiles previewed by `plan`. Only the computational claims
are accepted. Other claims remain visible as context in the packet. Criteria that
depend on interpreting a source or accepting a proof require human judgment.

After acceptance the running scheduler considers author proposals first, then critic
proposals. Either can supply a follow-up even if the other supplied none. Research
and experiment children use the usual duplicate, budget, depth and fan-out checks.
They inherit the accepted evidence and its limitations at the exact parent revision.
With no proposals the manager creates no extra work.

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
repository in its state root. Keep the same root across terminals. Jobs, calls and the
absolute deadline can only tighten. Use relative seconds, minutes or hours. Deadline
and spend survive reboot, pause and retry. Each reservation charges a call, including
planning, critiques, retries, failed and uncertain launches. Inspect usage in the packet
when the provider reports it. Unknown usage is null. Calls and time never guarantee
a dollar ceiling. The process monitor caps each stream at 10 MiB and the evidence
bundle at 25 MiB excluding streams. It samples managed disk use with a 2 GiB ceiling
excluding Git objects and stops dispatch below 25 MiB free. A fast writer can overshoot
between samples. Use a local disk with headroom.

For a **24-hour ceiling**, set `"wall_minutes": 1440` under `limits` in a fresh
campaign definition before importing it. Set a separate call cap you are comfortable
spending and check `max_tasks`, `max_depth` and `max_children` against the proposed
work. The default wall limit is eight hours. `--until +24h` cannot extend it. Runs
end early when work drains, awaits decisions or hits another limit. Keep the machine
awake. An investigate campaign produces findings. To get patches during the run,
use explicit implement seeds and paths in a patch campaign. To choose which findings
need durable tests afterwards, use [promotion](#promote-findings-to-patches).

A bad schema gets at most one automatic repair within the retry limit. Transient failures
back off. Authentication, quota and repeated transport failures pause dispatch. Inspect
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

### Trust boundary

Live Codex uses local configured authentication. **Model inference can transmit repository
context to the configured provider.** The manager requests no web search, MCP servers,
apps, plugins, hooks, interactive approvals or worker shell networking. Read-only is the
default. Only experiment and authorized implementation workers get workspace-write.
The adapter checks local flags, login, binary identity and configuration sources, ignores
user configuration and rules, and requests strict CLI configuration. Managed policy,
plugins and sandbox support vary by CLI and platform. Review local policy, effective
settings and isolation before authorizing unattended use. No live capability test is
part of installation. `./rmgr smoke --live` is a separate opt-in connectivity test with
one read-only call and no critique or acceptance.

Use trusted repositories and trusted tool installations only. Worktrees share Git metadata.
OS sandboxing, prompt separation and path checks cannot protect against every hostile
repository or compromised binary. Repository code can run during checks. Checks stay
pending until the operator explicitly trusts an exact packet revision. The manager
never runs reproduction strings. Logs and prompts are private. Known environment secrets
are filtered from streams, but arbitrary sensitive content may remain. Inspect all exports.

## Morning review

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

### Candidate changes

An investigate campaign can authorize a specific implementation child when accepting
a proposal. For example, add `--path casaubon/dialogue.py --path tests/test_scope.py
--behavior 'Preserve speaker-local grants across rollback'` to the accept command.
Patch campaigns require `"autonomy":"patch"` and an explicit `"paths"` list.
Only implement seeds get those prefixes. Never authorize policy edits. Workers leave
uncommitted edits. The manager builds an independent index and retains the commit
under refs/rmgr/CAMPAIGN/ATTEMPT. Binary files, links, mode changes, submodules,
unexpected outputs and edits outside authority are quarantined. To keep experiments,
declare every regular file under .rmgr-scratch/ as an artifact. Disposable Python
and Agda caches are permitted during trusted checks only.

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
defaults to two calls per task (author and critic), two jobs and eight hours. Use
`--calls N` for retry headroom and `--wall-minutes 1440` for a 24-hour ceiling.

Each regression task may add one dedicated file, such as `tests/test_rmgr_t009.py`.
New standalone coverage must pass on both the original code and the candidate.
A behavior change still requires a focused assertion failure on the original code
and a pass on the candidate. For a fix, select one source and specify the intended
behavior and every authorized path, including a focused test.

```sh
./rmgr promote T009 --as implementation --id scope-fix \
  --behavior 'Preserve speaker-local grants across rollback' \
  --path casaubon/dialogue.py --path tests/test_scope.py
```

### Integrate a batch with one approval

Finish the run, check out the intended local branch and start with a clean working
tree and index. Use a supported Python for `rmgr`. The checks use the same interpreter.
Git needs a configured author name and email. A preview reads the frozen diffs and
runs no candidate code.

```sh
./rmgr integrate --campaign wills-tests
```

1. Review the selected revisions, critic comments, exclusions and diffs. For a subset
   use `./rmgr integrate T015 T017` or leave out a conflicting task with
   `./rmgr integrate --campaign wills-tests --exclude T016`. Both `integrate` and
   `promote` accept repeated `--exclude` flags with `--campaign`. A campaign lists skipped tasks, including
   stale or rejected candidates, incomplete critiques and unresolved objections.
   An explicitly named ineligible task stops the entire selection.
2. If you trust **all the selected code**, use the printed command ending in
   `--trusted PREVIEW_ID`. It checks the selection again, applies frozen changes to
   a private index in dependency order, tests each patch and checks their combined
   effect. These commands run locally outside the model sandbox. Each checked inbox
   packet gets a new revision. Existing approvals stay intact. A conflict or failed
   check leaves the branch and decisions unchanged. Inspect the reported task and logs,
   then preview again after any correction.
3. Inspect the combined diff and use the printed `./rmgr integrate --confirm BATCH_ID`
   to approve the verified revisions together and fast-forward the branch by **one
   local commit**. Optionally append `--note 'Reviewed the witnesses and bounds'`.
   No push occurs. The confirmation binds the branch, starting HEAD, task revisions,
   evidence digests, candidate commits and verification results. A repeat of the same
   confirmation is safe, including after interruption immediately following the
   fast-forward. The log and `show TASK --json` record the integrated commit.

For a different base, first inspect the intervening changes. If the original base
is an ancestor, `--onto-head` explicitly requests verification against the current
HEAD as well. Otherwise include any required parent patches or prepare the work again
on the intended base. Avoid other Git operations during confirmation.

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
