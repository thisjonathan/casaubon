# Casaubon research manager

Implementation brief for Codex · v1 · local macOS and Linux · Python 3.10+

This document preserves the original assignment. The counts in §1 describe the
starting checkout, and the milestones in §10 explain how the work was to be
tested. The operator README describes the manager as it runs today.

## Assignment

Build the manager in this repository. Start by reading the checkout, comparing it with §1 and running the existing tests. Record material differences. Implement the milestones in §10 in order, exercising each before continuing. Deliver working code, migrations, examples, tests and an operator README. Keep the existing mathematical and historical content unchanged. Do not start a paid or live research campaign during implementation. Use the fake worker for the complete demonstration.

The first useful result is a morning review queue. On Friday I give the manager a research question and a budget. On Monday I should be able to open Vim, inspect the smallest counterexample someone found, see what an independent critic made of it, and decide whether to pursue a proposed change. If one question needed my judgment on Saturday, the other investigations should have continued.

**Primary acceptance test.** With two slots, start investigations A and B. Hold A for a human decision. B produces an independently checked negative result and a useful follow-up C. C starts while A is still waiting. Kill and restart the scheduler. A remains in the inbox, the evidence for B survives, and C is never launched twice for the same attempt. No change has landed on my branch.

## 1. Integrate with Casaubon

The reference archive contains Python, Agda and Markdown, with 12 source cases, 137 replayed judgments and 23 Python tests before this addition. Discover current totals at runtime. These figures describe the baseline and must never become acceptance thresholds.

Read README.md, sources/README.md, agda/README.md, docs/{dialogues,patterns}/README.md, Makefile and scripts/package.py. Inspect the code relevant to each investigation. In particular:

- The dialogue interpreter computes forward closure. The certificate generator uses backward search over shared inputs. Agreement can miss a common error in the inputs.
- Agda checks proofs relative to emitted contexts. It does not establish the fidelity of a translation, the correctness of the parser, or the correspondence of every transcript to its context.
- OPEN is relative to a fragment. Distinguish signed denial from constructive negation, comparison from pooling, and shared existential patterns from a universal mapping property.
- Keep ground rule dependencies acyclic. Generate agda/Councils.agda and agda/Sessions.agda together via the existing generator. Never hand-edit either file to make a check pass.
- Separate computations on finite examples, mathematical proofs, textual evidence, and interpretations in every report. A failed search needs explicit bounds. A source claim needs a document key, locator and link where available. Mark unconsulted sources.

Use a sibling Python package research_manager/ with __main__.py. The canonical invocation is `python3 -m research_manager`, abbreviated below as `rmgr` (supply a small executable wrapper). Use stdlib only. Keep the core Casaubon CLI and dependency footprint intact. Put all manager code, tests, templates, schemas, examples and README under research_manager/. Run its tests explicitly with `python3 -m unittest discover -s research_manager/tests`. Ensure ordinary discovery remains offline and deterministic. Add a Make target if useful. Keep the existing distribution focused on Casaubon. Verify scripts/package.py excludes manager artifacts and state. No web server, editor plugin, remote issue tracker, vector store or second model API.

## 2. Operator workflow

The following is the target interface. Supply working sample files at these paths. Resolve the repository from the caller's working directory. Require a Git checkout with a commit. For an extracted ZIP, document how the owner can initialize and commit it after inspecting the files. Never initialize or commit the user's checkout implicitly.

```sh
./rmgr init
./rmgr doctor
./rmgr campaign add research_manager/examples/wills.json
./rmgr plan wills --dry-run
./rmgr run wills --jobs 2 --max-calls 12 --until +8h
./rmgr status
./rmgr inbox
./rmgr show T003
./rmgr review T003
./rmgr decide T003 accept --revision 1 --note 'Keep the counterexample'
./rmgr report wills
```

The run command stays in the foreground. Use a separate terminal for queries, or use `./rmgr desk wills` to create or attach to a named tmux session. Starting the desk alone spends nothing. Make all operations available from a plain terminal.

