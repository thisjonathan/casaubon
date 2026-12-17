"""Every test owns a new repository, home, and private state."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from research_manager.store import PACKAGE, encode, git, parse


class Repo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        self.repo = self.tmp / "a repo ; with spaces"
        self.repo.mkdir()
        self.env = {
            "PATH": os.environ["PATH"],
            "HOME": str(self.tmp),
            "PYTHONPATH": str(PACKAGE.parent),
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "RMGR_STATE_ROOT": str(self.tmp / "state"),
        }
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
        r = subprocess.run(
            self.command(*args),
            cwd=self.repo,
            env=self.env,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(r.returncode, code, (args, r.stdout, r.stderr))
        return r.stdout.strip()

    def add(self, d=None, code=0):
        path = self.tmp / "definition"
        path.write_text(encode(d or self.demo))
        return self.cli("campaign", "add", str(path), code=code)

    def show(self, tid="T001"):
        return parse(self.cli("show", tid, "--json"))

    def script(self, data):
        path = self.tmp / "script.json"
        path.write_text(encode(data))
        return ("--script", str(path))

    def db(self, query, *args):
        import contextlib
        import sqlite3

        with contextlib.closing(sqlite3.connect(self.state / "state.db", timeout=5)) as db:
            db.row_factory = sqlite3.Row
            rows = list(map(dict, db.execute(query, args)))
            db.commit()
            return rows

    def start(self, *args, inject=None):
        cmd = self.command("run", "demo", *args)
        if inject:
            cmd = [
                sys.executable,
                "-c",
                inject + "\nfrom research_manager.__main__ import main\nsys.exit(main())",
                *cmd[3:],
            ]
        p = subprocess.Popen(cmd, cwd=self.repo, env=self.env, stdout=subprocess.DEVNULL)

        def stop():
            if p.poll() is None:
                p.kill()
            p.wait()

        self.addCleanup(stop)
        return p

    def until(self, check):
        import time

        end = time.monotonic() + 12
        while time.monotonic() < end:
            found = check()
            if found:
                return found
            time.sleep(0.03)
        self.fail(self.db("SELECT * FROM events"))
