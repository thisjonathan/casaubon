"""Every test owns a new repository, home, and private state."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest

from research_manager.store import PACKAGE, encode, git, parse


class Repo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        self.repo = self.tmp / "a repo ; with spaces"
        self.repo.mkdir()
        self.env = dict(PATH=os.environ["PATH"], HOME=str(self.tmp), PYTHONPATH=str(PACKAGE.parent),
                        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        RMGR_STATE_ROOT=str(self.tmp / "state"))
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        (self.repo / "README.md").write_text("fixture\n")
        self.git("add", "README.md")
        self.git("commit", "-qm", "baseline")
        self.head = self.git("rev-parse", "HEAD")
        self.state = Path(self.cli("init"))
        self.demo = parse((PACKAGE / "examples/demo.json").read_bytes())

    def git(self, *args):
        return git(self.repo, *args, env=self.env)

    def command(self, *args):
        return [sys.executable, "-m", "research_manager", *args]

    def cli(self, *args, code=0):
        r = subprocess.run(self.command(*args), cwd=self.repo, env=self.env,
                           capture_output=True, text=True, timeout=30)
        self.assertEqual(r.returncode, code, (args, r.stdout, r.stderr))
        return r.stdout.strip()

    def add(self, d=None, code=0):
        path = self.tmp / "definition"
        path.write_text(encode(d or self.demo))
        return self.cli("campaign", "add", str(path), code=code)

    def show(self, tid="T001"):
        return parse(self.cli("show", tid, "--json"))