| Command | Contract |
|---|---|
| init, doctor | Idempotent local setup and capability report. Check Git root and HEAD, paths, Python, SQLite, worktree support, Codex version and flags, auth status if available, make, Agda, editor and tmux. Never print credentials. Distinguish missing optional features from blockers. |
| campaign add FILE | Validate and snapshot an immutable campaign definition, pinned base OID and content hash. Reimporting identical input is a no-op. Reject conflicting IDs. |
| plan ID --dry-run | Show seed DAG, admission rules, initial priorities, planned command profiles, ceilings and unmet prerequisites. No model calls or state changes. |
| run ID [limits] | Start or resume within remaining budget. Refuse a second scheduler for this repo. Exit when drained, paused, exhausted or waiting solely on external decisions. Print the reason and exact resume command. |
| status, inbox, show ID, log ID --follow | Cross-campaign summary, decision queue, evidence and event stream. Support --json for noninteractive queries. Include last activity, elapsed time, remaining calls and blocked reasons. |
| pause ID, resume ID | Pause new dispatch for a campaign, let active jobs finish. Resume clears the flag. Print how to start the runner if absent. |
| cancel TASK, retry TASK --reason TEXT | Withdraw or stop work, or create a new bounded attempt. Preserve old evidence. Reject illegal transitions. |
| review TASK, diff TASK | Open a decision packet, or print the exact base-to-candidate diff. Show revision and digest. |
| decide TASK accept\|revise\|reject\|defer --revision N --note TEXT | Record an immutable decision against the displayed packet. Require a current revision. An accepted proposal can authorize a scoped implementation child. Accepting a patch leaves integration manual. |
| report ID [--json], export ID DIR | Rebuild a Markdown digest or export a portable casebook of evidence with manifest and hashes. Exclude raw logs by default. |
| recover, clean --dry-run | Account for interrupted work. Preview removable manager-owned, clean, inactive worktrees. Actual cleanup requires explicit IDs and --confirm. Keep evidence and candidate refs. |

Use stable IDs across campaigns. Exit 0 for successful queries and normal stops, 2 for invalid input, 3 for an unmet prerequisite or state conflict, 1 for internal failure. Use UTC timestamps and show local time in the terminal. Never require parsing colored output.

### Vim, Neovim and tmux

Create a session named from the repo identity and campaign, with windows for the foreground runner shell, a refreshing status/inbox view, a review shell and live logs. Reattach idempotently. In tmux switch clients instead of nesting. Preserve unrelated sessions, panes, key bindings and user configuration. Avoid shell interpolation of titles or agent data. A closed log pane must have no effect on a job. Document detaching and restarting after reboot. tmux does not keep a sleeping laptop running.

For review, render a bounded Markdown packet and unified diff in a private directory. Use VISUAL, then EDITOR, then nvim or vim. Support an argv-style editor override without eval. Open evidence read-only with modelines disabled. Provide a separate editable decision template containing task, revision, digest, action and free-form rationale. Leave action empty. On exit validate the immutable fields, show the proposed action and require explicit confirmation. An empty action, failed editor or unchanged template leaves the queue untouched. Provide the equivalent CLI command. Never execute editor contents or agent-suggested commands. Include an optional Vim quickfix file for validated repository-relative file/line findings.

## 3. Campaign definition and authority

Ship this example, with documented defaults. Use strict JSON, reject duplicate keys, unknown fields, invalid enums, unsafe IDs, missing prerequisites, cycles and nonpositive limits. Resolve seed keys to database IDs transactionally.

```json
{
  "id": "wills",
  "base": "HEAD",
  "objective": "Determine whether changing one speaker's reading or grants can affect the other speaker outside the intended scope in case 07.",
  "limits": {
    "jobs": 2, "calls": 12, "wall_minutes": 480,
    "attempt_minutes": 30, "max_tasks": 8,
    "max_depth": 2, "max_children": 2, "retries": 1
  },
  "autonomy": "investigate",
  "seeds": [
    {
      "key": "scope", "role": "research", "priority": 80,
      "question": "Trace reading and grant scope through case 07. State the intended invariant and any exceptions.",
      "accept": ["Give a command and transcript for each claimed exception, or a bounded negative result."],
      "inputs": ["sources/07-wills", "docs/dialogues/README.md", "casaubon/dialogue.py"],
      "depends_on": []
    },
    {
      "key": "oracle", "role": "experiment", "priority": 70,
      "question": "Independently derive the four baseline responses from the selected clauses. Look for a short distinguishing sequence of legal moves.",
      "accept": ["Record the sequence, expected and observed verdicts, and the clauses used."],
      "inputs": ["sources/07-wills", "casaubon/corpus.py"],
      "depends_on": []
    }
  ]
}
```

