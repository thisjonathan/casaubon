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
