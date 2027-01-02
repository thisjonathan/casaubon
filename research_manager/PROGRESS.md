# Implementation journal

## M1 · Offline vertical slice

This journal records what each milestone established at the time. The initial
review covered the brief, the root, source, dialogue, pattern, and Agda guides,
the Makefile, the packaging allowlist, the case transcripts, and the existing
tests.

At `95f1893` the checkout contained 12 cases, 137 answer declarations in
`Sessions.agda`, and 23 Python test methods. Those counts alone could not
establish a successful replay. The checkout lacked the `casaubon/` Python
package. Both `python3 -m unittest -v` and `python3.12 -m unittest -v` failed
to import three modules. `make test` and `python3 -m casaubon run all --quiet`
failed with `No module named casaubon`. The implementation left those baseline
files in place and the untracked brief outside the commits.

The default Python was 3.9.6, with Python 3.12 also available. `codex
--version` reported 0.172.0. The initial checks included `codex exec --help`
and `codex --help`. The machine had tmux and lacked Agda.

With no existing manager harness, the first milestone used isolated Git
fixtures and a fake process to exercise private WAL state, campaign validation,
worktree creation, packets, and terminal decisions. Both tests passed with
`python3 -m unittest discover -s research_manager/tests -v` without live
inference.

## M2 · Scheduling and recovery

Added lock-based dispatch, short reservations, persisted limits, per-attempt supervisors,
bounded process groups, independent critics, a planner, dependency ordering, follow-ups and
pause/cancel/retry. The scripted worker and crash injections run in disposable repositories.
The primary A/B/C test passed including two restarts and a stale heartbeat with an unrelated PID.
The first deadline, log cap and cancellation tests exposed Darwin EPERM on a second group
signal after termination. Reproduced with a sleep child and handled the already-exited leader.
python3 -m unittest discover -s research_manager/tests -v passed 12 tests after the fix.
python3 -m unittest discover -s research_manager/tests -k test_clock passed the additional
injected-time test. Real subprocess termination and lock races deliberately use real time.

## M3 · Evidence and patches

Added closed worker schemas, a local Codex adapter with explicit opt-in and isolation flags,
safe evidence collection, isolated-index candidates, fixed verification profiles, packet
history migration, dependency invalidation and hash-checked export. Exercised the real argv
and file protocol through a temporary fake executable. Inspected codex features list and
codex sandbox --help. RMGR_STATE_ROOT=$(mktemp -d) ./rmgr doctor reported missing replay
and Agda, plus available local client flags. Neither a live campaign nor smoke was run.

Verification uses the brief's pending-check option. A human must explicitly trust the
displayed revision before executing code in separate disposable worktrees. The offline
fixture checks both a pre-existing failure and new failures, individual verdict changes,
drift, proof-tool availability and a praising critic. An initial alphabetical check order
hid the test failure after regeneration, so the runner now uses fixed profile order.
The verify command rechecks a frozen OID. A different base needs a new pinned campaign.
An independent interpretation and its comparison are presented side by side for a person.
python3 -m unittest discover -s research_manager/tests -v passed 23 tests.

## M4 · Daily workflow and release checks

Added the digest, packet projection, Vim decision template, validated quickfix list,
plain-terminal commands, tmux desk, cleanup, pilots and [operator guide](README.md).
The case 07 JSON retains the supplied wording. The additional baseline and minimization
instructions live in guidance.md. The walkthrough uses a temporary repository with a
scripted A/B/C exchange. The editor race, cancellation, stale heartbeat, missing receipt,
call priority, hostile result text and tampered export all have regression tests.

The isolated tmux socket needed permission outside the macOS sandbox. The first
reattachment exposed a session-option lookup bug. The fixed implementation checks the
exact session name and repository marker in the server's session list. Both the installed
tmux path and plain-terminal workflow passed. Formatting and lint cleanup covered the
whole manager. No part of the distribution allowlist or original Casaubon content changed.

### Verification commands

- Final run with `PATH=/opt/homebrew/opt/python@3.12/libexec/bin:$PATH python3 -m unittest discover -s research_manager/tests`
  passed 35 tests with no skips after formatting, check-output detection and pinned-input export.

- `python3 -m unittest discover -s research_manager/tests -p test_daily.py -v` passed 8.
- `python3 -m py_compile research_manager/*.py` and the then-current 32-test suite passed.
- `python3.12 -m unittest discover -s research_manager/tests -v` passed 35, including
  the shipped demo, forced crashes, PID reuse and the fake executable protocol.
- `ruff format --isolated --line-length 105 research_manager`,
  `ruff check --isolated research_manager` and `git diff --check` passed.
- `python3 scripts/package.py` produced 63 files. Compared ZIP paths to
  `git ls-tree -r --name-only 95f1893` and contents to the original files, byte for byte.
- `python3.12 -m unittest -v` and `make test` still fail on the original missing package.
  No real Casaubon replay, generation, proof check, live model or live smoke test ran.

### Boundaries and deviations

- Fake is the default for new campaigns. Live opt-in is pinned. Static capability checks,
  configuration exclusions and strict CLI options have only been exercised offline.
  The effective provider and OS sandbox on a live launch remain unverified.
- Trusted execution is explicit. Verification is a separate operator step after independent
  critique, so an outstanding profile always requires a person. New base OIDs use fresh
  campaign IDs. Scope, semantic adequacy and source fidelity require operator judgment.
- Planner proposals are capped separately from their one administrative task. Follow-ups
  wait for an accepted parent. Repeated questions need a distinct hypothesis in the text.
  The artifact policy conservatively rejects whitespace in evidence paths, links and binary
  edits. Repository root paths with spaces work. Disk checks are sampled, not hard quotas.
- SQLite receipts and fencing prevent redispatch of the same attempt. External inference
  cannot be guaranteed exactly once. Preserve orphan worktrees for inspection.