An input is a reading suggestion. It grants no filesystem permission. Default investigate mode permits read-only analysis, experiments in disposable worktrees and research follow-ups. A proposed durable change requires an explicit decision identifying permitted paths and intended behavior. Optional patch mode may preauthorize candidate edits inside owner-defined path prefixes. Neither mode authorizes changing the manager, its policy or its tests, modifying the user's checkout, installing software, publishing, pushing, merging or contacting people. Changes to historical readings, grants, axioms, public semantics or proof obligations always require substantive human review. Preserve competing accounts if the evidence underdetermines the answer.

Run the Codex client locally with its configured authentication. Model inference can transmit repository context to the configured provider. Document that clearly. Default to repository evidence and no external research tools. Distinguish provider access from subprocess network permissions. Check effective sandbox, MCP, web and approval settings before unattended use. Fail closed if the requested isolation cannot be provided. Git worktrees share metadata and are not a security boundary. Use trusted repositories only. Local checks execute code too. Run changed code with the same or tighter isolation as workers, or leave checks pending for explicit trusted execution. Never execute arbitrary commands supplied in a model result.

## 4. Scheduling and research policy

Use four kinds of substantive work (research, experiment, implement, synthesize) plus an independent critic and an optional planner. Roles are prompt templates and command profiles. Use fresh processes, no shared conversation. Begin from explicit seeds. Support a question-only campaign via one bounded planner call that proposes seeds through the same validation path. Never let a model directly mutate the queue.

1. Reconcile active attempts. For each ready task require successful dependencies, a pinned base, available resources and an allowed scope. Order by priority descending, creation sequence ascending. Give pending critiques precedence over new exploratory work. A dependency normally requires accepted evidence. A critic may consume a frozen candidate before acceptance.
2. Claim one job and reserve one call atomically. Create an isolated detached worktree at its exact OID. Provide the question, acceptance criteria, repository guidance, relevant prior evidence and remaining limits. Persist the exact prompt. No access to another live worktree is needed.
3. Collect and validate the final result. Freeze changes and evidence before judging them. Run the checks chosen by manager policy. Start a fresh critic on the frozen artifact. For independent reproduction give it the question, base, candidate and reproduction inputs, withholding the author's conclusions and reasoning. For interpretive disagreement add a comparison step after the independent account is saved.
4. The critic must identify the strongest plausible objection, attempt a falsification and report pass, challenge or inconclusive. Never recursively critique critics. A critic cannot grant authority. Deterministic failures override praise.
5. Automatically accept only low-risk research or experiment results satisfying their criteria, required checks and independent critique with no unresolved objections. Label acceptance as local to the stated scope. A sound negative result counts. Route patches, substantive interpretations, disputes, skipped required verification and requests for authority to the inbox. Allow a blocked worker to submit a precise question plus completed partial evidence and release its slot.
6. Validate proposed follow-ups. Require a parent result, new testable question, expected evidence and justification. Admit in-scope research children of accepted results while budget permits. Assign bounded priority below the parent. Attach alternatives needing authority to the packet. Keep rejected suggestions with reasons. For an unresolved parent, independent work may proceed only if it relies on no disputed conclusion.
7. Deduplicate on campaign, pinned inputs, role and normalized question (Unicode normalization, case-fold and collapse whitespace). Also compare against completed tasks. Require a new distinguishing hypothesis for a repeat. Enforce depth, fan-out and total task caps on every path including planner output. Count critics as calls, separate from substantive task limits. Never spend the last available call on a new investigation when a mandatory critique is already owed. Unfinished reviews stay visible on exhaustion.

Keep dependency edges distinct from parentage. Never let a child implicitly combine sibling patches. A task using an accepted patch must pin the specific candidate commit. Other tasks stay at the original baseline. Reject ambiguous multiple code bases. A revised or withdrawn premise marks downstream conclusions stale, prevents new dispatch on them and invalidates outstanding decisions. Retain old records.

### Limits and failures

The first run fixes a persisted absolute deadline. Command-line limits may tighten campaign limits. Restart, retry and resume cannot reset counters or extend time. Include planning, reviews, retries and failures in calls. Reserve before spawn, conservatively charge uncertain launches. Cap active worker processes, per-attempt duration, output bytes, artifact size and disk usage. Document defaults, e.g. 10 MiB per stream, 25 MiB per artifact bundle, 2 GiB managed disk excluding Git objects. Stop dispatch on low space. Use monotonic clocks during a run plus persisted UTC deadlines. Terminate process groups at deadlines, allow a short grace period, then kill verified remaining children. Record why. Report token usage when available, unknown otherwise. Call and time limits do not guarantee a dollar ceiling.

