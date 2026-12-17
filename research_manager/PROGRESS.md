# Implementation journal

## M1 · Offline vertical slice

Read the brief, root, source, dialogue, pattern and Agda guides, Makefile, packaging allowlist,
case transcripts and existing tests. At 95f1893 there are 12 cases, 137 answer declarations in
Sessions.agda and 23 Python test methods. The checkout lacks the casaubon/ Python package.
Both python3 -m unittest -v and python3.12 -m unittest -v fail importing three modules.
make test and python3 -m casaubon run all --quiet fail with No module named casaubon.
Those declaration counts are not a successful replay. No baseline files have been replaced.
The brief is untracked and remains outside the implementation commits.

The default Python is 3.9.6. Python 3.12 is available. codex --version reports 0.172.0.
Inspected codex exec --help and codex --help locally. tmux is installed, Agda absent.
No manager harness existed. Built isolated Git fixtures, a fake process, private WAL state,
campaign validation, worktree creation, packets and terminal decisions. Reproduce with
python3 -m unittest discover -s research_manager/tests -v (2 passed). No live inference.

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
