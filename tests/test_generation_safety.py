"""Exercise the real generator against disposable destinations."""
from contextlib import redirect_stdout
import errno
import io
import os
from pathlib import Path
import runpy
import stat
import tempfile
import unittest
from unittest.mock import patch

from casaubon import make_cases


class GenerationSafetyTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.first = self.root / "Councils.agda"
        self.second = self.root / "Sessions.agda"
        self.expected = {p: (make_cases.AGDA / p.name).read_bytes()
                         for p in (self.first, self.second)}
        self.old = {self.first: b"old councils", self.second: b"old sessions"}
        for path, data in self.old.items():
            path.write_bytes(data)
        target = patch.object(make_cases, "AGDA", self.root)
        target.start()
        self.addCleanup(target.stop)

    def contents(self):
        return {p: p.read_bytes() for p in self.root.iterdir()}

    def cli_error(self, command="generate"):
        output = io.StringIO()
        with patch("sys.argv", ["casaubon", command]), redirect_stdout(output):
            with self.assertRaises(SystemExit) as caught:
                runpy.run_module("casaubon.__main__", run_name="__main__")
        self.assertEqual(output.getvalue(), "")
        return str(caught.exception.code)

    def test_prepare_short_write(self):
        write = Path.write_bytes

        def short(path, data):
            if path.name == self.second.name:
                data = data[:3]
            return write(path, data)

        with patch.object(Path, "write_bytes", short):
            self.assertIn("short write", self.cli_error())
        self.assertEqual(self.contents(), self.old)

    def publication_error(self, *, fail_restore=False, fail_cleanup=False):
        replace = os.replace
        destinations = []

        def inject(src, dst):
            destinations.append(dst)
            if dst == self.second:
                raise OSError(errno.EROFS, "publication fault")
            if fail_restore and len(destinations) == 3:
                raise OSError(errno.EROFS, "restoration fault")
            replace(src, dst)

        with patch("os.replace", inject):
            if fail_cleanup:
                with patch("os.unlink", side_effect=OSError(errno.EROFS, "unlink fault")):
                    message = self.cli_error()
            else:
                message = self.cli_error()
        self.assertIn("publication fault", message)
        self.assertIn(self.second.name, message)
        self.assertEqual(destinations[:2], [self.first, self.second])
        return message

    def test_rollback_existing_then_missing(self):
        self.first.chmod(0o640)
        self.publication_error()
        self.assertEqual(self.contents(), self.old)
        self.assertEqual(stat.S_IMODE(self.first.stat().st_mode), 0o640)
        self.first.unlink()
        self.publication_error()
        self.assertEqual(self.contents(), {self.second: self.old[self.second]})

    def test_rollback_failure_with_and_without_cleanup_failure(self):
        for cleanup in (False, True):
            with self.subTest(cleanup=cleanup):
                self.first.write_bytes(self.old[self.first])
                message = self.publication_error(fail_restore=True, fail_cleanup=cleanup)
                self.assertIn("restoration fault", message)
                self.assertIn(self.first.name, message)
                self.assertIn("pair may be inconsistent", message)
                self.assertEqual(self.first.read_bytes(), self.expected[self.first])
                self.assertEqual(self.second.read_bytes(), self.old[self.second])
                self.assertEqual(len(list(self.root.iterdir())), 3 if cleanup else 2)
                if cleanup:
                    self.assertIn("unlink fault", message)

    def test_cleanup_failure_after_success(self):
        with patch("os.unlink", side_effect=OSError(errno.EROFS, "unlink fault")):
            message = self.cli_error()
        self.assertIn("cleanup", message)
        self.assertIn("unlink fault", message)
        self.assertNotIn("inconsistent", message)
        for path, data in self.expected.items():
            self.assertEqual(path.read_bytes(), data)

    def test_reject_live_and_dangling_links_before_writing(self):
        target = self.root / "target"
        for path in self.old:
            path.unlink()
            path.symlink_to(target)
            for live in (False, True):
                if live:
                    target.write_bytes(b"untouched")
                for command in ("generate", "check"):
                    with self.subTest(path=path, live=live, command=command):
                        self.assertIn("symlink", self.cli_error(command))
                        self.assertTrue(path.is_symlink())
                        self.assertEqual(target.exists(), live)
                        if live:
                            self.assertEqual(target.read_bytes(), b"untouched")
                        for other in self.old.keys() - {path}:
                            self.assertEqual(other.read_bytes(), self.old[other])
            target.unlink()
            path.unlink()
            path.write_bytes(self.old[path])

    def test_modes_bytes_and_identical_file(self):
        self.first.chmod(0o640)
        self.second.chmod(0o600)
        with redirect_stdout(io.StringIO()):
            make_cases.main([])
            self.assertEqual(self.contents(), self.expected)
            for path, mode in zip(self.expected, (0o640, 0o600)):
                self.assertEqual(stat.S_IMODE(path.stat().st_mode), mode)
            os.utime(self.first, (1, 1))
            self.second.write_bytes(b"stale")
            make_cases.main([])
            self.assertEqual(self.first.stat().st_mtime, 1)
            self.assertEqual(self.contents(), self.expected)

    def test_validation_and_read_only_check(self):
        with patch.object(make_cases.catalog, "load", side_effect=ValueError("bad catalog")):
            self.assertEqual(self.cli_error(), "bad catalog")
        with patch("tempfile.mkdtemp", side_effect=AssertionError("staging in check")):
            self.assertIn("Councils.agda is stale", self.cli_error("check"))
            self.assertEqual(self.contents(), self.old)
            for path, data in self.expected.items():
                path.write_bytes(data)
            with redirect_stdout(io.StringIO()), patch.object(Path, "write_bytes") as write:
                make_cases.main(["--check"])
                write.assert_not_called()
            self.assertEqual(self.contents(), self.expected)