Retry transient failures with bounded backoff. A bad schema can consume one repair attempt within the retry limit. Never treat a refuted hypothesis as a transport failure. On authentication failure, quota exhaustion or persistent provider failure, stop model dispatch and preserve the queue. Local inspection remains available. One missing tool blocks only tasks requiring it. Pause on global infrastructure failures instead of retrying every queued job.

## 5. Worker protocol

Keep the real and fake adapters interchangeable. Inspect installed `codex --version` and `codex exec --help`. Record capabilities. Use the documented [noninteractive CLI](https://learn.chatgpt.com/docs/non-interactive-mode). Example argument vector expressed as a shell command for readability:

```sh
codex exec --sandbox read-only --json \
  --output-schema "$schema" --output-last-message "$result" - \
  < "$prompt" > "$events" 2> "$diagnostics"
```

Use subprocess argv with cwd set to the attempt worktree, a new process group, closed unrelated descriptors and bounded streaming. Select workspace-write only for permitted edits or disposable experiments. Ensure interactive approvals cannot hang an unattended run. Verify supported configuration locally, never silently broaden access. The manager captures stdout JSONL and stderr separately. Parse the final output file alone as the result. Keep unknown event kinds for diagnostics. A missing final file, invalid schema, failing exit or terminal failure event cannot count as success. Capture version, model if known, invocation, elapsed time, process status and usage. Do not dump the environment. Redact known secrets. Treat logs as private.

Ship strict JSON schemas and matching Python validators. Use required keys, closed objects, bounded strings and arrays. Example research output (illustrative, not a completed investigation):

```json
{
  "outcome": "partial",
  "summary": "The baseline is specified. Cross-speaker isolation remains untested.",
  "claims": [
    {
      "kind": "text",
      "statement": "Case 07 distinguishes natural and personal counts.",
      "evidence": ["sources/07-wills/README.md"],
      "scope": "Repository interpretation only"
    }
  ],
  "reproduction": ["python3 -m casaubon run 07"],
  "limitations": ["No altered transcript has been replayed."],
  "objection": "The baseline alone cannot exclude leakage.",
  "question_for_owner": "",
  "artifacts": [],
  "followups": [
    {
      "role": "experiment",
      "question": "Does swapping speaker labels commute with replay on a symmetric initial state?",
      "accept": ["Supply a minimal failing transcript or state the finite search domain."],
      "why": "This tests a distinct symmetry property."
    }
  ]
}
```

Outcomes are supported, refuted, bounded_negative, partial or blocked. Claim kinds are text, interpretation, computation, proof or conjecture. Require nonempty scope and evidence for established claims. Require a human question or concrete missing prerequisite for blocked. For bounded_negative require domain, enumeration strategy and stopping condition in limitations. Validate references against pinned files or collected artifacts. Reproduction strings are display data. For critics require verdict, independently observed evidence, strongest objection, reproduction outcome and unresolved issues. For planners require a list of seed proposals with local dependency keys. No role may return shell actions for the scheduler to run.

Store experiment outputs under a dedicated scratch subdirectory in the disposable checkout. Copy only validated relative regular files within size limits. Reject traversal, links, hardlinked external content, devices and path races. Preserve experimental scripts and inputs as evidence, separate from durable patches. A read-only worker can return evidence in its result. Never use task titles in filesystem paths.

## 6. Git and verification

Record the base OID, original working-tree status and target branch if any. A dirty primary checkout is fine. Show that uncommitted changes are excluded. Use only manager-created worktrees and refs. Verify HEAD, worktree identity and paths before and after each attempt. Workers must leave edits uncommitted. Quarantine unexpected commits or changes outside scope. Include new files when constructing the diff. Detect deletions, renames, mode changes, symlinks, submodules, binary files and ignored outputs. Reject unexpected types and never blindly stage everything. Ignore only documented disposable caches and explicitly separated scratch outputs.

For an allowed patch, have the manager create a local candidate commit with exactly the pinned parent and reviewed tree using an isolated index and Git plumbing. Retain it under refs/rmgr/<campaign>/<attempt>. Store the full binary-capable diff and SHA-256. Check a clean, separate checkout of that OID using the trusted baseline's verification policy. Compare against baseline failures. Detect modifications made by checks. A critic sees exactly the frozen candidate. Decisions bind base, candidate, evidence hashes and verification status. Show a manual cherry-pick command after approval, warning if the operator's HEAD differs. Never silently rebase, delete user work, push, or integrate. Reverification on a changed base produces a new revision.

| Work | Minimum evidence before a green result |
|---|---|
| Textual investigation | Document, locator, consulted passage or clearly labeled local mapping, rival reading and consequences. Human judgment for changed interpretation. |
| Dialogue or corpus experiment | Original and reduced transcripts, expected and actual outputs, initial grants and readings, exact replay method, baseline comparison. |
| Python candidate | Replay all cases with `python3 -m casaubon run all --quiet`, run `make test`, add a focused regression test and show its behavior on the base. |
| Case, rule, certificate or Agda change | Above plus generator consistency and `make verify`. In a disposable copy regenerate and compare both generated files. Check new proofs are reachable through All.agda. Flag new postulates, holes or relaxed proof settings. |
| Relational patterns | Run `python3 -m casaubon explore` where applicable, record signature, allowed maps, finite bounds and witnesses. Distinguish computed examples from Agda lemmas and prose arguments. |

Use the union for mixed changes. Record commands as argv, cwd, version, stdout, stderr, exit and duration. For every required check use pass, fail, unavailable or skipped with reason. A missing Agda executable leaves the proof check unavailable. Passing Python tests cannot discharge it. Never weaken a test or alter an expected judgment without surfacing the difference. Report changed verdicts individually even if aggregate counts match.

## 7. Durable state and crash recovery

Default to a private local directory under XDG_STATE_HOME or ~/.local/state/casaubon-rmgr/<repo-hash>/ derived from the canonical Git common directory. Support an explicit state-root override for tests. Keep it outside tracked worktrees. Use private permissions, SQLite foreign keys, WAL on local disk, busy timeout, versioned migrations and backups before migration. Avoid network filesystems. The database is authoritative. Markdown, quickfix lists and dashboards are projections.

Minimum logical schema (add constraints, timestamps, indexes and surrogate keys as needed):

| Relation | Required data |
|---|---|
| campaigns | id, definition, hash, base_oid, policy, limits, deadline, calls_reserved, status |
| tasks | id, campaign, parent, depth, role, question, acceptance, dedupe_key, priority, base_oid, scope, state, revision |
| dependencies | task, prerequisite, required_revision, evidence_hash |
| attempts | id, task, revision, purpose, ordinal, state, run_nonce, worktree, pid, process_identity, heartbeat, deadline, exit, reason, result_hash, candidate_oid |
| checks | attempt, profile, argv, status, output pointers, elapsed |
| artifacts | attempt, kind, relative_path, size, sha256 |
| decisions | task, revision, packet_digest, action, author, note, timestamp |
| events | monotone sequence, campaign, task, attempt, event kind, UTC, payload |

Unique active attempt per task, unique normalized question per campaign and inputs, unique final decision per revision. Defer is a nonfinal event. Model critique as an attempt purpose, not a new research task. Use a repository scheduler lock plus short BEGIN IMMEDIATE transactions with conditional updates. No transaction remains open while waiting for a model, editor, subprocess or filesystem copy. Write evidence to temporary files, flush, atomically rename and then reference it. Reconcile orphaned files on restart. Emit a state transition event in the same transaction as each state change.

Task lifecycle:

- queued → ready when dependencies hold → running on a successful claim.
- running → checking → awaiting_critic → critiquing → accepted or inbox. Blocked or partial results may go directly to inbox. A deterministic failure goes to inbox with diagnostics or a bounded authorized revision.
- inbox → accepted, rejected or queued at the next revision. Deferral leaves inbox visible. A revision gets the owner's note and prior evidence. Rejection blocks dependent tasks with an explanation.
- Interrupted active phases → interrupted → reconciled prior phase, explicit retry or inbox. Exhausted retries → failed. Cancellation is terminal for that revision. Preserve stale as an explicit flag on invalidated descendants.

Use a small supervisor process per attempt. Persist the launch intent before spawning. Acquire a per-attempt lock, validate the nonce and state before starting Codex, write identity and heartbeat, then publish an atomic completion receipt with hashes and exit status. On restart adopt a live supervisor by observing its receipt and lock. Import a valid receipt exactly once. Never infer death from an old heartbeat alone or signal an unverified PID. If the scheduler died in the launch gap, fence the old nonce before retry. For ambiguous orphan processes quarantine that worktree and ask for reconciliation. Guarantee idempotent result ingestion and at most one dispatch per attempt. Do not promise exactly-once external inference across crashes.

## 8. What I should see in the morning

Start the digest with decisions that unblock the most work. For each show the question, strongest objection, available choices, recommendation, cost of postponement and the exact review command. Then list accepted findings, refutations, bounded searches, unfinished checks and outstanding work. Include calls spent, time, stop reason, base OID and a resume command. Link each claim to a packet. No transcript dumps.

Every packet should fit on one screen before its appendices. Include a one-sentence finding, scope, minimal witness or counterexample, independent assessment, verification matrix, changed files and exact outstanding decision. Put detailed proofs, quotations, commands, transcripts, negative results and logs behind paths. The packet revision changes when evidence changes. A stale editor buffer must never approve a newer result.

## 9. Pilot investigations

Supply three runnable campaign files. Keep these as questions. Do not bake in an expected discovery.

1. **Speaker isolation.** Use the wills example above. Recover the AMBIGUOUS, OPPOSED, OPEN and SUPPORTED readings before perturbing anything. Minimize a discrepancy by deleting moves while preserving legality and initial conditions. Explain any intentional sharing.
2. **Certificate coverage.** Compare forward judgments with emitted contexts and backward certificates for a bounded set of legal variations on cases 04 and 10. Trace a premise through both paths. Identify shared assumptions that prevent this comparison from being an independent oracle. Ask whether a pooled proof can accidentally appear for either speaker alone.
3. **The fourth witness.** Reconstruct the named fork and chain example from docs/patterns/README.md. Vary which names must be preserved. Search for smaller witnesses or obstructions. Save explicit maps and check them independently. Explain precisely which conclusion survives passage to the core.

## 10. Delivery order and acceptance suite

**M1 — A useful vertical slice.** Implement init, doctor, one campaign, one fake worker, SQLite persistence, an isolated worktree, a result packet and a terminal decision. Show a reproducible offline demo in a temporary Git fixture. No tmux dependency.

**M2 — Unattended execution.** Add concurrent scheduling, budget accounting, critic and planner adapters, follow-ups, failure handling, restart and cancellation. Pass the primary acceptance test before polishing the interface.

**M3 — Evidence and patches.** Add the real Codex adapter, policy checks, frozen candidates, Casaubon verification profiles, evidence manifests, stale revision handling and exports. Use a fake executable that exercises the real subprocess protocol. Provide an opt-in live smoke command limited to one read-only call, explicitly marked as connectivity testing without critique or acceptance.

**M4 — Daily use.** Add desk, Vim review, digest, pilots, recovery and cleanup guide. Document a five-minute walkthrough, weekend run, cost controls, inspecting an orphan, resuming, manually integrating a candidate and uninstalling without deleting findings.

Required automated tests use temporary repositories, deterministic fake clocks and scripted workers. No credentials, network, live models or global Git configuration changes.

- Two schedulers race. One wins. Two independent workers overlap. A waiting decision consumes no slot. Check priority, dependency order, deduplication, recursion caps and a rejected premise.
- Kill the scheduler before launch, during execution and after receipt but before database import. Restart twice. Verify no duplicate result, budget reset or lost decision. Simulate PID reuse and a stale heartbeat.
- Exercise deadline, cancellation with a grandchild, quota error, missing auth, truncated JSONL, invalid final JSON, nonexistent result, excess logs, disk exhaustion and a model reporting success after a failed check.
- Verify a dirty main checkout including untracked files remains byte-for-byte intact. Test a new file, deletion, forbidden path, unexpected commit, symlink escape, malicious title, shell metacharacters and a repo path containing spaces.
- Verify generated-file drift, absent Agda, a newly failing test, a pre-existing failure and an unchanged verdict count with changed individual verdicts. A green critic must not override these findings.
- Edit the same packet in two sessions. Reject the stale decision. Test empty editor, failed editor, changed digest, defer and revision. Export and validate all evidence hashes offline.
- Verify ordinary use without tmux, and when installed test desk reattachment on a disposable tmux socket. Confirm the shipped Casaubon archive contains no state, prompts, logs or private evidence.

Finish with a concise implementation report listing the exact commands run, passing and skipped checks, deviations, remaining risks, and the first commands I should run locally. Preserve the repository's existing tests. Do not claim a live Codex or Agda run unless it actually happened.
