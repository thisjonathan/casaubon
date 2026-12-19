"""Interrupt real replacements while publishing the generated pair."""
import os
from pathlib import Path
import stat
import tempfile
import traceback
import unittest
from unittest.mock import patch

from casaubon import make_cases


class PublicationInterruptTests(unittest.TestCase):
    def test_interrupt_with_failed_restore_and_cleanup(self):
        self.check_cleanup_failure(fail_restore=True)

    def test_interrupt_with_failed_cleanup_after_restore(self):
        self.check_cleanup_failure(fail_restore=False)

    def check_cleanup_failure(self, *, fail_restore):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first = root / "Councils.agda"
            second = root / "Sessions.agda"
            first.write_bytes(b"C")
            second.write_bytes(b"S")
            replace = os.replace
            interrupt = KeyboardInterrupt()

            def inject(src, dst):
                self.assertEqual(dst, first)
                if src.name == "original":
                    self.assertEqual(src.read_bytes(), b"C")
                    if fail_restore:
                        raise OSError("backup restore fault")
                    return replace(src, dst)
                replace(src, dst)
                raise interrupt

            with patch.object(make_cases, "AGDA", root), patch("os.replace", inject), \
                    patch("shutil.rmtree", side_effect=OSError("stage removal fault")) as cleanup:
                with self.assertRaises(KeyboardInterrupt) as caught:
                    make_cases.main([])

            self.assertIs(caught.exception, interrupt)
            self.assertEqual(second.read_bytes(), b"S")
            chain = "".join(traceback.format_exception(caught.exception))
            self.assertIn("stage removal fault", chain)
            if fail_restore:
                self.assertEqual(first.read_bytes(), (make_cases.AGDA / first.name).read_bytes())
                for detail in ("backup restore fault", first.name, second.name,
                               "pair may be inconsistent"):
                    self.assertIn(detail, chain)
            else:
                self.assertEqual(first.read_bytes(), b"C")
                self.assertNotIn("inconsistent", chain)
            cleanup.assert_called_once()
            self.assertIn(str(cleanup.call_args.args[0]), chain)

    def test_interrupt_at_rename_boundaries(self):
        for existing in (True, False):
            for point in ("after first", "before second", "after second"):
                with self.subTest(existing=existing, point=point):
                    self.check_interrupt(existing, point)

    def check_interrupt(self, existing, point):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        first = root / "Councils.agda"
        second = root / "Sessions.agda"
        originals = {second: (b"S", 0o600)}
        if existing:
            originals[first] = (b"C", 0o640)
        for path, (data, mode) in originals.items():
            path.write_bytes(data)
            path.chmod(mode)

        replace = os.replace
        interrupt = KeyboardInterrupt()
        calls = 0

        def inject(src, dst):
            nonlocal calls
            calls += 1
            if calls == 2 and point == "before second":
                raise interrupt
            replace(src, dst)
            if (calls, point) in ((1, "after first"), (2, "after second")):
                raise interrupt

        with patch.object(make_cases, "AGDA", root), patch("os.replace", inject):
            with self.assertRaises(KeyboardInterrupt) as caught:
                make_cases.main([])
        self.assertIs(caught.exception, interrupt)
        if point == "after second":
            expected = {p: (make_cases.AGDA / p.name).read_bytes() for p in (first, second)}
        else:
            self.assertEqual(first.exists(), existing)
            expected = {p: data for p, (data, _) in originals.items()}
        self.assertEqual(set(root.iterdir()), set(expected))
        for path, data in expected.items():
            self.assertEqual(path.read_bytes(), data)
        for path, (_, mode) in originals.items():
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), mode)
